# Autor: David Quesada
# RUTAS DE LA APP REPASO11: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso11/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso11/views.py)
from . import views

urlpatterns = [
    # /repaso11/mi-zona/ -> página protegida con el número de sugerencias
    path('mi-zona/', views.mi_zona, name='mi_zona'),
]
