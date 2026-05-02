from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_ventes, name='liste_ventes'),
    path('ajouter/', views.ajouter_vente, name='ajouter_vente'),
    path('<int:pk>/modifier/', views.modifier_vente, name='modifier_vente'),
    path('<int:pk>/supprimer/', views.supprimer_vente, name='supprimer_vente'),
    path('<int:pk>/', views.detail_vente, name='detail_vente'),
]
