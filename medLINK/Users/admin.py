from django.contrib import admin
from unfold.admin import ModelAdmin
from django.contrib.auth.models import Group
from .models import Patient,Medecin,Administrateur,User,Receptionniste,Infirmiere,Laborantin,Service
admin.site.unregister(Group)
@admin.register(Patient)
class Patient(ModelAdmin):
    t=4
@admin.register(Medecin)
class Medecin(ModelAdmin):
    t=4
    list_display=("user","user__first_name",'user__last_name','user__genre',"profile_picture")
@admin.register(Administrateur)
class Administrateur(ModelAdmin):
    t=4
@admin.register(User)
class User(ModelAdmin):
    list_display=("username",'first_name','last_name','genre')
    search_fields=('first_name','last_name',"username")
@admin.register(Receptionniste)
class Receptionniste(ModelAdmin):
    t=4
@admin.register(Infirmiere)
class Infirmiere(ModelAdmin):
    t=4
@admin.register(Laborantin)
class Laborantin(ModelAdmin):
    t=4
@admin.register(Service)
class Service(ModelAdmin):
    t=4