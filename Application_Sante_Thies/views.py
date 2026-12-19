
from django.http import JsonResponse
from django.shortcuts import render, redirect
from Application_Sante_Thies.models import Etablissement, Commune
from .forms import EtablissementForm, EtablissementModelForm
import json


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



def geojson_data(request):
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }

# 1. Récupération des communes
    communes = Commune.objects.exclude(poly__isnull=True)

    for commune in communes:
        geojson['features'].append({
            "type": "Feature",
            "properties": {
                "nom": commune.nom,
                "type": "etablissement"
            },
            "geometry": json.loads(commune.poly.geojson)
        })

    # 2. Récupération des établissements
    etablissements = Etablissement.objects.select_related('categorie').all()

    for eta in etablissements:
        geojson['features'].append({
            "type": "Feature",
            "properties": {
                "nom": eta.nom,
                "categorie_nom": eta.categorie.nom,
                "type": "etablissement"
            },
            "geometry": {
                "type": "Point",
                "coordinates": [
                    eta.geom.x,
                    eta.geom.y
                ]
            }
        })

    return JsonResponse(
        geojson,
        json_dumps_params={
            "ensure_ascii": False
        }
    )
