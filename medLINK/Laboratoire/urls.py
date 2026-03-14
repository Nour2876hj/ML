
from django.urls import path
from . import views
app_name = 'Laboratoire'
urlpatterns = [
    path('login/', views.login_view, name='login'),
    # Autres URLs...
]