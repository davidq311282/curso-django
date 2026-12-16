# Autor: David Quesada
# RUTAS DE LA APP REPASO10: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso10/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso10/views.py)
from . import views

urlpatterns = [
    # /repaso10/generos/ -> índice de géneros con el número de libros de cada uno
    path('generos/', views.indice, name='indice_generos'),
]
