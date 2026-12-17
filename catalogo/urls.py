# Autor: David Quesada
# RUTAS DE LA APP CATALOGO: relaciona cada dirección con su vista.

# path: función para definir una ruta
from django.urls import path
# Importa las vistas de esta misma app (catalogo/views.py)
from . import views

# Cada path lleva: dirección, vista que se ejecuta y nombre de la ruta
urlpatterns = [
    # / -> página de inicio
    path('', views.inicio, name='inicio'),
    # /libros/ -> lista de libros
    path('libros/', views.lista_libros, name='lista_libros'),
    path('sugerir/', views.sugerir, name='sugerir'),
    path('gracias/', views.gracias, name='gracias'),
    path('libros/<int:pk>/', views.detalle_libro, name='detalle_libro'),
    # /api/libros/?q=... -> devuelve en JSON los libros que coinciden con la búsqueda
    path('api/libros/', views.api_libros, name='api_libros'),
    # /autores/ -> lista de autores con sus libros
    path('autores/', views.lista_autores, name='lista_autores'),
    # /autores/2/ -> ficha de un autor
    path('autores/<int:pk>/', views.detalle_autor, name='detalle_autor'),
    path('generos/<int:pk>/', views.detalle_genero, name='detalle_genero'),
    path('sugerencias/', views.lista_sugerencias, name='lista_sugerencias'),
    path('vistos/borrar/', views.borrar_vistos, name='borrar_vistos'),
    path('tema/<str:tema>/', views.cambiar_tema, name='cambiar_tema'),
    path('cuenta/nueva/', views.crear_cuenta, name='crear_cuenta'),

]
