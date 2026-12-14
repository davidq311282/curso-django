# Autor: David Quesada
# VISTAS DE LA APP REPASO9: autores españoles con sus libros.
from django.shortcuts import render
from catalogo.models import Autor


def espanoles(request):
    # Solo los autores cuya nacionalidad es 'española'
    autores = Autor.objects.filter(nacionalidad='española')
    return render(request, 'repaso9/espanoles.html', {'autores': autores})
