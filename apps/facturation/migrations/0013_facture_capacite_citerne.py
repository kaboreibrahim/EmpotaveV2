import decimal

import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('facturation', '0012_type_conteneur_facture'),
    ]

    operations = [
        migrations.AddField(
            model_name='facture',
            name='capacite_citerne',
            field=models.DecimalField(
                blank=True,
                decimal_places=2,
                max_digits=12,
                null=True,
                validators=[django.core.validators.MinValueValidator(decimal.Decimal('0.01'))],
                verbose_name='Capacité par citerne (litres)',
            ),
        ),
    ]
