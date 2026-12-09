# Autor: David Quesada
# VISTAS DE LA APP REPASO7: una devuelve datos en JSON y otra la página que los pide.

# JsonResponse: convierte un diccionario de Python en una respuesta JSON
from django.http import JsonResponse
# render: junta una plantilla con datos y devuelve la página HTML
from django.shortcuts import render
# Libro: el modelo de la app catalogo (reutilizamos su tabla de libros)
from catalogo.models import Libro


# /repaso7/api/clasicos/ -> devuelve en JSON los libros anteriores a 1900
def api_clasicos(request):
    # anio__lt=1900: "lt" significa "less than" (menor que), así que
    # se quedan solo los libros cuyo año es menor que 1900
    libros = Libro.objects.filter(anio__lt=1900)
    # Lista vacía donde iremos guardando cada libro como diccionario
    datos = []
    # Recorremos los libros encontrados uno a uno
    for libro in libros:
        # Por cada libro añadimos un diccionario con su id y su título
        datos.append({
            'id': libro.id,
            'titulo': libro.titulo,
        })
    # Envolvemos la lista en un diccionario y la devolvemos como JSON
    return JsonResponse({'libros': datos})


# /repaso7/clasicos/ -> muestra la página con el botón que pide los datos
def pagina(request):
    # No necesita datos: el navegador los pedirá después con jQuery (AJAX)
    return render(request, 'repaso7/clasicos.html')
