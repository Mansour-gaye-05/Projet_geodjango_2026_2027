from django.contrib import admin
from Application_Sante_Thies.models import Commune, Etablissement, Categorie
# Register your models here.
admin.site.register(Etablissement)
admin.site.register(Categorie)
admin.site.register(Commune)
