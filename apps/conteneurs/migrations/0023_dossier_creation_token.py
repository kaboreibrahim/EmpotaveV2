from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('conteneurs', '0022_dossier_id_cliententreprise_dossier_sortie_stock_id_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='dossier',
            name='creation_token',
            field=models.UUIDField(blank=True, null=True, unique=True),
        ),
    ]
