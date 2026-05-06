from unfold.admin import ModelAdmin
from unfold.sections import TableSection, TemplateSection
from .models import Medecin,User
from django.contrib import admin
from django.utils.html import format_html
@admin.register(Medecin)
class Medecin(ModelAdmin):
    fieldset=(
        
        (None,{"fields":("User","specialite","service","show_photo_preview")})
    )
    list_display=("show_photo_preview","user","user__first_name",'user__last_name','user__genre',"specialite")
    search_fields=("user","user__first_name",'user__last_name',"specialite")
    list_filter=('user__genre',"specialite",)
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

    