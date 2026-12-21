import csv
import io

import pytest
from django.urls import reverse

from epilepsy12.constants import AUDIT_CENTRE_LEAD_CLINICIAN
from epilepsy12.models import (
    Epilepsy12User,
    Organisation,
    OrganisationalAuditSubmission,
    OrganisationalAuditSubmissionPeriod,
)
from epilepsy12.organisational_audit import export_submission_period_as_csv
from epilepsy12.tests.view_tests.permissions_tests.perm_tests_utils import twofactor_signin


@pytest.mark.django_db
def test_zero_answers_survive_refresh_and_next_save(client, seed_users_fixture):
    org = Organisation.objects.get(ods_code="RP401")
    user = Epilepsy12User.objects.filter(role=AUDIT_CENTRE_LEAD_CLINICIAN).first()
    user.set_organisation_employer(org, is_primary=True)
    client.force_login(user)
    twofactor_signin(client, user)
    url = reverse("organisational_audit_trust", kwargs={"id": org.trust_id})
    previous = OrganisationalAuditSubmissionPeriod.objects.create(year=2025, is_open=False)
    current = OrganisationalAuditSubmissionPeriod.objects.create(year=2026, is_open=True)
    OrganisationalAuditSubmission.objects.create(
        submission_period=previous,
        trust=org.trust,
        submitted=True,
        S01WTEConsultantsEpilepsy=2,
        S06ServiceForEpilepsyBothAdultAndPaed="Y",
        S06PercentageOfYoungPeopleTransferred=75,
    )
    initial = client.get(url).context["form"]
    assert initial["S01WTEConsultantsEpilepsy"].value() == 2
    assert initial["S06PercentageOfYoungPeopleTransferred"].value() == 75

    answers = {
        "S01WTEConsultantsEpilepsy": "0",
        "S06ServiceForEpilepsyBothAdultAndPaed": "Y",
        "S06PercentageOfYoungPeopleTransferred": "0",
    }
    assert client.post(url, answers).status_code == 200
    refreshed = client.get(url).context["form"]
    assert refreshed["S01WTEConsultantsEpilepsy"].value() == 0
    assert refreshed["S06PercentageOfYoungPeopleTransferred"].value() == 0

    next_save = {name: refreshed[name].value() for name in answers}
    next_save["S04LeadECG"] = "N"
    assert client.post(url, next_save).status_code == 200
    saved = OrganisationalAuditSubmission.objects.get(submission_period=current, trust=org.trust)
    assert saved.S01WTEConsultantsEpilepsy == 0
    assert saved.S06PercentageOfYoungPeopleTransferred == 0
    assert saved.S04LeadECG == "N"
    assert not saved.submitted


@pytest.mark.django_db
def test_organisational_audit_export_2026_multiselect_columns(
    seed_groups_fixture,
    seed_users_fixture,
):
    """These columns don't have a corresponding mapping in MULTISELECT_FIELD_MAPPINGS
    as the questions were added on the new platform and had no corresponding entry in
    the old one. We "widen" the multiselect field into separate columns for each option
    for consistency with how the old platform worked.
    """
    GOSH = Organisation.objects.get(ods_code="RP401", trust__ods_code="RP4")

    submission_period = OrganisationalAuditSubmissionPeriod.objects.create(
        year=2026,
        is_open=False,
    )

    OrganisationalAuditSubmission.objects.create(
        submission_period=submission_period,
        trust=GOSH.trust,
        local_health_board=None,
        # a multiselect field takes an iterable of the choice values, here
        # Ready Steady Go (1), EpiTRAQ (3) and A local tool (4, free text)
        S06WhichStructuredResourcesToSupportTransition=[1, 3 ,4],
        S06WhichStructuredResourcesToSupportTransitionOtherDetails="a tool"
    )

    csv_data = export_submission_period_as_csv(submission_period)

    assert csv_data, "Export should produce non-empty CSV"
    assert isinstance(csv_data, str), "Export should return a string"

    rows = list(csv.DictReader(io.StringIO(csv_data)))
    assert len(rows) == 1

    row = rows[0]
    assert row["S06WhichStructuredResourcesToSupportTransition_1"] == "1"
    assert row["S06WhichStructuredResourcesToSupportTransition_2"] == "2"
    assert row["S06WhichStructuredResourcesToSupportTransition_3"] == "1"
    assert row["S06WhichStructuredResourcesToSupportTransition_4"] == "1"
    assert row["S06WhichStructuredResourcesToSupportTransitionOtherDetails"] == "a tool"
