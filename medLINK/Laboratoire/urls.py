from django.contrib import admin
from django.urls import path
from . import views
app_name = 'Laboratoire'
urlpatterns = [
    path('', admin.site.urls),
    # Autres URLs...
]