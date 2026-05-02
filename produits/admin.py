from django.contrib import admin
from .models import Produit

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ['nom', 'categorie', 'prix', 'stock_actuel', 'date_ajout']
    list_filter = ['categorie']
    search_fields = ['nom']
