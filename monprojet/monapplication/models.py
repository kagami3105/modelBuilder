from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Produit(models.Model):
    # 1. CharField - Texte court
    nom = models.CharField(max_length=100, verbose_name="Nom du produit")
    
    # 2. TextField - Texte long
    description = models.TextField(verbose_name="Description détaillée")
    
    # 3. IntegerField - Entier
    quantite_stock = models.IntegerField(
        verbose_name="Quantité en stock",
        validators=[MinValueValidator(0)]
    )
    
    # 4. DecimalField - Nombre décimal
    prix = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Prix unitaire"
    )
    
    # 5. BooleanField - Booléen
    disponible = models.BooleanField(default=True, verbose_name="Disponible")
    
    # 6. DateField - Date
    date_creation = models.DateField(auto_now_add=True, verbose_name="Date de création")
    
    # 7. DateTimeField - Date et heure
    date_mise_a_jour = models.DateTimeField(auto_now=True, verbose_name="Dernière mise à jour")
    
    # 8. EmailField - Email avec validation
    email_contact = models.EmailField(verbose_name="Email de contact")
    
    # 9. URLField - URL avec validation
    site_web = models.URLField(blank=True, verbose_name="Site web")
    
    # 10. FloatField - Nombre flottant
    poids = models.FloatField(
        verbose_name="Poids (kg)",
        validators=[MinValueValidator(0.0)]
    )
    
    # Bonus: ChoiceField (via CharField avec choices)
    CATEGORIE_CHOICES = [
        ('ELEC', 'Électronique'),
        ('LIVR', 'Livres'),
        ('VET', 'Vêtements'),
        ('MAI', 'Maison'),
        ('SPT', 'Sport'),
    ]
    categorie = models.CharField(
        max_length=4,
        choices=CATEGORIE_CHOICES,
        default='ELEC',
        verbose_name="Catégorie"
    )
    
    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"{self.nom} - {self.get_categorie_display()}"