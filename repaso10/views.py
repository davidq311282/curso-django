# Autor: David Quesada
# VISTAS DE LA APP REPASO10: índice de géneros con el número de libros de cada uno.
from django.shortcuts import render
from catalogo.models import Genero


def indice(request):
    # prefetch_related trae los libros de todos los géneros en una sola consulta más
    generos = Genero.objects.prefetch_related('libros')
    return render(request, 'repaso10/indice.html', {'generos': generos})
