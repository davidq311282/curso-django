# Autor: David Quesada
# RUTAS DE LA APP AVANZADO2.
# El prefijo 'avanzado2/' ya lo pone miproyecto/urls.py, aquí no se repite.
from django.urls import path
from . import views

urlpatterns = [
    # /avanzado2/acerca/
    path("acerca/", views.AcercaView.as_view(), name="avanzado2_acerca"),
    # /avanzado2/buscar/?q=don
    path("buscar/", views.buscar, name="avanzado2_buscar"),
    # /avanzado2/libro/1/
    path("libro/<int:id>/", views.detalle, name="avanzado2_libro"),
]
