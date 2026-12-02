from django import forms
from django.contrib import messages
from django.db import transaction
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import FormView, ListView

from apps.users.models import Client, Users

from ..mixins import ComptableRequiredMixin


class ClientCreateForm(forms.Form):
    username = forms.CharField(label="Identifiant", max_length=150)
    first_name = forms.CharField(label="Prénom", max_length=150)
    last_name = forms.CharField(label="Nom", max_length=150)
    email = forms.EmailField(label="Adresse e-mail", required=False)
    numero = forms.CharField(label="Téléphone", max_length=20, required=False)
    code_client = forms.CharField(label="Code client", max_length=100, required=False)
    adresse = forms.CharField(label="Adresse", required=False, widget=forms.Textarea(attrs={"rows": 3}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        css = (
            "w-full rounded-lg border border-outline-variant bg-surface-container-lowest "
            "px-3 py-2.5 text-body-md text-on-surface focus:border-primary "
            "focus:outline-none focus:ring-1 focus:ring-primary"
        )
        for field in self.fields.values():
            field.widget.attrs['class'] = css

    def clean_username(self):
        username = self.cleaned_data['username'].strip()
        if Users.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Cet identifiant est déjà utilisé.")
        return username

    def save(self):
        with transaction.atomic():
            user = Users(
                username=self.cleaned_data['username'],
                first_name=self.cleaned_data['first_name'],
                last_name=self.cleaned_data['last_name'],
                email=self.cleaned_data['email'],
                numero=self.cleaned_data['numero'],
                user_type='client',
                is_active=True,
                is_verified=True,
            )
            user.set_unusable_password()
            user.save()
            client, _ = Client.all_objects.get_or_create(user=user)
            if client.deleted:
                client.undelete()
            client.code_client = self.cleaned_data['code_client'] or None
            client.adresse = self.cleaned_data['adresse'] or None
            client.save(update_fields=['code_client', 'adresse'])
            return client


class ClientListView(ComptableRequiredMixin, ListView):
    model = Client
    template_name = 'comptabiliteDashboard/client/liste.html'
    context_object_name = 'clients'
    paginate_by = 25

    def get_queryset(self):
        queryset = Client.objects.select_related('user').order_by('user__last_name', 'user__first_name', 'user__username')
        search = self.request.GET.get('q', '').strip()
        if search:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(user__username__icontains=search)
                | Q(user__first_name__icontains=search)
                | Q(user__last_name__icontains=search)
                | Q(user__email__icontains=search)
                | Q(code_client__icontains=search)
            )
        return queryset


class ClientCreateView(ComptableRequiredMixin, FormView):
    form_class = ClientCreateForm
    template_name = 'comptabiliteDashboard/client/formulaire.html'

    def form_valid(self, form):
        client = form.save()
        messages.success(self.request, f"Le client {client} a été créé avec succès.")
        return redirect(reverse('comptabiliteDashboard:client-liste'))
