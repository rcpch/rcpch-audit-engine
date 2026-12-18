from datetime import date
from types import SimpleNamespace

import pytest
from django.apps import apps
from django.core.management.base import CommandError
from django.db import connection

from epilepsy12.management.commands.propose_cohort import migration_source, proposal
from epilepsy12.models import AuditPeriod


def test_propose_only_when_due():
    last = SimpleNamespace(cohort_number=9, recruitment_end_date=date(2026, 12, 31))
    assert proposal(last, date(2026, 10, 2)) is None
    values = proposal(last, date(2026, 10, 3))
    assert values['submission_deadline'] == date(2029, 1, 9)
    assert values['data_collection_end_date'] == date(2028, 12, 31)
    assert values['recruitment_end_date'] == date(2027, 12, 31)
    assert proposal(SimpleNamespace(**values), date(2026, 12, 31)) is None
    last.recruitment_end_date = date(2026, 12, 30)
    with pytest.raises(CommandError):
        proposal(last, date(2026, 12, 1))


@pytest.mark.django_db
def test_migration_preserves_manual_changes_and_rejects_overlap():
    last = AuditPeriod.objects.by_cohort(9)
    AuditPeriod.objects.filter(cohort_number__gt=9).delete()
    namespace = {}
    exec(migration_source('previous', proposal(last, date(2026, 12, 31))), namespace)
    seed = namespace['Migration'].operations[0].code
    editor = SimpleNamespace(connection=connection)
    last.recruitment_end_date = date(2027, 1, 1)
    last.save()
    with pytest.raises(RuntimeError, match='overlap'):
        seed(apps, editor)
    last.recruitment_end_date = date(2026, 12, 31)
    last.save()
    seed(apps, editor)
    assert AuditPeriod.objects.for_first_paediatric_assessment_date(date(2026, 12, 31)) == last
    new = AuditPeriod.objects.for_first_paediatric_assessment_date(date(2027, 1, 1))
    assert new.cohort_number == 10 and new.is_visible and new.slug == 'cohort-10'
    new.submission_deadline = date(2029, 1, 15)
    new.save()
    seed(apps, editor)
    assert AuditPeriod.objects.get(cohort_number=10).submission_deadline == date(2029, 1, 15)
