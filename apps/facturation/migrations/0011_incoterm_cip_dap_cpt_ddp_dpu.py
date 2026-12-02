from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('facturation', '0010_groupe_comptable_facturation'),
    ]

    operations = [
        migrations.AlterField(
            model_name='facture',
            name='incoterm',
            field=models.CharField(
                choices=[
                    ('SS1', "SS1 — EXW (Départ entrepôt Oils of Africa)"),
                    ('SS2', 'SS2 — EXW + Assistance technique'),
                    ('SS3', 'SS3 — FOB (Free On Board)'),
                    ('SS4', 'SS4 — CFR (Cost and Freight)'),
                    ('SS5', 'SS5 — CIF (Cost, Insurance and Freight)'),
                    ('CIP', "CIP — Carriage and Insurance Paid To (Port et assurance payés jusqu'à)"),
                    ('DAP', 'DAP — Delivered at Place (Rendu au lieu de destination)'),
                    ('CPT', 'CPT — Carriage Paid To (Port payé jusqu\'à)'),
                    ('DDP', 'DDP — Delivered Duty Paid (Rendu droits acquittés)'),
                    ('DPU', 'DPU — Delivered at Place Unloaded (Rendu au lieu de destination déchargé)'),
                ],
                max_length=3,
            ),
        ),
    ]
