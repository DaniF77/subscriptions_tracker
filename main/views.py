from django.shortcuts import render, redirect
from django.http import HttpResponse

def welcome(request):
    return render(request, 'main/welcome.html')

def login_view(request):
    return render(request, 'main/login.html')

def register(request):
    return render(request, 'main/register.html')

def home(request):
    return render(request, 'main/home.html')

def analytics(request):
    return render(request, 'main/analytics.html')

def settings(request):
    return render(request, 'main/settings.html')

def profile(request):
    return render(request, 'main/profile.html')

def add_subscription(request):
    return render(request, 'main/add_subscription.html')

def subscriptions(request):
    return render(request, 'main/subscriptions.html')