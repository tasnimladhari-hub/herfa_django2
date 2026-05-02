from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Client
from .forms import ClientForm

@login_required
def liste_clients(request):
    q = request.GET.get('q', '')
    qs = Client.objects.all()
    if q:
        qs = qs.filter(Q(nom__icontains=q) | Q(prenom__icontains=q) | Q(telephone__icontains=q) | Q(ville__icontains=q))
    paginator = Paginator(qs, 8)
    clients = paginator.get_page(request.GET.get('page'))
    return render(request, 'clients/liste.html', {'clients': clients, 'q': q})

@login_required
def ajouter_client(request):
    form = ClientForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Client ajouté avec succès !")
        return redirect('liste_clients')
    return render(request, 'clients/form.html', {'form': form, 'titre': 'Ajouter un client'})

@login_required
def modifier_client(request, pk):
    client = get_object_or_404(Client, pk=pk)
    form = ClientForm(request.POST or None, instance=client)
    if form.is_valid():
        form.save()
        messages.success(request, "Client modifié !")
        return redirect('liste_clients')
    return render(request, 'clients/form.html', {'form': form, 'titre': 'Modifier client', 'client': client})

@login_required
def supprimer_client(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        client.delete()
        messages.success(request, "Client supprimé.")
        return redirect('liste_clients')
    return render(request, 'produits/confirmer_suppression.html', {'objet': client, 'type': 'client'})

@login_required
def detail_client(request, pk):
    client = get_object_or_404(Client, pk=pk)
    ventes = client.vente_set.all()
    return render(request, 'clients/detail.html', {'client': client, 'ventes': ventes})
