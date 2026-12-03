# Autor: David Quesada
# VISTAS DE LA APP REPASO5: reciben una petición (request) y devuelven una respuesta.

# render: muestra una plantilla
from django.shortcuts import render


# Muestra la calculadora de precio con IVA.
# El cálculo lo hace JavaScript en el navegador (calculadora.js), no Django.
def calculadora(request):
    return render(request, 'repaso5/calculadora.html')
