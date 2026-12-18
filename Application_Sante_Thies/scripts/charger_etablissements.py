from Application_Sante_Thies.models import Etablissement, Categorie
from django.contrib.gis.utils import LayerMapping
from pathlib import Path


Layer_mapping = {
    "nom" : "DESIGNATIO",
    "categorie" : {"nom" : "DESCRIPTIF"},
    "geom" : "POINT",
    "commune" : {"nom" : "CCRCA"},
}

sante_shp = Path(__file__).parent / 'data' / 'Sante_thies' / 'sante_thies.shp'
def run():

    # Creer les categories d'etablissements si elles n'existent pas
    categories = ['Hôpital privé','Hôpital public','Centre de santé','Centre médico social','Poste de santé']
    for category in categories:
        Categorie.objects.get_or_create(nom=category)

    # Charger les données des etablissements avec leurs categories
    print('Chargement des etablissements de santé')
    LayerMapping(Etablissement, sante_shp, Layer_mapping, transform=True).save(strict=False)