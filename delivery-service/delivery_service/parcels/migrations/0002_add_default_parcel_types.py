from django.db import migrations

def create_initial_statuses(apps, schema_editor):
    ParcelType = apps.get_model('parcels', 'ParcelType')

    parcel_types = ['Одежда', 'Электроника', 'Разное']
    for name in parcel_types:
        ParcelType.objects.get_or_create(name=name)


# def delete_initial_statuses(apps, schema_editor):
#     Status = apps.get_model('parcels', 'Status')
#     Status.objects.filter(name__in=['Draft', 'Published', 'Archived']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('parcels', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_initial_statuses),
    ]
