# Autor: David Quesada
# RUTAS DE LA APP REPASO4: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso4/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso4/views.py)
from . import views

urlpatterns = [
    # /repaso4/clasicos/ -> libros anteriores a 1900
    path('clasicos/', views.clasicos, name='clasicos'),
]
