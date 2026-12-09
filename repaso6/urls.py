# Autor: David Quesada
# RUTAS DE LA APP REPASO6: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso6/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso6/views.py)
from . import views

urlpatterns = [
    # /repaso6/disponibles/ -> libros disponibles ordenados por título
    path('disponibles/', views.disponibles, name='disponibles'),
]
