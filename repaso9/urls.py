# Autor: David Quesada
# RUTAS DE LA APP REPASO9: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso9/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso9/views.py)
from . import views

urlpatterns = [
    # /repaso9/espanoles/ -> autores españoles con sus libros
    path('espanoles/', views.espanoles, name='espanoles'),
]
