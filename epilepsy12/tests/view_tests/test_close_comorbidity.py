from datetime import date
from unittest.mock import patch

import pytest
from django.urls import reverse

from epilepsy12.models import ComorbidityList, Epilepsy12User, Registration
from epilepsy12.tests.UserDataClasses import (
    test_user_audit_centre_administrator_data,
    test_user_audit_centre_clinician_data,
    test_user_rcpch_audit_team_data,
)
from epilepsy12.tests.view_tests.permissions_tests.perm_tests_utils import (
    twofactor_signin,
)

pytestmark = pytest.mark.django_db
HTMX = {"HX-Request": "true"}
CANCEL = {**HTMX, "HX-Trigger-Name": "comorbidity_cancel"}


def sign_in(client, organisation, role):
    user = Epilepsy12User.objects.get(first_name=role.role_str)
    user.set_organisation_employer(organisation, is_primary=True)
    user.employer_organisations.exclude(employer_organisation=organisation).update(
        is_active=False
    )
    client.force_login(user)
    twofactor_signin(client, user)
    return user


@pytest.fixture
def diagnosis(client, GOSH, e12_case_factory):
    sign_in(client, GOSH, test_user_audit_centre_clinician_data)
    case = e12_case_factory(
        date_of_birth=date(2015, 1, 1),
        organisations__organisation=GOSH,
        registration__first_paediatric_assessment_date=date(2025, 12, 31),
        registration__audit_period__cohort_number=8,
        registration__multiaxial_diagnosis__relevant_impairments_behavioural_educational=True,
        registration__multiaxial_diagnosis__mental_health_screen=True,
    )
    with patch.object(Registration, "get_current_date", return_value=date(2027, 1, 12)):
        assert case.editable()
        yield case.registration.multiaxialdiagnosis


def progress_and_kpis(registration):
    progress = registration.audit_progress
    progress.refresh_from_db()
    registration.kpi.refresh_from_db()
    return (
        progress.multiaxial_diagnosis_total_completed_fields,
        progress.multiaxial_diagnosis_total_expected_fields,
        progress.multiaxial_diagnosis_complete,
        registration.kpi.get_kpis(),
    )


@pytest.mark.parametrize("button", ["comorbidity_cancel", "comorbidity_return"])
def test_close_preserves_saved_entry_and_history(client, diagnosis, button):
    entry = diagnosis.comorbidities.create(
        comorbidityentity=ComorbidityList.objects.first(),
        comorbidity_diagnosis_date=date(2025, 12, 31),
    )
    edit = reverse("edit_comorbidity", args=[entry.pk])
    close = reverse("close_comorbidity", args=[entry.pk])
    editor = client.post(edit, headers=HTMX)
    assert editor.status_code == 200
    assert close in editor.content.decode()
    before = progress_and_kpis(diagnosis.registration)
    assert diagnosis.registration.kpi.assessment_of_mental_health_issues == 1
    original = diagnosis.comorbidities.values().get()
    history = list(entry.history.values())
    assert history

    # A tab opened before the fix can still send the old Cancel button name.
    for _ in range(2):
        response = client.post(close, headers={**HTMX, "HX-Trigger-Name": button})
        assert response.status_code == 200
        assert diagnosis.comorbidities.values().get() == original
        assert edit in response.content.decode()
        assert list(entry.history.values()) == history
        assert progress_and_kpis(diagnosis.registration) == before
    assert "Return to comorbidities" in editor.content.decode()
    assert "comorbidity_cancel" not in editor.content.decode()


@pytest.mark.parametrize("field", ["comorbidity_diagnosis_date", "comorbidityentity"])
def test_cancel_preserves_a_single_autosaved_field(client, diagnosis, field):
    add = reverse("add_comorbidity", args=[diagnosis.pk])
    assert client.post(add, headers=HTMX).status_code == 200
    entry = diagnosis.comorbidities.get()
    if field == "comorbidityentity":
        action, value = "comorbidity_diagnosis", ComorbidityList.objects.first().pk
    else:
        action, value = "comorbidity_diagnosis_date", date(2025, 12, 31)
    saved = client.post(
        reverse(action, args=[entry.pk]),
        {field: str(value)},
        headers={**HTMX, "HX-Trigger-Name": field},
    )
    assert saved.status_code == 200
    before = progress_and_kpis(diagnosis.registration)
    close = reverse("close_comorbidity", args=[entry.pk])
    assert client.post(close, headers=CANCEL).status_code == 200
    assert diagnosis.comorbidities.filter(pk=entry.pk, **{field: value}).exists()
    assert progress_and_kpis(diagnosis.registration) == before
    assert "Return to comorbidities" in saved.content.decode()
    assert "comorbidity_cancel" not in saved.content.decode()


def test_cancel_removes_only_an_empty_new_row(client, diagnosis, GOSH):
    saved = diagnosis.comorbidities.create(
        comorbidityentity=ComorbidityList.objects.first()
    )
    client.post(reverse("edit_comorbidity", args=[saved.pk]), headers=HTMX)
    before = progress_and_kpis(diagnosis.registration)
    editor = client.post(reverse("add_comorbidity", args=[diagnosis.pk]), headers=HTMX)
    assert "comorbidity_cancel" in editor.content.decode()
    blank = diagnosis.comorbidities.exclude(pk=saved.pk).get()
    close = reverse("close_comorbidity", args=[blank.pk])
    assert client.post(close, headers=CANCEL).status_code == 200
    assert diagnosis.comorbidities.get() == saved
    assert progress_and_kpis(diagnosis.registration) == before

    # Local and national users reach the missing row through different lookups.
    for role in (
        test_user_audit_centre_clinician_data,
        test_user_rcpch_audit_team_data,
    ):
        sign_in(client, GOSH, role)
        assert client.post(close, headers=CANCEL).status_code == 404
        date_field = "comorbidity_diagnosis_date"
        late_save = client.post(
            reverse(date_field, args=[blank.pk]),
            {date_field: "2025-12-31"},
            headers={**HTMX, "HX-Trigger-Name": date_field},
        )
        assert late_save.status_code == 404
    assert diagnosis.comorbidities.get() == saved


def test_close_preserves_history_if_fields_have_been_cleared(client, diagnosis):
    entry = diagnosis.comorbidities.create(
        comorbidity_diagnosis_date=date(2025, 12, 31)
    )
    entry.comorbidity_diagnosis_date = None
    entry.save()
    history = list(entry.history.values())
    close = reverse("close_comorbidity", args=[entry.pk])
    assert client.post(close, headers=CANCEL).status_code == 200
    assert diagnosis.comorbidities.get() == entry
    assert list(entry.history.values()) == history


@pytest.mark.parametrize(
    "scenario, status",
    [
        ("get", 200),
        ("locked", 403),
        ("closed", 403),
        ("other_trust", 403),
        ("viewer", 200),
    ],
)
def test_close_without_edit_and_delete_access_preserves_the_row(
    client, diagnosis, GOSH, ADDENBROOKES, scenario, status
):
    entry = diagnosis.comorbidities.create()
    history = list(entry.history.values())
    close = reverse("close_comorbidity", args=[entry.pk])
    case = diagnosis.registration.case
    if scenario == "locked":
        case.locked = True
        case.save(update_fields=["locked"])
    elif scenario == "closed":
        Registration.get_current_date.return_value = date(2027, 1, 13)
        assert not case.editable()
    elif scenario == "other_trust":
        sign_in(client, ADDENBROOKES, test_user_audit_centre_clinician_data)
    elif scenario == "viewer":
        viewer = sign_in(client, GOSH, test_user_audit_centre_administrator_data)
        assert viewer.has_perm("epilepsy12.view_comorbidity")
        assert not viewer.has_perm("epilepsy12.delete_comorbidity")

    request = client.get if scenario == "get" else client.post
    assert request(close, headers=CANCEL).status_code == status
    assert diagnosis.comorbidities.get() == entry
    assert list(entry.history.values()) == history


def test_explicit_removal_still_deletes_a_saved_entry(client, diagnosis):
    entry = diagnosis.comorbidities.create(
        comorbidityentity=ComorbidityList.objects.first()
    )
    remove = reverse("remove_comorbidity", args=[entry.pk])
    assert client.post(remove, headers=HTMX).status_code == 200
    assert not diagnosis.comorbidities.exists()
