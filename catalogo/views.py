# Autor: David Quesada
# VISTAS DE LA APP CATALOGO: reciben una petición (request) y devuelven una respuesta.
#import time
# render: sirve para mostrar plantillas HTML (todavía no se usa)
#from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect, render
#from django.http import HttpResponse
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
# Importa la lista de libros de datos.py
from .datos import LIBROS
from .forms import SugerenciaForm
from .models import Autor, Genero, Libro, Sugerencia
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

# Página de inicio: muestra cuántos libros hay en el catálogo
#def inicio(request):#
    # len(LIBROS) cuenta los libros de la lista
    #return HttpResponse(f"Biblioteca — {len(LIBROS)} libros en el catálogo")#
#def inicio(request):
 #   libros = Libro.objects.all()
  #  return render(request, 'catalogo/inicio.html', {'libros': libros})

def inicio(request):
    libros = Libro.objects.all()
    vistos = []
    for pk in reversed(request.session.get('vistos', [])):
        libro = Libro.objects.filter(pk=pk).first()
        if libro:
            vistos.append(libro)
    contexto = {'libros': libros, 'vistos': vistos}
    return render(request, 'catalogo/inicio.html', contexto)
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
    libros = Libro.objects.select_related('autor')
    libros = libros.prefetch_related('generos')
    genero = request.GET.get('genero')
    if genero and genero.isdigit():
        libros = libros.filter(generos__pk=genero)
    return render(request, 'catalogo/lista_libros.html', {'libros': libros})


def sugerir(request):
    if request.method == 'POST':
        form = SugerenciaForm(request.POST)
        if form.is_valid():
            form.save()  # Guarda la sugerencia en la base de datos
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
    fichas = request.session.get('fichas_vistas', 0)
    request.session['fichas_vistas'] = fichas + 1
    vistos = request.session.get('vistos', [])
    if libro.pk in vistos:
        vistos.remove(libro.pk)
    vistos.append(libro.pk)
    vistos = vistos[-5:]
    request.session['vistos'] = vistos
    return render(
        request,
        'catalogo/detalle_libro.html',
        {'libro': libro, 'fichas': fichas},
    )

def api_libros(request):
    # Espera 2 segundos en cada búsqueda para poder ver el mensaje "Buscando..."
    #time.sleep(2)
    q = request.GET.get('q', '')

    libros = Libro.objects.filter(titulo__icontains=q)
    datos = []
    for libro in libros:
        datos.append({
            'id': libro.id, 'titulo': libro.titulo, 'anio': libro.anio, 'precio': float(libro.precio),
            'disponible': libro.disponible,
        })
    return JsonResponse({'libros': datos})


# Página /autores/: todos los autores, cada uno con sus libros
def lista_autores(request):
    autores = Autor.objects.all()
    return render(
        request,
        'catalogo/autores.html',
        {'autores': autores},
    )


# Página /autores/<pk>/: la ficha de un autor (reto opcional)
def detalle_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    return render(
        request,
        'catalogo/detalle_autor.html',
        {'autor': autor},
    )
    
def detalle_genero(request, pk):
    genero = get_object_or_404(Genero, pk=pk)
    return render(
        request,
        'catalogo/detalle_genero.html',
        {'genero': genero},
    )

@login_required
def lista_sugerencias(request):
    sugerencias = Sugerencia.objects.order_by('-fecha')
    return render(
        request,
        'catalogo/sugerencias.html',
        {'sugerencias': sugerencias},
    )


# Página /cuenta/nueva/: formulario para crear un usuario nuevo
def crear_cuenta(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'catalogo/crear_cuenta.html', {'form': form})

@require_POST
def borrar_vistos(request):
    request.session.pop('vistos', None)
    return redirect('inicio')

def cambiar_tema(request, tema):
    if tema in ('claro', 'oscuro'):
        request.session['tema'] = tema
    return redirect('inicio')