from django.shortcuts import render
from django.http import HttpResponse
from .datos import LIBROS

def inicio(request):
    return HttpResponse(f"Biblioteca — {len(LIBROS)} libros en el catálogo")

def lista_libros(request):
    texto = "<h1>Catálogo</h1><ul>"
    for libro in LIBROS:
        texto += f"<li>{libro['titulo']}</li>"
    texto += "</ul>"
    return HttpResponse(texto)

