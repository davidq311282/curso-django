# Autor: David Quesada
# RUTAS DE LA APP REPASO7: relaciona cada dirección con su vista.
# En miproyecto/urls.py tienen delante el prefijo repaso7/

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (repaso7/views.py)
from . import views

urlpatterns = [
    # /repaso7/clasicos/ -> la página HTML con el botón «Cargar»
    # (se llama 'pagina_clasicos' porque repaso4 ya usa el nombre 'clasicos')
    path('clasicos/', views.pagina, name='pagina_clasicos'),
    # /repaso7/api/clasicos/ -> los datos en JSON (los pide jQuery)
    path('api/clasicos/', views.api_clasicos, name='api_clasicos'),
]
