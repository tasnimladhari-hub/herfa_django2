from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from .models import Vente, LigneVente
from clients.models import Client
from produits.models import Produit
from .forms import VenteForm, LigneVenteForm, LigneVenteFormSet

@login_required
def liste_ventes(request):
    q = request.GET.get('q', '')
    qs = Vente.objects.select_related('client').all()
    if q:
        qs = qs.filter(Q(client__nom__icontains=q) | Q(client__prenom__icontains=q) | Q(note__icontains=q))
    paginator = Paginator(qs, 8)
    ventes = paginator.get_page(request.GET.get('page'))
    total_global = Vente.objects.aggregate(t=Sum('total'))['t'] or 0
    return render(request, 'ventes/liste.html', {'ventes': ventes, 'q': q, 'total_global': total_global})

@login_required
def ajouter_vente(request):
    if request.method == 'POST':
        form = VenteForm(request.POST)
        if form.is_valid():
            vente = form.save(commit=False)
            vente.save()
            total = 0
            produits_ids = request.POST.getlist('produit')
            quantites = request.POST.getlist('quantite')
            for pid, qte in zip(produits_ids, quantites):
                if pid and qte:
                    prod = Produit.objects.get(pk=pid)
                    q = int(qte)
                    LigneVente.objects.create(
                        vente=vente, produit=prod,
                        quantite=q, prix_unitaire=prod.prix
                    )
                    prod.stock_actuel -= q
                    prod.save()
                    total += prod.prix * q
            vente.total = total
            vente.save()
            messages.success(request, f"Vente #{vente.pk} créée ! Total: {total} TND")
            return redirect('liste_ventes')
    else:
        form = VenteForm()
    produits = Produit.objects.filter(stock_actuel__gt=0)
    clients = Client.objects.all()
    return render(request, 'ventes/form.html', {
        'form': form, 'produits': produits, 'clients': clients, 'titre': 'Nouvelle vente'
    })

@login_required
def modifier_vente(request, pk):
    vente = get_object_or_404(Vente, pk=pk)
    if request.method == 'POST':
        form = VenteForm(request.POST, instance=vente)
        if form.is_valid():
            form.save()
            messages.success(request, "Vente modifiée.")
            return redirect('liste_ventes')
    else:
        form = VenteForm(instance=vente)
    return render(request, 'ventes/modifier.html', {'form': form, 'vente': vente})

@login_required
def supprimer_vente(request, pk):
    vente = get_object_or_404(Vente, pk=pk)
    if request.method == 'POST':
        vente.delete()
        messages.success(request, "Vente supprimée.")
        return redirect('liste_ventes')
    return render(request, 'produits/confirmer_suppression.html', {'objet': vente, 'type': 'vente'})

@login_required
def detail_vente(request, pk):
    vente = get_object_or_404(Vente, pk=pk)
    return render(request, 'ventes/detail.html', {'vente': vente})
