# Autor: David Quesada
# VISTAS DE LA APP REPASO2: reciben una petición (request) y devuelven una respuesta.

# HttpResponse: respuesta que se envía al navegador
from django.http import HttpResponse

# Página 'Acerca de': devuelve un texto sencillo
def acerca(request):
    return HttpResponse("Acerca de la Biblioteca")

# Página con el horario de la biblioteca
def horario(request):
    return HttpResponse("Horario de la Biblioteca: Lunes a Viernes de 9:00 a 18:00")