from django.shortcuts import render

from catalogo.datos import LIBROS
def precios(request):
    return render(request, "avanzado4/precios.html", {"libros": LIBROS}) # Create your views here.
