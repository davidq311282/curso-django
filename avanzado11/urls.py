# Autor: David Quesada
# RUTAS DE LA APP AVANZADO11

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (avanzado11/views.py)
from . import views

urlpatterns = [
    # /avanzado11/panel/ -> panel solo para bibliotecarios
    path('avanzado11/panel/', views.panel, name='avanzado11_panel'),
]
