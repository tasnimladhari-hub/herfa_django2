from django.db import models

class Client(models.Model):
    nom = models.CharField(max_length=80, verbose_name="Nom")
    prenom = models.CharField(max_length=80, verbose_name="Prénom")
    telephone = models.CharField(max_length=20, verbose_name="Téléphone")
    email = models.EmailField(blank=True, verbose_name="Email")
    adresse = models.TextField(blank=True, verbose_name="Adresse")
    ville = models.CharField(max_length=60, blank=True, verbose_name="Ville")
    date_inscription = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Client"
        ordering = ['nom', 'prenom']

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    def total_achats(self):
        from ventes.models import Vente
        from django.db.models import Sum
        result = Vente.objects.filter(client=self).aggregate(total=Sum('total'))
        return result['total'] or 0
