from django.contrib import admin
from .adminmed import *
from unfold.admin import ModelAdmin
from django.utils.html import format_html
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin


from .models import Specialite,Patient,Medecin,Administrateur,User,Receptionniste,Infirmiere,Laborantin,Service,Pharmacie,ChefServise
admin.site.unregister(Group)
@admin.register(Specialite)
class Specialite(ModelAdmin):
    list_display=("nom",)
    search_fields=("nom","description")
@admin.register(Patient)
class Patient(ModelAdmin):
    fieldset=(
        
        (None,{"fields":("User","address","show_photo_preview")})
    )
    list_display=("show_photo_preview","user","user__first_name","user__last_name","user__genre","user__date_naissance")
    search_fields=("user","user__first_name","user__last_name")
    readonly_fields = ["show_photo_preview"]
    def show_photo_thumbnail(self, obj):
        
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 40px; border-radius: 4px;" />',
                obj.user.profile_picture.url  # URL de la photo
            )
        return "Aucune photo"
    show_photo_thumbnail.short_description = "Photo"  # Titre de la colonne
    
    # Fonction pour afficher un aperçu plus grand dans le formulaire d'édition
    def show_photo_preview(self, obj):
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-height: 50px; max-width: 100%; border: 1px solid #ddd; border-radius: 50%; padding: 5px;" />'
                
                '</div>',
                obj.user.profile_picture.url,  # URL de la photo
                
                
            )
        return "Aucune photo n'a été téléchargée pour le moment."
    show_photo_preview.short_description = "Aperçu de la photo"
    
@admin.register(Administrateur)
class Administrateur(ModelAdmin):
    fieldset=(
    (None,{"fields":("user","show_photo_preview")}),
    
    )
    list_display=("show_photo_preview","user","user__first_name",'user__last_name','user__genre')
    search_fields=("user","user__first_name",'user__last_name')
    readonly_fields = ["show_photo_preview"]
    def show_photo_thumbnail(self, obj):
        
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 40px; border-radius: 4px;" />',
                obj.user.profile_picture.url  # URL de la photo
            )
        return "Aucune photo"
    show_photo_thumbnail.short_description = "Photo"  # Titre de la colonne
    
    # Fonction pour afficher un aperçu plus grand dans le formulaire d'édition
    def show_photo_preview(self, obj):
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-height: 50px; max-width: 100%; border: 1px solid #ddd; border-radius: 50%; padding: 5px;" />'
                
                '</div>',
                obj.user.profile_picture.url,  # URL de la photo
                
                
            )
        return "Aucune photo n'a été téléchargée pour le moment."
    show_photo_preview.short_description = "Aperçu de la photo"
@admin.register(User)
class User(ModelAdmin):
    fieldsets=(
        ("Informations cles",{"fields":("username","password")}),
        ('Informations personnelles',{"fields":('first_name','last_name',"date_naissance","telephone","genre","profile_picture")})
    )
    list_display=("show_photo_preview","username","role",'first_name','last_name','genre')
    search_fields=('first_name','last_name',"username")
    def show_photo_thumbnail(self, obj):
        
        
        if obj.profile_picture:  # Si une photo existe
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 40px; border-radius: 4px;" />',
                obj.profile_picture.url  # URL de la photo
            )
        return "Aucune photo"
    show_photo_thumbnail.short_description = "Photo"  # Titre de la colonne
    
    # Fonction pour afficher un aperçu plus grand dans le formulaire d'édition
    def show_photo_preview(self, obj):
        
        if obj.profile_picture:  # Si une photo existe
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-height: 50px; max-width: 100%; border: 1px solid #ddd; border-radius: 50%; padding: 5px;" />'
                
                '</div>',
                obj.profile_picture.url,  # URL de la photo
                
                
            )
        return "Aucune photo n'a été téléchargée pour le moment."
    show_photo_preview.short_description = "Aperçu de la photo"

@admin.register(Receptionniste)
class Receptionniste(ModelAdmin):
    fieldset=(
    (None,{"field":("user","show_photo_preview")}),
    
    )


    list_display=("show_photo_preview","user","user__first_name",'user__last_name','user__genre')
    search_fields=("user","user__first_name",'user__last_name')
    readonly_fields = ["show_photo_preview"]
    def show_photo_thumbnail(self, obj):
        
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 40px; border-radius: 4px;" />',
                obj.user.profile_picture.url  # URL de la photo
            )
        return "Aucune photo"
    show_photo_thumbnail.short_description = "Photo"  # Titre de la colonne
    
    # Fonction pour afficher un aperçu plus grand dans le formulaire d'édition
    def show_photo_preview(self, obj):
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-height: 50px; max-width: 100%; border: 1px solid #ddd; border-radius: 50%; padding: 5px;" />'
                
                '</div>',
                obj.user.profile_picture.url,  # URL de la photo
                
                
            )
        return "Aucune photo n'a été téléchargée pour le moment."
    show_photo_preview.short_description = "Aperçu de la photo"
@admin.register(Infirmiere)
class Infirmiere(ModelAdmin):
    fieldset=(
    (None,{"field":("user","show_photo_preview")}),
    
    )


    list_display=("show_photo_preview","user","user__first_name",'user__last_name','user__genre')
    search_fields=("user","user__first_name",'user__last_name')
    readonly_fields = ["show_photo_preview"]
    def show_photo_thumbnail(self, obj):
        
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 40px; border-radius: 4px;" />',
                obj.user.profile_picture.url  # URL de la photo
            )
        return "Aucune photo"
    show_photo_thumbnail.short_description = "Photo"  # Titre de la colonne
    
    # Fonction pour afficher un aperçu plus grand dans le formulaire d'édition
    def show_photo_preview(self, obj):
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-height: 50px; max-width: 100%; border: 1px solid #ddd; border-radius: 50%; padding: 5px;" />'
                
                '</div>',
                obj.user.profile_picture,
                  # URL de la photo
                
                
            )
        return "Aucune photo n'a été téléchargée pour le moment."
    show_photo_preview.short_description = "Aperçu de la photo"
@admin.register(Laborantin)
class Laborantin(ModelAdmin):
    fieldset=(
    (None,{"field":("user","show_photo_preview")}),
    
    )
    list_display=( "show_photo_preview","user","user__first_name",'user__last_name','user__genre')
    search_fields=("user","user__first_name",'user__last_name')
    readonly_fields = ["show_photo_preview"]
    def show_photo_thumbnail(self, obj):
        
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 40px; border-radius: 4px;" />',
                obj.user.profile_picture.url  # URL de la photo
            )
        return "Aucune photo"
    show_photo_thumbnail.short_description = "Photo"  # Titre de la colonne
    
    # Fonction pour afficher un aperçu plus grand dans le formulaire d'édition
    def show_photo_preview(self, obj):
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-height: 50px; max-width: 100%; border: 1px solid #ddd; border-radius: 50%; padding: 5px;" />'
                
                '</div>',
                obj.user.profile_picture.url,  # URL de la photo
                
                
            )
        return "Aucune photo n'a été téléchargée pour le moment."
    show_photo_preview.short_description = "Aperçu de la photo"
@admin.register(Service)
class Service(ModelAdmin):
    2

@admin.register(Pharmacie)
class Pharmacie(ModelAdmin):
    fieldset=(
    (None,{"field":("user","show_photo_preview")}),
    
    )




    list_display=("show_photo_preview","user","user__first_name",'user__last_name','user__genre')
    search_fields=("user","user__first_name",'user__last_name')
    readonly_fields = ["show_photo_preview"]
    def show_photo_thumbnail(self, obj):
        
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 40px; border-radius: 4px;" />',
                obj.user.profile_picture.url  # URL de la photo
            )
        return "Aucune photo"
    show_photo_thumbnail.short_description = "Photo"  # Titre de la colonne
    
    # Fonction pour afficher un aperçu plus grand dans le formulaire d'édition
    def show_photo_preview(self, obj):
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-height: 50px; max-width: 100%; border: 1px solid #ddd; border-radius: 50%; padding: 5px;" />'
                
                '</div>',
                obj.user.profile_picture.url,  # URL de la photo
                
                
            )
        return "Aucune photo n'a été téléchargée pour le moment."
    show_photo_preview.short_description = "Aperçu de la photo"


@admin.register(ChefServise)
class ChefServise(ModelAdmin):
    fieldset=(
    (None,{"field":("user","show_photo_preview")}),
    
    )
    list_display=("show_photo_preview","user","user__first_name",'user__last_name','user__genre')
    search_fields=("user","user__first_name",'user__last_name')
    readonly_fields = ["show_photo_preview"]
    def show_photo_thumbnail(self, obj):
        
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<img src="{}" style="max-height: 40px; max-width: 40px; border-radius: 4px;" />',
                obj.user.profile_picture.url  # URL de la photo
            )
        return "Aucune photo"
    show_photo_thumbnail.short_description = "Photo"  # Titre de la colonne
    
    # Fonction pour afficher un aperçu plus grand dans le formulaire d'édition
    def show_photo_preview(self, obj):
        
        if obj.user.profile_picture:  # Si une photo existe
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-height: 50px; max-width: 100%; border: 1px solid #ddd; border-radius: 50%; padding: 5px;" />'
                
                '</div>',
                obj.user.profile_picture.url,  # URL de la photo
                
                
            )
        return "Aucune photo n'a été téléchargée pour le moment."
    show_photo_preview.short_description = "Aperçu de la photo"