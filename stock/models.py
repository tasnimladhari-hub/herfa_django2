from django.db import models
from produits.models import Produit

TYPE_CHOICES = [
    ('entree', 'Entrée'),
    ('sortie', 'Sortie'),
    ('ajustement', 'Ajustement'),
]

class MouvementStock(models.Model):
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, related_name='mouvements')
    type_mouvement = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Type")
    quantite = models.IntegerField(verbose_name="Quantité")
    note = models.TextField(blank=True, verbose_name="Note / Raison")
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Mouvement de stock"
        ordering = ['-date']

    def __str__(self):
        return f"{self.get_type_mouvement_display()} — {self.produit.nom} ({self.quantite})"

    def save(self, *args, **kwargs):
        if self.pk is None:
            if self.type_mouvement == 'entree':
                self.produit.stock_actuel += self.quantite
            elif self.type_mouvement == 'sortie':
                self.produit.stock_actuel -= self.quantite
            elif self.type_mouvement == 'ajustement':
                self.produit.stock_actuel = self.quantite
            self.produit.save()
        super().save(*args, **kwargs)
