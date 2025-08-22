from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('registro/', views.registro, name='registro'),
    path('lista/', views.lista, name='lista'),
    path('estadisticas/', views.estadisticas, name='estadisticas'),
]