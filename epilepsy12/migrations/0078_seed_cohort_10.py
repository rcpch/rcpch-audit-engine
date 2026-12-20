import datetime

from django.db import migrations


def seed(apps, schema_editor):
    periods = apps.get_model("epilepsy12", "AuditPeriod").objects.using(schema_editor.connection.alias)
    values = {'cohort_number': 10, 'recruitment_start_date': datetime.date(2027, 1, 1), 'recruitment_end_date': datetime.date(2027, 12, 31), 'data_collection_end_date': datetime.date(2028, 12, 31), 'submission_deadline': datetime.date(2029, 1, 9), 'slug': 'cohort-10', 'is_visible': True}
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
    dependencies = [("epilepsy12", '0077_entra_id_device')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
