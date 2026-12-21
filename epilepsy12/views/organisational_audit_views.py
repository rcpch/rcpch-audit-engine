from collections.abc import Iterable
import decimal

from django.contrib import messages
from django.core.validators import EMPTY_VALUES
from django.shortcuts import render, redirect
from django.forms import model_to_dict

from django.shortcuts import render

from ..models import (
    Trust,
    LocalHealthBoard,
    Organisation,
    OrganisationalAuditSubmissionPeriod,
    OrganisationalAuditSubmission,
)
from ..forms_folder import OrganisationalAuditSubmissionForm

from ..decorator import login_and_otp_required, user_may_view_organisational_audit


def show_child_field(parent, child):
    parent_value = parent.value()
    parent_choices = getattr(parent.field, "choices", None)

    if parent_choices:
        required_parent_value = child.help_text.get("parent_question_value", 'Y')

        if isinstance(parent_value, Iterable) and not type(parent_value) == str:
            # Multiselect - on page load is a MSFList, on POST is a list of strings
            parent_values = [str(value) for value in parent_value]
            return required_parent_value in parent_values
        else:
            # Single value choice
            return str(parent_value) == required_parent_value
    else:
        # Special case to hide 1.4i S01ESNFunctions if 1.4 S01WTEEpilepsySpecialistNurses is zero
        # On page load it's a decimal, on form submit it's a string. Quack quack quack 🦆!
        try:
            parent_value = decimal.Decimal(parent_value)
            if parent_value == 0:
                return False
        except (decimal.InvalidOperation, TypeError):
            pass

        return bool(parent_value)


def accumulate_children(question, parent_hidden):
    ret = []

    # If the parent is hidden the children should be too (for example nested Other options in 6.3 and 7.3)
    question["hidden"] = parent_hidden or question.get("hidden", parent_hidden)
    children = question.get("children", [])

    for child in children:
        ret.append(child)
        ret.extend(accumulate_children(child, parent_hidden=question["hidden"]))

    return ret


def group_questions(fields_by_question_number):
    questions_by_section = {}

    for question in fields_by_question_number.values():
        if question.get("is_child", False):
            continue

        section = question.get("section", "XX. Other")

        if not section in questions_by_section:
            questions_by_section[section] = []

        # Avoid writing recursive rendering code by bringing every child question up to their top level parent
        question["children"] = accumulate_children(question, parent_hidden=False)

        questions_by_section[section].append(question)

    return questions_by_section


def group_form_fields(form):
    # Loops through the form fields and groups them by section and question number
    # The question number is taken from the help text of the field
    # This function is called with every field updated in the form and rerenders the form partial

    fields_by_question_number = {}

    ix = 0
    number_completed = 0
    total_questions = 0

    for field in form:
        if field.name == "submitted":
            continue

        completed = field.value() is not None and field.value() != "" and field.value() != [] and not field.errors

        help_text = field.help_text or {}

        section = help_text.get("section", "Other")
        parent_question_number = help_text.get("parent_question_number", None)
        parent = fields_by_question_number.get(parent_question_number, None)

        question_number = help_text.get("question_number", None)
        hide_question_number = False

        if not question_number:
            question_number = f"XX.{ix}"
            hide_question_number = True

        # Some questions like 3.5 don't have a direct representation in the model so construct them
        # from help text defined on the first child
        if parent_question_number and not parent:
            parent = {
                "section": section,
                "question_number": parent_question_number,
                "label": help_text.get("parent_question_label", None),
                "reference": help_text.get("parent_question_reference", None),
                "children": [],
                # don't show a completed status
            }

            fields_by_question_number[parent_question_number] = parent

        if parent:
            # Synthesised parent question (Eg 3.5)
            if not "field" in parent:
                hidden = False
            else:
                hidden = not show_child_field(parent["field"], field)

            if not hidden:
                total_questions += 1
            
            if not hidden and completed:
                number_completed += 1

            child = {
                "section": section,
                "field": field,
                "question_number": question_number,
                "hide_question_number": hide_question_number,
                "label": help_text.get("label", field.name),
                "reference": help_text.get("reference", None),
                "hidden": hidden,
                "is_child": True,
                "children": [],
                "completed": completed,
            }
            fields_by_question_number[question_number] = child
            parent["children"].append(child)

        else:
            total_questions += 1

            if completed:
                number_completed += 1

            fields_by_question_number[question_number] = {
                "section": section,
                "field": field,
                "question_number": question_number,
                "hide_question_number": hide_question_number,
                "label": help_text.get("label", field.name),
                "reference": help_text.get("reference", None),
                "children": [],
                "completed": completed,
            }

        ix += 1

    questions_by_section = group_questions(fields_by_question_number)

    return questions_by_section, number_completed, total_questions


def get_submission(submission_period, group, group_field):
    submission_filter = {"submission_period": submission_period}
    submission_filter[group_field] = group

    return OrganisationalAuditSubmission.objects.filter(
        **submission_filter
    ).first()


# Avoid saving errors to the DB by reconstructing the form from the data
# Allows us to also mix in answers from the previous years submission
def get_submission_form(submission, last_submission):
    data = {}
    
    fields_not_to_copy_from_last_year = OrganisationalAuditSubmissionForm.Meta.exclude + ["id"]

    for field in OrganisationalAuditSubmission._meta.fields:
        if not field.name in fields_not_to_copy_from_last_year:
            field_value = getattr(submission, field.name) if submission else None
            
            # Zero is a valid answer for staffing levels and percentages.
            if field_value in EMPTY_VALUES and last_submission:
                field_value = getattr(last_submission, field.name)

            data[field.name] = field_value
        

    return OrganisationalAuditSubmissionForm(data, instance=submission)


def _organisational_audit(request, group_id, group_model, group_field):
    submission_periods = (
        OrganisationalAuditSubmissionPeriod.objects
        .order_by("-year")
        .all()
    )

    if not submission_periods:
        submission_period = None
        last_submission_period = None
    elif len(submission_periods) == 1:
        submission_period = submission_periods[0]
        last_submission_period = None
    else:
        submission_period = submission_periods[0]
        last_submission_period = submission_periods[1]

    group = group_model.objects.get(id=group_id)

    submission = get_submission(submission_period, group, group_field)
    last_submission = get_submission(last_submission_period, group, group_field)

    context = {"group_name": group.name, "submission_period": submission_period}

    if request.method == "POST":
        if not submission:
            submission_args = {
                "submission_period": submission_period,
                "created_by": request.user,
            }
            submission_args[group_field] = group

            submission = OrganisationalAuditSubmission.objects.create(**submission_args)

        form = OrganisationalAuditSubmissionForm(request.POST, instance=submission)

        questions_by_section, number_completed, total_questions = group_form_fields(
            form
        )

        if number_completed == total_questions and request.POST.get("action") == "submit":
            form.instance.submitted = True
        else:
            form.instance.submitted = False

        context["questions_by_section"] = questions_by_section
        context["number_completed"] = number_completed
        context["total_questions"] = total_questions
        context["submitted"] = submission.submitted if submission else False
        context["percentage_completed"] = int(
            (number_completed / total_questions) * 100
        )
        context["form"] = form

        # Validate all the data to pull through the values
        form.is_valid()
        # but save regardless of errors - we save as we go
        form.instance.save()

        return render(
            request, "epilepsy12/partials/organisational_audit_form.html", context
        )

    form = get_submission_form(submission, last_submission)

    questions_by_section, number_completed, total_questions = group_form_fields(form)

    context["questions_by_section"] = questions_by_section
    context["number_completed"] = number_completed
    context["total_questions"] = total_questions
    context["submitted"] = submission.submitted if submission else False
    context["percentage_completed"] = int((number_completed / total_questions) * 100)
    context["form"] = form

    return render(request, "epilepsy12/organisational_audit.html", context)


@login_and_otp_required()
@user_may_view_organisational_audit(Trust, "trust")
def organisational_audit_trust(request, id):
    return _organisational_audit(request, id, Trust, "trust")


@login_and_otp_required()
@user_may_view_organisational_audit(LocalHealthBoard, "local_health_board")
def organisational_audit_local_health_board(request, id):
    return _organisational_audit(request, id, LocalHealthBoard, "local_health_board")


@login_and_otp_required()
def organisational_audit(request, organisation_id=None):
    """
    Redirects to the organisational audit for the parent (trust or local
    health board) of an organisation.

    If an organisation_id is provided (the link from an organisation's
    summary page), that organisation's parent is used, so that RCPCH staff
    can view the audit of the organisation they are browsing. Otherwise the
    user's own employer is used.
    """
    if organisation_id is not None:
        organisation = Organisation.objects.filter(pk=organisation_id).first()
    else:
        organisation = request.user.organisation_employer

    if organisation is None:
        # RCPCH staff members may not be attached to an organisation, in
        # which case there is no organisational audit to redirect to
        messages.warning(
            request,
            "Your account is not associated with an organisation, so there is no organisational audit to view.",
        )
        return redirect("index")

    if organisation.local_health_board:
        return redirect(
            "organisational_audit_local_health_board",
            id=organisation.local_health_board.id,
        )
    elif organisation.trust:
        return redirect("organisational_audit_trust", id=organisation.trust.id)
    else:
        raise ValueError("Organisation has no local health board or trust")
