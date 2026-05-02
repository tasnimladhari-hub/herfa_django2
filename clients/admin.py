from django.contrib import admin
from .models import Client

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prenom', 'telephone', 'ville', 'date_inscription']
    search_fields = ['nom', 'prenom', 'telephone']
