from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from .forms import LoginForm, UsuarioForm
# Create your views here.
def login_view(request):
    if request.method == 'POST':
        form= LoginForm(request, data=request.POST)
        if form.is_valid():
            usuario= form.get_user()
            login(request, usuario)
            return redirect('inicio')
    else:
        form= LoginForm()
    context= {
        'form': form
    }            
    return render(request, 'login.html', context)

def logout_view(request):
    logout(request)
    return redirect('inicio')

def registrar_usuario(request):
    if request.method == 'POST':
        form= UsuarioForm(request.POST)
        if form.is_valid():
            usuario= form.save()
            login(request, usuario)
            return redirect('inicio')
    else:
        form= UsuarioForm()

    context= {
        'form' : form
    }

    return render(request, 'registro.html', context)