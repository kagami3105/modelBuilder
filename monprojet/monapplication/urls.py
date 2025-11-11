from django.urls import path
from . import views

app_name = 'monapplication'

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('produits/', views.ListeProduitsView.as_view(), name='liste_produits'),
    path('produit/<int:pk>/', views.DetailProduitView.as_view(), name='detail_produit'),
]