from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('facturation', '0011_incoterm_cip_dap_cpt_ddp_dpu'),
    ]

    operations = [
        migrations.AddField(
            model_name='facture',
            name='type_conteneur',
            field=models.CharField(
                choices=[('TC20', "TC 20'"), ('TC40', "TC 40'"), ('CITERNE', 'Citerne')],
                default='TC20',
                max_length=7,
                verbose_name='Type de conteneur',
            ),
        ),
        migrations.AlterField(
            model_name='facture',
            name='conditionnement',
            field=models.CharField(
                choices=[
                    ('FLEXITANKS', 'Flexitanks'),
                    ('ISO_TANKS', 'ISO Tanks'),
                    ('HEATING_PADS', 'Heating Pads'),
                    ('FLEXITANKS_HEATING', 'Flexitanks & Heating'),
                    ('OTHER', 'Other'),
                    ('CITERNE', 'Citerne'),
                ],
                default='ISO_TANKS',
                max_length=20,
            ),
        ),
    ]
