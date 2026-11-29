from django.urls import path

from . import views

urlpatterns = [
    path('entrar', views.acessar, name='login'),
    path('registrar', views.registrar, name='register'),
    path('sair', views.sair, name='logout'),
]
