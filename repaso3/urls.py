# Autor: David Quesada
# RUTAS DE LA APP REPASO3: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso3/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso3/views.py)
from . import views

urlpatterns = [
    # /repaso3/ -> formulario de valoración
    path('', views.repaso, name='repaso3'),
    # /repaso3/gracias/ -> confirmación tras enviar
    path('gracias/', views.gracias_repaso, name='repaso3_gracias'),
]
