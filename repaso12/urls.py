# Autor: David Quesada
# RUTAS DE LA APP REPASO12: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso12/

from django.urls import path
from . import views

urlpatterns = [
    # /repaso12/favorito/ -> lista de libros y libro favorito
    path('favorito/', views.pagina, name='repaso12'),
    # /repaso12/favorito/elegir/3/ -> guarda el libro 3 como favorito (solo POST)
    path('favorito/elegir/<int:pk>/', views.elegir, name='repaso12_elegir'),
    # /repaso12/favorito/olvidar/ -> borra el favorito de la sesión (solo POST)
    path('favorito/olvidar/', views.olvidar, name='repaso12_olvidar'),
]
