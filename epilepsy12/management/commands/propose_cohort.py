"""Write a proposed migration for review, using a freshly migrated CI database."""
from datetime import date, timedelta
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import connection
from django.db.migrations.loader import MigrationLoader
from django.utils import timezone

from epilepsy12.general_functions.date_functions import nth_tuesday_of_year
from epilepsy12.models import AuditPeriod


def proposal(last, today):
    if last is None or last.cohort_number < 9:
        raise CommandError('Check the historical audit periods before proposing a new one.')
    number = last.cohort_number + 1
    year = 2017 + number
    start = date(year, 1, 1)
    if last.recruitment_end_date != start - timedelta(days=1):
        raise CommandError('Unexpected recruitment end date. Review the transition manually.')
    if start > today + timedelta(days=90):
        return None
    return dict(
        cohort_number=number,
        recruitment_start_date=start,
        recruitment_end_date=date(year, 12, 31),
        data_collection_end_date=date(year + 1, 12, 31),
        submission_deadline=nth_tuesday_of_year(year + 2, n=2),
        slug=f'cohort-{number}',
        is_visible=True,
    )


def migration_source(previous, values):
    return f'''import datetime

from django.db import migrations


def seed(apps, schema_editor):
    periods = apps.get_model("epilepsy12", "AuditPeriod").objects.using(schema_editor.connection.alias)
    values = {values!r}
    number = values["cohort_number"]
    if periods.filter(cohort_number=number).exists():
        return  # Preserve manual seeds, visibility and deadline changes.
    if periods.filter(
        recruitment_start_date__lte=values["recruitment_end_date"],
        recruitment_end_date__gte=values["recruitment_start_date"],
    ).exists():
        raise RuntimeError("Recruitment dates overlap an existing audit period")
    periods.get_or_create(cohort_number=number, defaults=values)


class Migration(migrations.Migration):
    dependencies = [("epilepsy12", {previous!r})]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
'''


class Command(BaseCommand):
    help = 'Generate one annual seed migration for review. Does not apply it.'

    def handle(self, **options):
        last = AuditPeriod.objects.order_by('-recruitment_end_date').first()
        values = proposal(last, timezone.localdate())
        if not values:
            self.stdout.write('No new cohort due.')
            return
        loader = MigrationLoader(connection)
        leaves = loader.graph.leaf_nodes('epilepsy12')
        if len(leaves) != 1 or leaves[0] not in loader.applied_migrations:
            raise CommandError('Expected one fully migrated epilepsy12 branch.')
        previous = leaves[0][1]
        sequence = int(previous.split('_')[0]) + 1
        directory = Path(__file__).resolve().parents[2] / 'migrations'
        path = directory / f"{sequence:04d}_seed_cohort_{values['cohort_number']}.py"
        with path.open('x') as output:
            output.write(migration_source(previous, values))
        self.stdout.write(path.name)
