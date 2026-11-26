# VISTAS DE LA APP CATALOGO: reciben una petición (request) y devuelven una respuesta.

# render: sirve para mostrar plantillas HTML (todavía no se usa)
#from django.shortcuts import render
from django.shortcuts import redirect, render
# HttpResponse: respuesta que se envía al navegador
from django.http import HttpResponse
# Importa la lista de libros de datos.py
from .datos import LIBROS
from .forms import SugerenciaForm

# Página de inicio: muestra cuántos libros hay en el catálogo
def inicio(request):
    # len(LIBROS) cuenta los libros de la lista
    return HttpResponse(f"Biblioteca — {len(LIBROS)} libros en el catálogo")

# Página que muestra los títulos de todos los libros
def lista_libros(request):
    # Empieza el HTML: un título y la apertura de una lista
    texto = "<h1>Catálogo</h1><ul>"
    # Añade a la lista un elemento <li> por cada libro
    for libro in LIBROS:
        texto += f"<li>{libro['titulo']}</li>"
    # Cierra la lista HTML
    texto += "</ul>"
    # Envía el HTML completo al navegador
    return HttpResponse(texto)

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