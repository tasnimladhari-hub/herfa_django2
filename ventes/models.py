from django.db import models
from clients.models import Client
from produits.models import Produit

class Vente(models.Model):
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Client")
    date_vente = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Total (TND)")
    note = models.TextField(blank=True, verbose_name="Note")

    class Meta:
        verbose_name = "Vente"
        ordering = ['-date_vente']

    def __str__(self):
        return f"Vente #{self.pk} — {self.date_vente.strftime('%d/%m/%Y')}"

    def calculer_total(self):
        total = sum(l.sous_total() for l in self.lignes.all())
        self.total = total
        self.save()
        return total

class LigneVente(models.Model):
    vente = models.ForeignKey(Vente, on_delete=models.CASCADE, related_name='lignes')
    produit = models.ForeignKey(Produit, on_delete=models.PROTECT, verbose_name="Produit")
    quantite = models.IntegerField(default=1, verbose_name="Quantité")
    prix_unitaire = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Prix unitaire")

    def __str__(self):
        return f"{self.produit.nom} x{self.quantite}"

    def sous_total(self):
        return self.quantite * self.prix_unitaire
