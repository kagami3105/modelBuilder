from django.contrib import admin
from .models import Produit

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'categorie', 'prix', 'quantite_stock', 'disponible', 'date_creation')
    list_filter = ('categorie', 'disponible', 'date_creation')
    search_fields = ('nom', 'description')
    list_editable = ('prix', 'quantite_stock', 'disponible')
    date_hierarchy = 'date_creation'
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('nom', 'description', 'categorie')
        }),
        ('Stock et prix', {
            'fields': ('prix', 'quantite_stock', 'poids', 'disponible')
        }),
        ('Informations de contact', {
            'fields': ('email_contact', 'site_web')
        }),
        ('Dates', {
            'fields': ('date_creation', 'date_mise_a_jour'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('date_creation', 'date_mise_a_jour')