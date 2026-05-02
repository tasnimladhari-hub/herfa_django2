from django import forms
from django.forms import inlineformset_factory
from .models import Vente, LigneVente

class VenteForm(forms.ModelForm):
    class Meta:
        model = Vente
        fields = ['client', 'note']
        widgets = {
            'client': forms.Select(attrs={'class': 'form-select'}),
            'note': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

class LigneVenteForm(forms.ModelForm):
    class Meta:
        model = LigneVente
        fields = ['produit', 'quantite', 'prix_unitaire']
        widgets = {
            'produit': forms.Select(attrs={'class': 'form-select'}),
            'quantite': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'prix_unitaire': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }

LigneVenteFormSet = inlineformset_factory(Vente, LigneVente, form=LigneVenteForm, extra=1, can_delete=True)
