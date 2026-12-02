from django.urls import path

from .views.dashboard import DashboardComptableView
from .views.clients import ClientCreateView, ClientListView
from .views.references import (
    BanqueCreateView, BanqueListView, CommoditeCreateView, CommoditeListView,
    CompagnieMaritimeCreateView, CompagnieMaritimeListView, PODCreateView, PODListView,
)
from .views.dossier import (
    DossierDetailComptableView, DossierListeComptableView, modifier_paiement, valider_paiement,
)

app_name = 'comptabiliteDashboard'

urlpatterns = [
    path('accueil/', DashboardComptableView.as_view(), name='dashboard-comptabilite'),
    path('dossiers/', DossierListeComptableView.as_view(), name='dossier-liste'),
    path('dossiers/<uuid:pk>/', DossierDetailComptableView.as_view(), name='dossier-detail'),
    path('dossiers/<uuid:dossier_id>/valider-paiement/', valider_paiement, name='dossier-valider-paiement'),
    path('dossiers/<uuid:dossier_id>/modifier-paiement/', modifier_paiement, name='dossier-modifier-paiement'),
    path('clients/', ClientListView.as_view(), name='client-liste'),
    path('clients/nouveau/', ClientCreateView.as_view(), name='client-creer'),
    path('references/pod/', PODListView.as_view(), name='pod-liste'),
    path('references/pod/nouveau/', PODCreateView.as_view(), name='pod-creer'),
    path('references/commodites/', CommoditeListView.as_view(), name='commodite-liste'),
    path('references/commodites/nouvelle/', CommoditeCreateView.as_view(), name='commodite-creer'),
    path('references/compagnies-maritimes/', CompagnieMaritimeListView.as_view(), name='compagnie-liste'),
    path('references/compagnies-maritimes/nouvelle/', CompagnieMaritimeCreateView.as_view(), name='compagnie-creer'),
    path('references/banques/', BanqueListView.as_view(), name='banque-liste'),
    path('references/banques/nouvelle/', BanqueCreateView.as_view(), name='banque-creer'),
]
