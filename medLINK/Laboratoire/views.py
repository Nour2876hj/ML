from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from django.contrib import messages

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')  # Rediriger si déjà connecté
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None and user.role=='LAB':
                login(request, user)
                messages.success(request, f'Bienvenue {username}!')
                return redirect('dashboard')  # Page après connexion
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect')
    else:
        form = AuthenticationForm()
    
    return render(request, 'login.html', {'form': form})