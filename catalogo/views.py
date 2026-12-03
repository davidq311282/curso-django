# Autor: David Quesada
# VISTAS DE LA APP CATALOGO: reciben una petición (request) y devuelven una respuesta.

# render: sirve para mostrar plantillas HTML (todavía no se usa)
#from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
# Importa la lista de libros de datos.py
from .datos import LIBROS
from .forms import SugerenciaForm
from .models import Libro

# Página de inicio: muestra cuántos libros hay en el catálogo
#def inicio(request):#
    # len(LIBROS) cuenta los libros de la lista
    #return HttpResponse(f"Biblioteca — {len(LIBROS)} libros en el catálogo")#
def inicio(request):
    libros = Libro.objects.all()
    return render(request, 'catalogo/inicio.html', {'libros': libros})

# Página que muestra los títulos de todos los libros
#def lista_libros(request):
    # Empieza el HTML: un título y la apertura de una lista
 #   texto = "<h1>Catálogo</h1><ul>"
    # Añade a la lista un elemento <li> por cada libro
  #  for libro in LIBROS:
  #      texto += f"<li>{libro['titulo']}</li>"
    # Cierra la lista HTML
   # texto += "</ul>"
    # Envía el HTML completo al navegador
    #return HttpResponse(texto)

def lista_libros(request):
    libros = Libro.objects.all()
    return render(request, 'catalogo/lista_libros.html', {'libros': libros})


def sugerir(request):
    if request.method == 'POST':
        form = SugerenciaForm(request.POST)
        if form.is_valid():
            # Aquí podrías guardar la sugerencia en la base de datos o enviarla por correo
            return redirect('gracias')
    else:
        form = SugerenciaForm()
    
    return render(request, 'catalogo/sugerir.html', {'form': form})

def gracias(request):
    return render(request, 'catalogo/gracias.html')

# Página de detalle de un libro: busca el libro por su id (pk)
def detalle_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    return render(
        request,
        'catalogo/detalle_libro.html',
        {'libro': libro},
    )
