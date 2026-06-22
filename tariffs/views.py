from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Tariff
from .forms import RegisterForm, LoginForm


def home(request):
    tariffs = Tariff.objects.all()
    return render(request, 'tariffs/home.html', {'tariffs': tariffs})


def services(request):
    return render(request, 'tariffs/services.html')


def support(request):
    return render(request, 'tariffs/support.html')


def about(request):
    return render(request, 'tariffs/about.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('cabinet')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('cabinet')
    else:
        form = LoginForm()
    return render(request, 'tariffs/login.html', {'form': form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('cabinet')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('cabinet')
    else:
        form = RegisterForm()
    return render(request, 'tariffs/register.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def cabinet_view(request):
    return render(request, 'tariffs/cabinet.html')