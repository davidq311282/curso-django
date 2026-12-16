# Autor: David Quesada
# VISTAS DE LA APP REPASO11: zona privada, solo para usuarios con sesión iniciada.

# login_required: si no hay sesión iniciada, redirige a la página de login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from catalogo.models import Sugerencia


@login_required
def mi_zona(request):
    # count() pide a la base de datos solo el número de sugerencias
    total = Sugerencia.objects.count()
    return render(request, 'repaso11/mi_zona.html', {'total': total})
