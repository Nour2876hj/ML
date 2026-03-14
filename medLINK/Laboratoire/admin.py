from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import ResultatAnalyse,DonneesAnalyse
@admin.register(ResultatAnalyse)
class ResultatAnalyse(ModelAdmin):
    t=4
@admin.register(DonneesAnalyse)
class DonneesAnalyse(ModelAdmin):
    t=3
# Register your models here.
