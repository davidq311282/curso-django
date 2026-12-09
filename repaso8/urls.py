# Autor: David Quesada
# RUTAS DE LA APP REPASO8: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso8/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso8/views.py)
from . import views

urlpatterns = [
    # /repaso8/ -> formulario de reserva
    path('', views.reservar, name='reservar'),
    # /repaso8/confirmada/ -> confirmación tras guardar la reserva
    path('confirmada/', views.confirmada, name='reserva_confirmada'),
]
