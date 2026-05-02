from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_mouvements, name='liste_mouvements'),
    path('ajouter/', views.ajouter_mouvement, name='ajouter_mouvement'),
    path('<int:pk>/modifier/', views.modifier_mouvement, name='modifier_mouvement'),
    path('<int:pk>/supprimer/', views.supprimer_mouvement, name='supprimer_mouvement'),
]
