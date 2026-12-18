from Application_Sante_Thies.models import Commune, Etablissement
from django.contrib.gis.utils import LayerMapping
from pathlib import Path

Layer_mapping = {
    "nom" : "NOM_COMM",
    "poly" : "POLYGON"
}

commune_shp = Path(__file__).parent / 'data' /'Com_dept_Thies' / 'Limites_communes_thies.shp'
def run():
        
    # Charger les données des communes
    print('Chargement des communes')
    LayerMapping(Commune, commune_shp, Layer_mapping, transform=True).save(strict=False)
