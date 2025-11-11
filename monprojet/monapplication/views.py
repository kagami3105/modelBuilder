from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Produit

class ListeProduitsView(ListView):
    model = Produit
    template_name = 'monapplication/liste_produits.html'
    context_object_name = 'produits'
    paginate_by = 10

class DetailProduitView(DetailView):
    model = Produit
    template_name = 'monapplication/detail_produit.html'
    context_object_name = 'produit'

def accueil(request):
    produits_recents = Produit.objects.all()[:5]
    return render(request, 'monapplication/accueil.html', {
        'produits_recents': produits_recents
    })