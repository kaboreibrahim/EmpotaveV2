from django.db import migrations


def create_missing_client_profiles(apps, schema_editor):
    Users = apps.get_model('users', 'Users')
    Client = apps.get_model('users', 'Client')
    database = schema_editor.connection.alias
    for user in Users.objects.using(database).filter(user_type='client').iterator():
        existing = Client._base_manager.using(database).filter(user_id=user.pk).first()
        if existing:
            if existing.deleted:
                existing.deleted = None
                existing.deleted_by_cascade = False
                existing.save(update_fields=['deleted', 'deleted_by_cascade'])
        else:
            Client.objects.using(database).create(user_id=user.pk)


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0013_client_adresse'),
    ]

    operations = [
        migrations.RunPython(create_missing_client_profiles, migrations.RunPython.noop),
    ]
