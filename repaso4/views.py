# Autor: David Quesada
# VISTAS DE LA APP REPASO4: reciben una petición (request) y devuelven una respuesta.

# render: muestra una plantilla
from django.shortcuts import render
# Lista de libros (de momento sustituye a la base de datos)
from catalogo.datos import LIBROS


# Muestra solo los libros publicados antes de 1900
def clasicos(request):
    clasicos = []
    for libro in LIBROS:
        # Si el año de publicación es anterior a 1900, se añade a la lista
        if libro['anio'] < 1900:
            clasicos.append(libro)
    return render(request, 'repaso4/clasicos.html', {'libros': clasicos})
