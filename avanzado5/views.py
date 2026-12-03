from django.shortcuts import render

from catalogo.datos import LIBROS

def lista(request):
    return render(request, "avanzado5/lista.html", {"libros": LIBROS})