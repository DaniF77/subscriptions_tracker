from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('home/', views.home, name='home'),
    path('analytics/', views.analytics, name='analytics'),
    path('settings/', views.settings, name='settings'),
    path('profile/', views.profile, name='profile'),
    path('add/', views.add_subscription, name='add_subscription'),
    path('subscriptions/', views.subscriptions, name='subscriptions')
]