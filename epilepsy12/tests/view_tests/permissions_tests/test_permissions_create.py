"""

## Create Tests

    [x] Assert an Audit Centre Lead Clinician can create users inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can create users nationally, inside own Trust, and outside  - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can create users nationally, inside own Trust, and outside  - response.status_code == HTTPStatus.OK
    [ ] Assert RCPCH staff can create new RCPCH staff users - response.status_code == HTTPStatus.OK

    [x] Assert an Audit Centre Administrator CANNOT create users - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an audit centre clinician CANNOT create users - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Lead Clinician CANNOT create users outside own Trust - response.status_code == HTTPStatus.FORBIDDEN


    [x] Assert an Audit Centre Administrator can create patients inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert an Audit Centre Clinician can create patients inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert an Audit Centre Lead Clinician can create patients inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can create patients  inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can create patients  inside own Trust  - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can create patients  outside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can create patients  outside own Trust - response.status_code == HTTPStatus.OK

    [x] Assert an Audit Centre Administrator CANNOT create patients outside own Trust - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an audit centre clinician CANNOT create patients outside own Trust - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Lead Clinician CANNOT create patients outside own Trust - response.status_code == HTTPStatus.FORBIDDEN

    [ ] Assert an Audit Centre Clinician can create patient records inside own Trust - response.status_code == HTTPStatus.OK
    [ ] Assert an Audit Centre Lead Clinician can create patient records inside own Trust - response.status_code == HTTPStatus.OK
    [ ] Assert RCPCH Audit Team can create patient records nationally, inside own Trust, and outside  - response.status_code == HTTPStatus.OK
    [ ] Assert Clinical Audit Team can create patient records nationally, inside own Trust, and outside  - response.status_code == HTTPStatus.OK

    [ ] Assert an Audit Centre Administrator CANNOT create patient records - response.status_code == HTTPStatus.FORBIDDEN
    [ ] Assert an audit centre clinician CANNOT create patient records outside own Trust - response.status_code == HTTPStatus.FORBIDDEN
    [ ] Assert an Audit Centre Lead Clinician CANNOT create patient records outside own Trust - response.status_code == HTTPStatus.FORBIDDEN



# Episode

    [x] Assert an Audit Centre Clinician can 'add_episode' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert an Audit Centre Lead Clinician can 'add_episode' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can 'add_episode' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can 'add_episode' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can 'add_episode' inside different Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can 'add_episode' inside different Trust - response.status_code == HTTPStatus.OK

    [x] Assert an Audit Centre Administrator CANNOT 'add_episode' - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Clinician CANNOT 'add_episode' outside own Trust - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Lead Clinician CANNOT 'add_episode' outside own Trust - response.status_code == HTTPStatus.FORBIDDEN

# Comorbidity

    [x] Assert an Audit Centre Clinician can 'add_comorbidity' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert an Audit Centre Lead Clinician can 'add_comorbidity' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can 'add_comorbidity' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can 'add_comorbidity' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can 'add_comorbidity' inside different Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can 'add_comorbidity' inside different Trust - response.status_code == HTTPStatus.OK

    [x] Assert an Audit Centre Administrator CANNOT 'add_comorbidity' - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Clinician CANNOT 'add_comorbidity' outside own Trust - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Lead Clinician CANNOT 'add_comorbidity' outside own Trust - response.status_code == HTTPStatus.FORBIDDEN

# Syndrome

    [x] Assert an Audit Centre Clinician can 'add_syndrome' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert an Audit Centre Lead Clinician can 'add_syndrome' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can 'add_syndrome' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can 'add_syndrome' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can 'add_syndrome' inside different Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can 'add_syndrome' inside different Trust - response.status_code == HTTPStatus.OK

    [x] Assert an Audit Centre Administrator CANNOT 'add_syndrome' - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Clinician CANNOT 'add_syndrome' outside own Trust - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Lead Clinician CANNOT 'add_syndrome' outside own Trust - response.status_code == HTTPStatus.FORBIDDEN


# Antiepilepsy Medicine

    [x] Assert an Audit Centre Clinician can 'add_antiepilepsy_medicine' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert an Audit Centre Lead Clinician can 'add_antiepilepsy_medicine' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can 'add_antiepilepsy_medicine' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can 'add_antiepilepsy_medicine' inside own Trust - response.status_code == HTTPStatus.OK
    [x] Assert RCPCH Audit Team can 'add_antiepilepsy_medicine' inside different Trust - response.status_code == HTTPStatus.OK
    [x] Assert Clinical Audit Team can 'add_antiepilepsy_medicine' inside different Trust - response.status_code == HTTPStatus.OK

    [x] Assert an Audit Centre Administrator CANNOT 'add_antiepilepsy_medicine' - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Clinician CANNOT 'add_antiepilepsy_medicine' outside own Trust - response.status_code == HTTPStatus.FORBIDDEN
    [x] Assert an Audit Centre Lead Clinician CANNOT 'add_antiepilepsy_medicine' outside own Trust - response.status_code == HTTPStatus.FORBIDDEN
"""

# python imports
import pytest
from http import HTTPStatus
from datetime import date
from unittest.mock import patch

# django imports
from django.test import Client
from django.urls import reverse

# E12 Imports
from epilepsy12.tests.UserDataClasses import (
    test_user_audit_centre_administrator_data,
    test_user_audit_centre_clinician_data,
    test_user_audit_centre_lead_clinician_data,
    test_user_clinicial_audit_team_data,
    test_user_rcpch_audit_team_data,
)
from epilepsy12.models import (
    Epilepsy12User,
    Organisation,
    Case,
    Registration,
    AuditProgress,
    KPI,
)
from epilepsy12.constants.user_types import RCPCH_AUDIT_TEAM
from epilepsy12.tests.view_tests.permissions_tests.perm_tests_utils import (
    twofactor_signin,
)
from epilepsy12.tests.factories import E12CaseFactory


@pytest.mark.django_db
def test_user_create_same_org_success(
    client,
    seed_groups_fixture,
    seed_users_fixture,
):
    """Integration test checking functionality of view and form.

    Simulating different E12 users with different roles attempting to create Users inside own trust.
    """

    # set up constants

    # GOSH
    TEST_USER_ORGANISATION = Organisation.objects.get(
        ods_code="RP401",
        trust__ods_code="RP4",
    )

    TEMP_CREATED_USER_FIRST_NAME = "TEMP_CREATED_USER_FIRST_NAME"

    selected_users = [
        test_user_audit_centre_lead_clinician_data.role_str,
        test_user_rcpch_audit_team_data.role_str,
        test_user_clinicial_audit_team_data.role_str,
    ]

    users = Epilepsy12User.objects.filter(first_name__in=selected_users)

    if len(users) != len(selected_users):
        assert (
            False
        ), f"Incorrect number of users selected. Requested {len(selected_users)} but queryset contains {len(users)}: {users}"

    for test_user in users:
        client.force_login(test_user)

        test_user.set_organisation_employer(
            organisation_employer=TEST_USER_ORGANISATION, is_primary=True
        )

        # OTP ENABLE
        twofactor_signin(client, test_user)

        url = reverse(
            "create_epilepsy12_user",
            kwargs={
                "organisation_id": TEST_USER_ORGANISATION.id,
                "user_type": "organisation-staff",
            },
        )

        response = client.get(url)

        assert (
            response.status_code == HTTPStatus.OK
        ), f"{test_user.first_name} (from {test_user.organisation_employer}) requested `{url}` of {TEST_USER_ORGANISATION}. Has groups: {test_user.groups.all()}. Expected 200 response status code, received {response.status_code}"

        data = {
            "title": 1,
            "email": f"{test_user.first_name}@test.com",
            "role": 1,
            "first_name": TEMP_CREATED_USER_FIRST_NAME,
            "surname": "User",
            "email_confirmed": True,
        }

        response = client.post(url, data=data)

        # This is valid form data, should redirect
        assert (
            response.status_code == HTTPStatus.FOUND
        ), f"Valid E12User form data POSTed by {test_user}, expected status_code 302, received {response.status_code}"

    assert (
        Epilepsy12User.objects.filter(first_name=TEMP_CREATED_USER_FIRST_NAME).count()
        == 3
    ), f"Logged in as 3 different people and created an e12 user with first_name = {TEMP_CREATED_USER_FIRST_NAME}. Should be 3 matches in db for this filter."


@pytest.mark.django_db
def test_user_create_diff_org_success(
    client,
):
    """Integration test checking functionality of view and form.

    RCPCH Audit Team and Clinical Audit Team roles should be able to create user in different trust.
    """

    # set up constants

    # ADDENBROOKE'S
    DIFF_TRUST_DIFF_ORGANISATION = Organisation.objects.get(
        ods_code="RGT01",
        trust__ods_code="RGT",
    )

    TEMP_CREATED_USER_FIRST_NAME = "TEMP_CREATED_USER_FIRST_NAME"

    selected_users = [
        test_user_rcpch_audit_team_data.role_str,
        test_user_clinicial_audit_team_data.role_str,
    ]

    users = Epilepsy12User.objects.filter(first_name__in=selected_users)

    if len(users) != len(selected_users):
        assert (
            False
        ), f"Incorrect number of users selected. Requested {len(selected_users)} but queryset contains {len(users)}: {users}"

    for test_user in users:
        client.force_login(test_user)

        test_user.set_organisation_employer(
            organisation_employer=Organisation.objects.get(ods_code="RP401"),
            is_primary=True,
        )

        # OTP ENABLE
        twofactor_signin(client, test_user)

        url = reverse(
            "create_epilepsy12_user",
            kwargs={
                "organisation_id": DIFF_TRUST_DIFF_ORGANISATION.id,
                "user_type": "organisation-staff",
            },
        )

        data = {
            "title": 1,
            "email": f"{test_user.first_name}@test.com",
            "role": 1,
            "first_name": TEMP_CREATED_USER_FIRST_NAME,
            "surname": "User",
            "email_confirmed": True,
        }

        response = client.post(url, data=data)

        # This is valid form data, should redirect
        assert (
            response.status_code == HTTPStatus.FOUND
        ), f"Valid E12User form data POSTed by {test_user}, expected status_code 302, received {response.status_code}"

    assert (
        Epilepsy12User.objects.filter(first_name=TEMP_CREATED_USER_FIRST_NAME).count()
        == 2
    ), f"Logged in as 2 different people and created an e12 user with first_name = {TEMP_CREATED_USER_FIRST_NAME}. Should be 2 matches in db for this filter."


@pytest.mark.django_db
def test_user_creation_forbidden(
    client,
):
    """Integration test checking functionality of view and form.

    Simulating unpermitted E12 users attempting to create Users inside own trust.

    Additionally, AUDIT_CENTRE_LEAD_CLINICIAN role CANNOT create user in different trust.
    """

    # set up constants

    # ADDENBROOKE'S
    DIFF_TRUST_DIFF_ORGANISATION = Organisation.objects.get(
        ods_code="RGT01",
        trust__ods_code="RGT",
    )

    TEMP_CREATED_USER_FIRST_NAME = "TEMP_CREATED_USER_FIRST_NAME"

    selected_users = [
        test_user_audit_centre_administrator_data.role_str,
        test_user_audit_centre_clinician_data.role_str,
    ]

    users = Epilepsy12User.objects.filter(first_name__in=selected_users)

    if len(users) != len(selected_users):
        assert (
            False
        ), f"Incorrect number of users selected. Requested {len(selected_users)} but queryset contains {len(users)}: {users}"

    for test_user in users:
        client.force_login(test_user)

        test_user.set_organisation_employer(
            organisation_employer=Organisation.objects.get(ods_code="RP401"),
            is_primary=True,
        )

        # OTP ENABLE
        twofactor_signin(client, test_user)

        url = reverse(
            "create_epilepsy12_user",
            kwargs={
                "organisation_id": DIFF_TRUST_DIFF_ORGANISATION.id,
                "user_type": "organisation-staff",
            },
        )

        response = client.get(url)

        assert (
            response.status_code == HTTPStatus.FORBIDDEN
        ), f"{test_user.first_name} (from {test_user.organisation_employer}) requested `{url}` of {DIFF_TRUST_DIFF_ORGANISATION}. Has groups: {test_user.groups.all()}. Expected {HTTPStatus.FORBIDDEN} response status code, received {response.status_code}"

        data = {
            "title": 1,
            "email": f"{test_user.first_name}@test.com",
            "role": 1,
            "first_name": TEMP_CREATED_USER_FIRST_NAME,
            "surname": "User",
            "email_confirmed": True,
        }

        response = client.post(url, data=data)

        # This is valid form data, should redirect
        assert (
            response.status_code == HTTPStatus.FORBIDDEN
        ), f"Unpermitted E12User {test_user} from {test_user.organisation_employer} attempted to create an E12User from {DIFF_TRUST_DIFF_ORGANISATION}. expected status_code {HTTPStatus.FORBIDDEN}, received {response.status_code}"

    assert (
        Epilepsy12User.objects.filter(first_name=TEMP_CREATED_USER_FIRST_NAME).count()
        == 0
    ), f"Logged in as 3 different unpermitted Users and attempted to create an e12 user with first_name = {TEMP_CREATED_USER_FIRST_NAME}. Should be 0 matches in db for this filter."


@pytest.mark.django_db
def test_rcpch_staff_can_create_rcpch_staff_user(
    client,
    seed_groups_fixture,
    seed_users_fixture,
):
    """Regression test: RCPCH staff users should be able to create new RCPCH staff users.

    The create_epilepsy12_user view accepts user_type='rcpch-staff' for creating RCPCH staff
    members. This test asserts that an RCPCH staff user can access this route and successfully
    create a new RCPCH staff user.
    """

    # GOSH - used as the organisation_id in the URL (RCPCH staff are not tied to an org)
    TEST_USER_ORGANISATION = Organisation.objects.get(
        ods_code="RP401",
        trust__ods_code="RP4",
    )

    TEMP_CREATED_USER_FIRST_NAME = "TEMP_RCPCH_STAFF_CREATED"

    test_user = Epilepsy12User.objects.get(
        first_name=test_user_rcpch_audit_team_data.role_str
    )

    client.force_login(test_user)

    test_user.set_organisation_employer(
        organisation_employer=TEST_USER_ORGANISATION, is_primary=True
    )

    # OTP ENABLE
    twofactor_signin(client, test_user)

    url = reverse(
        "create_epilepsy12_user",
        kwargs={
            "organisation_id": TEST_USER_ORGANISATION.id,
            "user_type": "rcpch-staff",
        },
    )

    response = client.get(url)

    assert (
        response.status_code == HTTPStatus.OK
    ), f"RCPCH staff user requested `{url}`. Expected {HTTPStatus.OK}, received {response.status_code}"

    data = {
        "title": 1,
        "email": f"{TEMP_CREATED_USER_FIRST_NAME}@rcpch.ac.uk",
        "role": RCPCH_AUDIT_TEAM,
        "first_name": TEMP_CREATED_USER_FIRST_NAME,
        "surname": "Staff",
        "email_confirmed": True,
    }

    response = client.post(url, data=data)

    assert (
        response.status_code == HTTPStatus.FOUND
    ), f"RCPCH staff user POSTed valid data to `{url}`. Expected {HTTPStatus.FOUND}, received {response.status_code}"

    assert (
        Epilepsy12User.objects.filter(first_name=TEMP_CREATED_USER_FIRST_NAME).count()
        == 1
    ), f"Expected 1 newly created RCPCH staff user with first_name={TEMP_CREATED_USER_FIRST_NAME}, found 0."


@pytest.mark.django_db
def test_superuser_can_create_rcpch_staff_user(
    client,
    seed_groups_fixture,
    seed_users_fixture,
    e12_user_factory,
):
    """Regression test: superusers must be able to create new RCPCH staff users.

    A superuser clicking 'Add a new RCPCH Staff User' used to get a 403. The
    rcpch-staff route now checks can_manage_rcpch_audit_team_users, which
    superusers hold implicitly. Asserts both GET and POST succeed for a
    superuser who isn't in any group.
    """

    # GOSH - used as the organisation_id in the URL (RCPCH staff are not tied to an org)
    TEST_USER_ORGANISATION = Organisation.objects.get(
        ods_code="RP401",
        trust__ods_code="RP4",
    )

    TEMP_CREATED_USER_FIRST_NAME = "TEMP_RCPCH_STAFF_CREATED_BY_SUPERUSER"

    # a superuser with no groups: access comes from is_superuser alone
    superuser = e12_user_factory(
        is_superuser=True,
        role=RCPCH_AUDIT_TEAM,
    )
    superuser.refresh_from_db()

    client.force_login(superuser)
    twofactor_signin(client, superuser)

    url = reverse(
        "create_epilepsy12_user",
        kwargs={
            "organisation_id": TEST_USER_ORGANISATION.id,
            "user_type": "rcpch-staff",
        },
    )

    response = client.get(url)

    assert (
        response.status_code == HTTPStatus.OK
    ), f"Superuser requested `{url}`. Expected {HTTPStatus.OK}, received {response.status_code}"

    data = {
        "title": 1,
        "email": f"{TEMP_CREATED_USER_FIRST_NAME}@rcpch.ac.uk",
        "role": RCPCH_AUDIT_TEAM,
        "first_name": TEMP_CREATED_USER_FIRST_NAME,
        "surname": "Staff",
        "email_confirmed": True,
    }

    response = client.post(url, data=data)

    assert (
        response.status_code == HTTPStatus.FOUND
    ), f"Superuser POSTed valid data to `{url}`. Expected {HTTPStatus.FOUND}, received {response.status_code}"

    assert (
        Epilepsy12User.objects.filter(first_name=TEMP_CREATED_USER_FIRST_NAME).count()
        == 1
    ), f"Expected 1 newly created RCPCH staff user with first_name={TEMP_CREATED_USER_FIRST_NAME}, found 0."


@pytest.mark.django_db
@patch("epilepsy12.models_folder.case.coordinates_for_postcode")
def test_patient_create_success(
    mock_coords,
    client,
):
    mock_coords.return_value = (-0.1234, 51.5678)
    """Integration test checking functionality of view and form.

    Simulating different E12 users with different roles attempting to create Patients inside own trust.
    """

    # set up constants

    # GOSH
    TEST_USER_ORGANISATION = Organisation.objects.get(
        ods_code="RP401",
        trust__ods_code="RP4",
    )

    # ADDENBROOKE'S
    DIFF_TRUST_DIFF_ORGANISATION = Organisation.objects.get(
        ods_code="RGT01",
        trust__ods_code="RGT",
    )

    TEST_FIRST_NAME = "TEST_FIRST_NAME"

    selected_users = [
        test_user_audit_centre_administrator_data.role_str,
        test_user_audit_centre_clinician_data.role_str,
        test_user_audit_centre_lead_clinician_data.role_str,
        test_user_rcpch_audit_team_data.role_str,
        test_user_clinicial_audit_team_data.role_str,
    ]

    users = Epilepsy12User.objects.filter(first_name__in=selected_users)

    if len(users) != len(selected_users):
        assert (
            False
        ), f"Incorrect number of users selected. Requested {len(selected_users)} but queryset contains {len(users)}: {users}"

    for test_user in users:
        client.force_login(test_user)

        test_user.set_organisation_employer(
            organisation_employer=TEST_USER_ORGANISATION, is_primary=True
        )

        # OTP ENABLE
        twofactor_signin(client, test_user)

        url = reverse(
            "create_case",
            kwargs={
                "organisation_id": TEST_USER_ORGANISATION.id,
            },
        )

        response = client.get(url)

        assert (
            response.status_code == HTTPStatus.OK
        ), f"{test_user.first_name} (from {test_user.organisation_employer}) requested `{url}` of {TEST_USER_ORGANISATION}. Has groups: {test_user.groups.all()}. Expected 200 response status code, received {response.status_code}"

        data = {
            "first_name": TEST_FIRST_NAME,
            "surname": "Chandran",
            "date_of_birth": date(2023, 6, 15),
            "sex": "1",
            "nhs_number": "400 0000 012",
            "postcode": "SW1A 1AA",
            "ethnicity": "N",
        }

        response = client.post(url, data=data)

        # This is valid form data, should redirect
        assert (
            response.status_code == HTTPStatus.FOUND
        ), f"Valid Case form data POSTed by {test_user}, expected status_code {HTTPStatus.FOUND}, received {response.status_code}"

        assert Case.objects.filter(
            first_name=TEST_FIRST_NAME
        ).exists(), f"Logged in as {test_user} and created Case at {url}. Created Case not found in db."

        # Remove Case for next user
        Case.objects.filter(first_name=TEST_FIRST_NAME).delete()

        # Additionally RCPCH_AUDIT_TEAM and CLINICAL_AUDIT_TEAM can create Case in different Trust
        if test_user.first_name in [
            test_user_rcpch_audit_team_data.role_str,
            test_user_clinicial_audit_team_data.role_str,
        ]:
            url = reverse(
                "create_case",
                kwargs={
                    "organisation_id": DIFF_TRUST_DIFF_ORGANISATION.id,
                },
            )

            response = client.get(url)

            assert (
                response.status_code == HTTPStatus.OK
            ), f"{test_user.first_name} (from {test_user.organisation_employer}) requested `{url}` of {DIFF_TRUST_DIFF_ORGANISATION}. Has groups: {test_user.groups.all()}. Expected 200 response status code, received {response.status_code}"

            data = {
                "first_name": TEST_FIRST_NAME,
                "surname": "Chandran",
                "date_of_birth": date(2023, 6, 15),
                "sex": "1",
                "nhs_number": "400 0000 012",
                "postcode": "SW1A 1AA",
                "ethnicity": "N",
            }

            response = client.post(url, data=data)

            # This is valid form data, should redirect
            assert (
                response.status_code == HTTPStatus.FOUND
            ), f"Valid Case form data POSTed by {test_user}, expected status_code 302, received {response.status_code}"

            assert Case.objects.filter(
                first_name=TEST_FIRST_NAME
            ).exists(), f"Logged in as {test_user} and created Case at {url}. Created Case not found in db."

            # Remove Case for next user
            Case.objects.filter(first_name=TEST_FIRST_NAME).delete()


@pytest.mark.django_db
def test_patient_creation_forbidden(
    client,
):
    """Integration test checking functionality of view and form.

    Simulating unpermitted E12 Users attempting to create patients.

    Additionally, AUDIT_CENTRE_LEAD_CLINICIAN role only NOT ALLOWED to create patient in different trust.
    """

    # set up constants

    # ADDENBROOKE'S
    DIFF_TRUST_DIFF_ORGANISATION = Organisation.objects.get(
        ods_code="RGT01",
        trust__ods_code="RGT",
    )

    TEST_FIRST_NAME = "TEST_FIRST_NAME"

    selected_users = [
        test_user_audit_centre_administrator_data.role_str,
        test_user_audit_centre_clinician_data.role_str,
        test_user_audit_centre_lead_clinician_data.role_str,
    ]

    users = Epilepsy12User.objects.filter(first_name__in=selected_users)

    if len(users) != len(selected_users):
        assert (
            False
        ), f"Incorrect number of users selected. Requested {len(selected_users)} but queryset contains {len(users)}: {users}"

    for test_user in users:
        client.force_login(test_user)

        test_user.set_organisation_employer(
            organisation_employer=Organisation.objects.get(ods_code="RP401"),
            is_primary=True,
        )

        # OTP ENABLE
        twofactor_signin(client, test_user)

        url = reverse(
            "create_case",
            kwargs={
                "organisation_id": DIFF_TRUST_DIFF_ORGANISATION.id,
            },
        )

        response = client.get(url)

        assert (
            response.status_code == HTTPStatus.FORBIDDEN
        ), f"{test_user.first_name} (from {test_user.organisation_employer}) requested `{url}` of {DIFF_TRUST_DIFF_ORGANISATION}. Has groups: {test_user.groups.all()}. Expected {HTTPStatus.FORBIDDEN} status code, received {response.status_code}"

        data = {
            "first_name": TEST_FIRST_NAME,
            "surname": "Chandran",
            "date_of_birth": date(2023, 6, 15),
            "sex": "1",
            "nhs_number": "400 0000 012",
            "postcode": "SW1A 1AA",
            "ethnicity": "N",
        }

        response = client.post(url, data=data)

        # This is valid form data but should be forbidden
        assert (
            response.status_code == HTTPStatus.FORBIDDEN
        ), f"Valid Case form data POSTed by unpermitted {test_user}, expected status_code {HTTPStatus.FORBIDDEN}, received {response.status_code}"

        assert not Case.objects.filter(
            first_name=TEST_FIRST_NAME
        ).exists(), f"Logged in as {test_user} and attempted to Case at {url}. Unpermitted so Case should not be created."


@pytest.mark.django_db
def test_add_episode_comorbidity_syndrome_aem_success(client, e12_case_factory):
    """
    Simulating different permitted E12 Roles request.POSTing to the following htmx urls:

        - `add_episode`
        - `add_comorbidity`
        - `add_syndrome`
        - `add_antiepilepsy_medicine`

    Additionally, RCPCH_AUDIT_TEAM and CLINICAL_AUDIT_TEAM can add Episode in different Trust.
    """
    # set up constants

    # GOSH
    TEST_USER_ORGANISATION = Organisation.objects.get(
        ods_code="RP401",
        trust__ods_code="RP4",
    )

    # ADDENBROOKE'S
    DIFF_TRUST_DIFF_ORGANISATION = Organisation.objects.get(
        ods_code="RGT01",
        trust__ods_code="RGT",
    )

    CASE_FROM_SAME_ORG = e12_case_factory(
        first_name=f"child_{TEST_USER_ORGANISATION.name}",
        organisations__organisation=TEST_USER_ORGANISATION,
        registration__first_paediatric_assessment_date=date.today(),
    )

    URLS = [
        "add_episode",
        "add_comorbidity",
        "add_syndrome",
        "add_antiepilepsy_medicine",
    ]

    selected_users = [
        test_user_audit_centre_clinician_data.role_str,
        test_user_audit_centre_lead_clinician_data.role_str,
        test_user_rcpch_audit_team_data.role_str,
        test_user_clinicial_audit_team_data.role_str,
    ]

    users = Epilepsy12User.objects.filter(first_name__in=selected_users)

    if len(users) != len(selected_users):
        assert (
            False
        ), f"Incorrect number of users selected. Requested {len(selected_users)} but queryset contains {len(users)}: {users}"

    for test_user in users:
        client.force_login(test_user)

        test_user.set_organisation_employer(
            organisation_employer=TEST_USER_ORGANISATION, is_primary=True
        )

        # OTP ENABLE
        twofactor_signin(client, test_user)

        for url in URLS:
            if url == "add_antiepilepsy_medicine":
                kwargs = {
                    "management_id": CASE_FROM_SAME_ORG.registration.management.id,
                    "is_rescue_medicine": "is_rescue_medicine",
                }
            else:
                kwargs = {
                    "multiaxial_diagnosis_id": CASE_FROM_SAME_ORG.registration.multiaxialdiagnosis.id
                }

            response = client.post(
                reverse(
                    url,
                    kwargs=kwargs,
                ),
                headers={"Hx-Request": "true"},
            )

            assert (
                response.status_code == HTTPStatus.OK
            ), f"{test_user} from {test_user.organisation_employer} with perms {test_user.groups.all()} request.POSTed to {url} for Case from {TEST_USER_ORGANISATION}. Expected {HTTPStatus.OK}, received {response.status_code}"

            # Additional test for RCPCH_AUDIT_TEAM and CLINICAL_AUDIT_TEAM adding in different Trust
            if test_user.first_name in [
                test_user_rcpch_audit_team_data.role_str,
                test_user_clinicial_audit_team_data.role_str,
            ]:
                response = client.post(
                    reverse(
                        url,
                        kwargs=kwargs,
                    ),
                    headers={"Hx-Request": "true"},
                )

                assert (
                    response.status_code == HTTPStatus.OK
                ), f"{test_user} from {test_user.organisation_employer} with perms {test_user.groups.all()} request.POSTed to {url} for Case from {DIFF_TRUST_DIFF_ORGANISATION}. Expected {HTTPStatus.OK}, received {response.status_code}"


@pytest.mark.django_db
def test_add_episode_comorbidity_syndrome_aem_forbidden(client, e12_case_factory):
    """
    Simulating different unauthorized E12 Roles adding Episodes for Case in same / diff Trust.

    - `add_episode`
    - `add_comorbidity`
    - `add_syndrome`
    - `add_antiepilepsy_medicine`

    """
    # set up constants

    # GOSH
    TEST_USER_ORGANISATION = Organisation.objects.get(
        ods_code="RP401",
        trust__ods_code="RP4",
    )

    # ADDENBROOKE'S
    DIFF_TRUST_DIFF_ORGANISATION = Organisation.objects.get(
        ods_code="RGT01",
        trust__ods_code="RGT",
    )

    CASE_FROM_SAME_ORG = e12_case_factory(
        first_name=f"child_{TEST_USER_ORGANISATION.name}",
        organisations__organisation=TEST_USER_ORGANISATION,
    )

    CASE_FROM_DIFF_ORG = e12_case_factory(
        first_name=f"child_{DIFF_TRUST_DIFF_ORGANISATION.name}",
        organisations__organisation=DIFF_TRUST_DIFF_ORGANISATION,
    )

    selected_users = [
        test_user_audit_centre_administrator_data.role_str,
        test_user_audit_centre_clinician_data.role_str,
        test_user_audit_centre_lead_clinician_data.role_str,
    ]

    users = Epilepsy12User.objects.filter(first_name__in=selected_users)

    if len(users) != len(selected_users):
        assert (
            False
        ), f"Incorrect number of users selected. Requested {len(selected_users)} but queryset contains {len(users)}: {users}"

    for test_user in users:
        client.force_login(test_user)

        test_user.set_organisation_employer(
            organisation_employer=TEST_USER_ORGANISATION, is_primary=True
        )

        URLS = [
            "add_episode",
            "add_comorbidity",
            "add_syndrome",
            "add_antiepilepsy_medicine",
        ]

        for url in URLS:
            if (
                test_user.first_name
                == test_user_audit_centre_administrator_data.role_str
            ):
                CASE = CASE_FROM_SAME_ORG

            # Other users only forbidden from doing action in different Trust
            else:
                CASE = CASE_FROM_DIFF_ORG

            if url == "add_antiepilepsy_medicine":
                kwargs = {
                    "management_id": CASE.registration.management.id,
                    "is_rescue_medicine": "is_rescue_medicine",
                }
            else:
                kwargs = {
                    "multiaxial_diagnosis_id": CASE.registration.multiaxialdiagnosis.id
                }

            response = client.post(
                reverse(
                    url,
                    kwargs=kwargs,
                ),
                headers={"Hx-Request": "true"},
            )

            assert (
                response.status_code == HTTPStatus.FORBIDDEN
            ), f"{test_user} from {test_user.organisation_employer} with perms {test_user.groups.all()} request.POSTed to `{url}` for Case from {CASE.organisations.all()}. Expected {HTTPStatus.FORBIDDEN}, received {response.status_code}"


# https://github.com/rcpch/rcpch-audit-engine/issues/1373
@pytest.mark.django_db
def test_lead_clinicians_can_confirm_eligibility(client, seed_groups_fixture, seed_users_fixture):
    # Set up test organisation (GOSH)
    TEST_USER_ORGANISATION = Organisation.objects.get(
        ods_code="RP401",
        trust__ods_code="RP4",
    )
    
    # Get the lead clinician test user
    lead_clinician = Epilepsy12User.objects.get(
        first_name=test_user_audit_centre_lead_clinician_data.role_str
    )
    
    # Set organisation employer for the lead clinician
    lead_clinician.set_organisation_employer(
        organisation_employer=TEST_USER_ORGANISATION,
        is_primary=True
    )
    
    # Create a Case without a Registration (registration=None prevents auto-creation)
    case = E12CaseFactory.create(
        first_name="TestChild",
        surname="ForRegistration",
        organisations__organisation=TEST_USER_ORGANISATION,
        registration=None,  # Prevent factory from auto-creating registration
    )
    
    # Verify no registration exists
    assert not Registration.objects.filter(case=case).exists(), \
        "Registration should not exist before accessing register endpoint"
    
    # Log in as lead clinician
    client.force_login(lead_clinician)
    
    # Enable 2FA
    twofactor_signin(client, lead_clinician)
    
    start = reverse("start_registration", kwargs={"case_id": case.pk})
    page = reverse("register", kwargs={"case_id": case.pk})
    progress_count = AuditProgress.objects.count()
    kpi_count = KPI.objects.count()
    assert client.get(page).status_code == HTTPStatus.NOT_FOUND
    assert client.get(start).status_code == HTTPStatus.METHOD_NOT_ALLOWED
    assert not Registration.objects.filter(case=case).exists()
    assert AuditProgress.objects.count() == progress_count
    assert KPI.objects.count() == kpi_count

    for view in ("cases", "case_filter_list"):
        listing = client.get(
            reverse(view, kwargs={"organisation_id": TEST_USER_ORGANISATION.pk}),
            {"cohort": "all_children"},
        )
        assert f'method="post" action="{start}"' in listing.content.decode()

    for _ in range(2):
        response = client.post(start)
        assert response.status_code == HTTPStatus.FOUND
        assert response.url == page

    registration = Registration.objects.get(case=case)
    assert registration.kpi.organisation == TEST_USER_ORGANISATION
    assert AuditProgress.objects.count() == progress_count + 1
    assert KPI.objects.count() == kpi_count + 1
    with patch(
        "epilepsy12.common_view_functions.recalculate_form_generate_response.calculate_kpis"
    ) as calculate:
        assert client.get(page).status_code == HTTPStatus.OK
        calculate.assert_not_called()


@pytest.mark.django_db
@pytest.mark.parametrize("reason", ["view_only", "locked", "other_trust", "missing_csrf"])
def test_registration_creation_denied(reason, seed_users_fixture, e12_case_factory):
    client = Client(enforce_csrf_checks=reason == "missing_csrf")
    role = (
        test_user_audit_centre_administrator_data
        if reason == "view_only"
        else test_user_audit_centre_lead_clinician_data
    )
    user = Epilepsy12User.objects.get(first_name=role.role_str)
    org = Organisation.objects.get(ods_code="RGT01" if reason == "other_trust" else "RP401")
    case = e12_case_factory(
        organisations__organisation=org, registration=None, locked=reason == "locked"
    )
    client.force_login(user)
    twofactor_signin(client, user)
    counts = (AuditProgress.objects.count(), KPI.objects.count())
    response = client.post(reverse("start_registration", kwargs={"case_id": case.pk}))
    assert response.status_code == HTTPStatus.FORBIDDEN
    assert not Registration.objects.filter(case=case).exists()
    assert (AuditProgress.objects.count(), KPI.objects.count()) == counts
