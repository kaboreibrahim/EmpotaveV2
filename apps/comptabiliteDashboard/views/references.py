from django import forms
from django.contrib import messages
from django.urls import reverse
from django.views.generic import CreateView, ListView

from apps.DashboardPersonnel.forms import BanqueForm
from apps.referentiels.models import Banque, Commodite, CompagnieMaritime, POD

from ..mixins import ComptableRequiredMixin


class DonneeReferenceFormMixin:
    field_css = (
        "w-full rounded-lg border border-outline-variant bg-surface-container-lowest "
        "px-3 py-2.5 text-body-md text-on-surface focus:border-primary "
        "focus:outline-none focus:ring-1 focus:ring-primary"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', self.field_css)


class PODForm(DonneeReferenceFormMixin, forms.ModelForm):
    class Meta:
        model = POD
        fields = ['nom', 'lieu', 'Id_Pays']
        labels = {'nom': 'Nom du POD', 'lieu': 'Lieu', 'Id_Pays': 'Pays'}


class CommoditeForm(DonneeReferenceFormMixin, forms.ModelForm):
    class Meta:
        model = Commodite
        fields = ['nom', 'sig', 'Id_Pays']
        labels = {'nom': 'Nom de la commodité', 'sig': 'Sigle', 'Id_Pays': 'Pays'}
        widgets = {'sig': forms.TextInput(attrs={'placeholder': 'Généré à partir du nom si laissé vide'})}

    def clean_sig(self):
        sig = self.cleaned_data.get('sig', '').strip()
        return sig or self.cleaned_data.get('nom', '').strip()[:2].upper()


class CompagnieMaritimeForm(DonneeReferenceFormMixin, forms.ModelForm):
    class Meta:
        model = CompagnieMaritime
        fields = ['nom', 'lieu', 'Id_Pays']
        labels = {'nom': 'Nom de la compagnie', 'lieu': 'Lieu', 'Id_Pays': 'Pays'}


class BanqueReferenceForm(DonneeReferenceFormMixin, BanqueForm):
    pass


class BaseReferenceListView(ComptableRequiredMixin, ListView):
    template_name = 'comptabiliteDashboard/references/liste.html'
    paginate_by = 25
    search_fields = ()

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q', '').strip()
        if query:
            from django.db.models import Q
            condition = Q()
            for field in self.search_fields:
                condition |= Q(**{f'{field}__icontains': query})
            queryset = queryset.filter(condition)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'reference_title': self.reference_title,
            'reference_description': self.reference_description,
            'create_url': reverse(self.create_url_name),
            'columns': self.columns,
            'rows': [self.row_values(item) for item in context['object_list']],
            'query': self.request.GET.get('q', ''),
        })
        return context

    def row_values(self, item):
        raise NotImplementedError


class PODListView(BaseReferenceListView):
    model = POD
    context_object_name = 'references'
    reference_title = 'Ports de déchargement (POD)'
    reference_description = 'Gérez les destinations disponibles dans les dossiers et les factures.'
    create_url_name = 'comptabiliteDashboard:pod-creer'
    columns = ['Nom', 'Lieu', 'Pays']
    search_fields = ('nom', 'lieu', 'Id_Pays__nom')

    def get_queryset(self):
        return super().get_queryset().select_related('Id_Pays').order_by('nom')

    def row_values(self, item):
        return [item.nom, item.lieu, item.Id_Pays.nom]


class CommoditeListView(BaseReferenceListView):
    model = Commodite
    context_object_name = 'references'
    reference_title = 'Commodités'
    reference_description = 'Gérez les produits sélectionnables lors de la facturation et de la création des dossiers.'
    create_url_name = 'comptabiliteDashboard:commodite-creer'
    columns = ['Nom', 'Sigle', 'Pays']
    search_fields = ('nom', 'sig', 'Id_Pays__nom')

    def get_queryset(self):
        return super().get_queryset().select_related('Id_Pays').order_by('nom')

    def row_values(self, item):
        return [item.nom, item.sig or '—', item.Id_Pays.nom]


class CompagnieMaritimeListView(BaseReferenceListView):
    model = CompagnieMaritime
    context_object_name = 'references'
    reference_title = 'Compagnies maritimes'
    reference_description = 'Gérez les compagnies proposées dans les formulaires de dossier.'
    create_url_name = 'comptabiliteDashboard:compagnie-creer'
    columns = ['Nom', 'Lieu', 'Pays']
    search_fields = ('nom', 'lieu', 'Id_Pays__nom')

    def get_queryset(self):
        return super().get_queryset().select_related('Id_Pays').order_by('nom')

    def row_values(self, item):
        return [item.nom, item.lieu, item.Id_Pays.nom]


class BanqueListView(BaseReferenceListView):
    model = Banque
    context_object_name = 'references'
    reference_title = 'Banques'
    reference_description = 'Gérez les comptes bancaires affichés dans les factures.'
    create_url_name = 'comptabiliteDashboard:banque-creer'
    columns = ['Banque', 'Titulaire', 'N° de compte', 'IBAN', 'BIC/SWIFT', 'Statut']
    search_fields = ('nom', 'titulaire', 'numero_compte', 'iban', 'bic_swift')

    def row_values(self, item):
        return [item.nom, item.titulaire, item.numero_compte, item.iban, item.bic_swift,
                'Active' if item.actif else 'Inactive']


class BaseReferenceCreateView(ComptableRequiredMixin, CreateView):
    template_name = 'comptabiliteDashboard/references/formulaire.html'
    list_url_name = None
    reference_title = None

    def get_success_url(self):
        return reverse(self.list_url_name)

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f'{self.reference_title} « {self.object} » a été ajouté avec succès.')
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reference_title'] = self.reference_title
        context['list_url'] = reverse(self.list_url_name)
        return context


class PODCreateView(BaseReferenceCreateView):
    model = POD
    form_class = PODForm
    list_url_name = 'comptabiliteDashboard:pod-liste'
    reference_title = 'POD'


class CommoditeCreateView(BaseReferenceCreateView):
    model = Commodite
    form_class = CommoditeForm
    list_url_name = 'comptabiliteDashboard:commodite-liste'
    reference_title = 'Commodité'


class CompagnieMaritimeCreateView(BaseReferenceCreateView):
    model = CompagnieMaritime
    form_class = CompagnieMaritimeForm
    list_url_name = 'comptabiliteDashboard:compagnie-liste'
    reference_title = 'Compagnie maritime'


class BanqueCreateView(BaseReferenceCreateView):
    model = Banque
    form_class = BanqueReferenceForm
    list_url_name = 'comptabiliteDashboard:banque-liste'
    reference_title = 'Banque'
