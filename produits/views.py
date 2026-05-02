from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Produit, CATEGORIES
from .forms import ProduitForm

@login_required
def dashboard(request):
    from ventes.models import Vente
    from django.db.models import Sum
    from django.utils import timezone
    today = timezone.now().date()
    produits_total = Produit.objects.count()
    stock_faible = Produit.objects.filter(stock_actuel__lte=5).count()
    from clients.models import Client
    clients_total = Client.objects.count()
    ventes_today = Vente.objects.filter(date_vente__date=today).aggregate(t=Sum('total'))['t'] or 0
    ventes_total = Vente.objects.aggregate(t=Sum('total'))['t'] or 0
    ventes_count = Vente.objects.count()
    alertes = Produit.objects.filter(stock_actuel__lte=5)
    recent_ventes = Vente.objects.all()[:5]
    return render(request, 'dashboard.html', {
        'produits_total': produits_total,
        'stock_faible': stock_faible,
        'clients_total': clients_total,
        'ventes_today': ventes_today,
        'ventes_total': ventes_total,
        'ventes_count': ventes_count,
        'alertes': alertes,
        'recent_ventes': recent_ventes,
    })

@login_required
def liste_produits(request):
    q = request.GET.get('q', '')
    cat = request.GET.get('cat', '')
    qs = Produit.objects.all()
    if q:
        qs = qs.filter(Q(nom__icontains=q) | Q(description__icontains=q))
    if cat:
        qs = qs.filter(categorie=cat)
    paginator = Paginator(qs, 6)
    page = request.GET.get('page')
    produits = paginator.get_page(page)
    return render(request, 'produits/liste.html', {
        'produits': produits, 'q': q, 'cat': cat, 'categories': CATEGORIES
    })

@login_required
def ajouter_produit(request):
    form = ProduitForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Produit ajouté avec succès !")
        return redirect('liste_produits')
    return render(request, 'produits/form.html', {'form': form, 'titre': 'Ajouter un produit'})

@login_required
def modifier_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    form = ProduitForm(request.POST or None, request.FILES or None, instance=produit)
    if form.is_valid():
        form.save()
        messages.success(request, "Produit modifié avec succès !")
        return redirect('liste_produits')
    return render(request, 'produits/form.html', {'form': form, 'titre': 'Modifier le produit', 'produit': produit})

@login_required
def supprimer_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        messages.success(request, "Produit supprimé.")
        return redirect('liste_produits')
    return render(request, 'produits/confirmer_suppression.html', {'objet': produit, 'type': 'produit'})

@login_required
def detail_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    return render(request, 'produits/detail.html', {'produit': produit})
