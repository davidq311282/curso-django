# Autor: David Quesada
# RUTAS DE LA APP REPASO2: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso2/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso2/views.py)
from . import views

# Cada path lleva: dirección, vista que se ejecuta y nombre de la ruta
urlpatterns = [
    # /repaso2/acerca/ -> información de la biblioteca
    path('acerca/', views.acerca, name='acerca'),
    # /repaso2/horario/ -> horario de la biblioteca
    path('horario/', views.horario, name='horario'),
]
