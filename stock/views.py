from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import MouvementStock
from produits.models import Produit
from .forms import MouvementStockForm

@login_required
def liste_mouvements(request):
    q = request.GET.get('q', '')
    qs = MouvementStock.objects.select_related('produit').all()
    if q:
        qs = qs.filter(Q(produit__nom__icontains=q) | Q(note__icontains=q))
    paginator = Paginator(qs, 8)
    mouvements = paginator.get_page(request.GET.get('page'))
    return render(request, 'stock/liste.html', {'mouvements': mouvements, 'q': q})

@login_required
def ajouter_mouvement(request):
    form = MouvementStockForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Mouvement enregistré !")
        return redirect('liste_mouvements')
    return render(request, 'stock/form.html', {'form': form, 'titre': 'Nouveau mouvement de stock'})

@login_required
def modifier_mouvement(request, pk):
    mv = get_object_or_404(MouvementStock, pk=pk)
    form = MouvementStockForm(request.POST or None, instance=mv)
    if form.is_valid():
        form.save()
        messages.success(request, "Mouvement modifié.")
        return redirect('liste_mouvements')
    return render(request, 'stock/form.html', {'form': form, 'titre': 'Modifier mouvement', 'mv': mv})

@login_required
def supprimer_mouvement(request, pk):
    mv = get_object_or_404(MouvementStock, pk=pk)
    if request.method == 'POST':
        mv.delete()
        messages.success(request, "Mouvement supprimé.")
        return redirect('liste_mouvements')
    return render(request, 'produits/confirmer_suppression.html', {'objet': mv, 'type': 'mouvement'})
