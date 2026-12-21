from datetime import date

import pytest
from django.test import Client
from django.urls import reverse

from epilepsy12.models import Epilepsy12User, Organisation, Site
from epilepsy12.tests.UserDataClasses import test_user_audit_centre_lead_clinician_data
from epilepsy12.tests.view_tests.permissions_tests.perm_tests_utils import twofactor_signin


@pytest.mark.django_db
def test_case_actions_require_post_and_csrf(
    seed_groups_fixture, seed_users_fixture, e12_case_factory
):
    organisation = Organisation.objects.get(ods_code="RP401")
    case = e12_case_factory(
        organisations__organisation=organisation,
        registration__first_paediatric_assessment_date=date.today(),
    )
    site = Site.objects.get(case=case, organisation=organisation)
    client = Client(enforce_csrf_checks=True)
    user = Epilepsy12User.objects.get(
        first_name=test_user_audit_centre_lead_clinician_data.role_str
    )
    client.force_login(user)
    twofactor_signin(client, user)

    parent = {"organisation_id": organisation.pk, "case_id": case.pk}
    registration = {"registration_id": case.registration.pk}
    assessment = {"assessment_id": case.registration.assessment.pk, "site_id": site.pk}
    for view, kwargs in (
        ("opt_out", parent),
        ("case_submit", parent),
        ("transfer_response", {**parent, "organisation_response": "accept"}),
        ("consent_confirmation", {"case_id": case.pk, "consent_type": "consent"}),
        ("allocate_lead_site", registration),
        ("update_lead_site", {**registration, "site_id": site.pk, "update": "transfer"}),
        ("delete_general_paediatric_centre", assessment),
        ("delete_paediatric_neurology_centre", assessment),
        ("delete_epilepsy_surgery_centre", assessment),
        # Reject the method before looking up any clinical record.
        ("remove_episode", {"episode_id": 1}),
        ("delete_description_keyword", {"episode_id": 1, "description_keyword_id": 0}),
        ("remove_syndrome", {"syndrome_id": 1}),
        ("delete_epilepsy_cause", {"multiaxial_diagnosis_id": 1}),
        ("remove_comorbidity", {"comorbidity_id": 1}),
        ("remove_antiepilepsy_medicine", {"antiepilepsy_medicine_id": 1}),
    ):
        url = reverse(view, kwargs=kwargs)
        for method in (client.get, client.head, client.options):
            response = method(url)
            assert response.status_code == 405, view
            assert response["Allow"] == "POST"
        assert client.post(url).status_code == 403, view

    case.refresh_from_db()
    site.refresh_from_db()
    assert not case.locked
    assert not site.active_transfer


@pytest.mark.django_db
def test_case_deletion_requires_explicit_action_and_editable_case(
    client, seed_groups_fixture, seed_users_fixture, e12_case_factory
):
    organisation = Organisation.objects.get(ods_code="RP401")
    case = e12_case_factory(
        organisations__organisation=organisation,
        registration__first_paediatric_assessment_date=date.today(),
    )
    user = Epilepsy12User.objects.get(
        first_name=test_user_audit_centre_lead_clinician_data.role_str
    )
    client.force_login(user)
    twofactor_signin(client, user)
    parent = {"organisation_id": organisation.pk, "case_id": case.pk}
    url = reverse("update_case", kwargs=parent)
    headers = {"HX-Request": "true", "HX-Trigger-Name": "delete"}
    assert client.get(url).status_code == 200
    assert client.get(url, headers=headers).status_code == 405
    assert client.post(url, headers={"HX-Request": "true"}).status_code == 403
    case.refresh_from_db()
    case.locked = True
    case.save(update_fields=["locked"])
    assert client.post(url, headers=headers).status_code == 403
    transfer = reverse("transfer_response", kwargs={**parent, "organisation_response": "accept"})
    assert client.post(transfer).status_code == 403
    case.refresh_from_db()
    assert case.locked
