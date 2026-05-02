from django.db import models

CATEGORIES = [
    ('poterie', 'Poterie'),
    ('bijoux', 'Bijoux'),
    ('textile', 'Textile'),
    ('cuir', 'Cuir'),
    ('bois', 'Bois'),
    ('verre', 'Verre'),
    ('autre', 'Autre'),
]

class Produit(models.Model):
    nom = models.CharField(max_length=120, verbose_name="Nom du produit")
    categorie = models.CharField(max_length=50, choices=CATEGORIES, default='autre', verbose_name="Catégorie")
    prix = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Prix (TND)")
    description = models.TextField(blank=True, verbose_name="Description")
    image = models.ImageField(upload_to='produits/', blank=True, null=True, verbose_name="Image")
    stock_actuel = models.IntegerField(default=0, verbose_name="Stock actuel")
    stock_minimum = models.IntegerField(default=5, verbose_name="Stock minimum")
    date_ajout = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Produit"
        ordering = ['-date_ajout']

    def __str__(self):
        return self.nom

    def is_stock_low(self):
        return self.stock_actuel <= self.stock_minimum
