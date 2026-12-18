from datetime import timedelta

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from epilepsy12.models import AuditPeriod


class Command(BaseCommand):
    help = 'Check uninterrupted recruitment coverage from today through 90 days ahead.'

    def handle(self, **options):
        today = timezone.localdate()
        horizon = today + timedelta(days=90)
        periods = AuditPeriod.objects.filter(
            recruitment_end_date__gte=today, recruitment_start_date__lte=horizon
        ).order_by('recruitment_start_date')
        required = today
        for period in periods:
            if period.recruitment_start_date > required:
                break
            if not period.is_visible:
                raise CommandError(f'Cohort {period.cohort_number} is hidden. Check Audit periods in admin.')
            if period.recruitment_start_date < required and required != today:
                raise CommandError(f'Overlapping recruitment dates at cohort {period.cohort_number}.')
            required = period.recruitment_end_date + timedelta(days=1)
        if required <= horizon:
            raise CommandError(
                f'No recruitment period covers {required}. Check Audit periods in admin '
                'and arrange a reviewed seed migration before recruitment is affected (#1411).'
            )
        self.stdout.write(f'Recruitment covered from {today} through {horizon}.')
