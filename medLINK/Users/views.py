from django.shortcuts import render,redirect
from .models import User,Administrateur,Medecin,Receptionniste,Infirmiere,Laborantin,Patient,Service,Specialite,ChefServise,Pharmacie
# Create your views here.
def dashboard_callback(request, context):
    context.update({
        "adm": Administrateur.objects.count(),
        "med":Medecin.objects.count(),
        "rec":Receptionniste.objects.count(),
        "inf":Infirmiere.objects.count(),
        "lab":Laborantin.objects.count(),
        "pat":Patient.objects.count(),
        "serv":Service.objects.count(),
        "spec":Specialite.objects.count(),
        "users":User.objects.all(),
        "pharmacie":Pharmacie.objects.count(),
        "chafS":ChefServise.objects.count(),
        "limit":range(10),
    
    });
    

    return context
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm

from django.contrib import messages

def login_view(request):
    
    
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            
            
            
            
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect')
    else:
        form = AuthenticationForm()
    
    return render(request, 'login.html', {'form': form})


