# Autor: David Quesada
# VISTAS DE LA APP REPASO6

# render: junta una plantilla con los datos y devuelve la página
from django.shortcuts import render
# Modelo Libro de la app catalogo
from catalogo.models import Libro


def disponibles(request):
    # Solo los libros disponibles, ordenados por título
    libros = Libro.objects.filter(disponible=True).order_by('titulo')
    return render(request, 'repaso6/disponibles.html', {'libros': libros})
