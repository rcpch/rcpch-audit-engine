from datetime import date

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError

from epilepsy12.models import AuditPeriod


@pytest.mark.django_db
@pytest.mark.parametrize('today,missing', [
    (date(2026, 10, 2), None),
    (date(2026, 10, 3), '2027-01-01'),
    (date(2027, 1, 2), '2027-01-02'),
])
def test_recruitment_horizon(monkeypatch, today, missing):
    monkeypatch.setattr('django.utils.timezone.localdate', lambda: today)
    AuditPeriod.objects.filter(cohort_number__gt=9).delete()
    if missing:
        with pytest.raises(CommandError, match=missing):
            call_command('check_cohort_coverage')
    else:
        call_command('check_cohort_coverage')


@pytest.mark.django_db
def test_recruitment_gap_before_later_period(monkeypatch):
    monkeypatch.setattr('django.utils.timezone.localdate', lambda: date(2025, 12, 20))
    call_command('check_cohort_coverage')
    AuditPeriod.objects.filter(cohort_number=9).update(recruitment_start_date=date(2026, 1, 2))
    with pytest.raises(CommandError, match='2026-01-01'):
        call_command('check_cohort_coverage')
