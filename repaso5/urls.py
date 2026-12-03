# Autor: David Quesada
# RUTAS DE LA APP REPASO5: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso5/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso5/views.py)
from . import views

urlpatterns = [
    # /repaso5/calculadora/ -> calculadora de precio con IVA
    path('calculadora/', views.calculadora, name='calculadora'),
]
