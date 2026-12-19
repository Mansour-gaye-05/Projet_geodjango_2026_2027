
from django.shortcuts import render, redirect
from Application_Sante_Thies.models import Etablissement
from .forms import EtablissementForm, EtablissementModelForm


# Create your views here.
def etablissement_list(request):
    etablissement = Etablissement.objects.all()
    return render(request, 'etablissement_list.html', {'etablissement': etablissement})

def detail_etablissement(request, id):
    etablissements = Etablissement.objects.get(id=id)
    context = {'etablissement': etablissements}
    return render(request, 'detail_etablissement.html', context)

def home(request):
    return render(request, 'home.html')

#def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementForm(request.POST)
        if form.is_valid():
            nom = form.cleaned_data['nom']
            categorie = form.cleaned_data['categorie']
            etablissement = Etablissement(nom=nom, categorie=categorie)
            etablissement.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementForm()
    return render(request, 'creer_etablissement.html', {'form': form})

def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)
        if form.is_valid():
            etablissement = form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()
    return render(request, 'creer_etablissement.html', {'form': form})

def carte(request):
    return render(request, 'carte.html')
