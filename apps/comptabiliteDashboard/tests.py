from django.test import TestCase
from django.urls import reverse

from apps.DashboardPersonnel.views.dossier.create import DossierForm
from apps.facturation.forms import FactureForm
from apps.users.models import Client, PersonnelComptable, Users


class ClientSynchronizationTests(TestCase):
    def test_client_user_creation_creates_one_profile_and_invoice_choice(self):
        user = Users.objects.create_user(
            username='customer-one', password='temporary-password',
            first_name='Awa', last_name='Traore', user_type='client',
        )

        client = Client.objects.get(user=user)
        self.assertEqual(Client.objects.filter(user=user).count(), 1)
        self.assertTrue(FactureForm().fields['client'].queryset.filter(pk=client.pk).exists())
        self.assertTrue(DossierForm().fields['id_client'].queryset.filter(pk=client.pk).exists())

    def test_comptabilite_can_create_list_and_invoice_client(self):
        accounting_user = Users.objects.create_user(
            username='accounting-one', password='temporary-password', user_type='comptable',
        )
        self.assertTrue(PersonnelComptable.objects.filter(user=accounting_user).exists())
        self.client.force_login(accounting_user)

        response = self.client.post(reverse('comptabiliteDashboard:client-creer'), {
            'username': 'new-customer',
            'first_name': 'Mariam',
            'last_name': 'Diallo',
            'email': 'mariam@example.test',
            'numero': '+22501020304',
            'code_client': 'CLI-008',
            'adresse': 'Abidjan',
        })

        self.assertRedirects(response, reverse('comptabiliteDashboard:client-liste'))
        user = Users.objects.get(username='new-customer', user_type='client')
        client = Client.objects.get(user=user)
        self.assertEqual(client.code_client, 'CLI-008')
        self.assertTrue(FactureForm().fields['client'].queryset.filter(pk=client.pk).exists())
        self.assertTrue(DossierForm().fields['id_client'].queryset.filter(pk=client.pk).exists())
        self.assertContains(self.client.get(reverse('comptabiliteDashboard:client-liste')), 'Mariam Diallo')

    def test_non_accounting_user_cannot_access_client_management(self):
        user = Users.objects.create_user(
            username='regular-user', password='temporary-password', user_type='personnel',
        )
        self.client.force_login(user)
        response = self.client.get(reverse('comptabiliteDashboard:client-liste'))
        self.assertEqual(response.status_code, 403)

    def test_saving_existing_client_user_does_not_duplicate_profile(self):
        user = Users.objects.create_user(
            username='customer-two', password='temporary-password', user_type='client',
        )
        user.first_name = 'Updated'
        user.save()
        self.assertEqual(Client.objects.filter(user=user).count(), 1)
