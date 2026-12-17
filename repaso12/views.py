# Autor: David Quesada
# VISTAS DE LA APP REPASO12: libro favorito guardado en la sesión.

from django.shortcuts import get_object_or_404, redirect, render
# require_POST: rechaza con error 405 cualquier petición que no sea POST
from django.views.decorators.http import require_POST
from catalogo.models import Libro


def pagina(request):
    pk = request.session.get('favorito')
    # filter(...).first() devuelve None si no hay favorito o si el libro ya no existe
    favorito = Libro.objects.filter(pk=pk).first() if pk else None
    libros = Libro.objects.all()
    contexto = {'libros': libros, 'favorito': favorito}
    return render(request, 'repaso12/pagina.html', contexto)


@require_POST
def elegir(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    # Al asignar la clave, Django sabe que tiene que guardar la sesión
    request.session['favorito'] = libro.pk
    return redirect('repaso12')


@require_POST
def olvidar(request):
    # pop() borra solo esta clave; el resto de la sesión (login, fichas...) sigue igual
    request.session.pop('favorito', None)
    return redirect('repaso12')
