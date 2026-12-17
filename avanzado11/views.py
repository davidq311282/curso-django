# Autor: David Quesada
# Vistas de 'avanzado11': un panel que solo ven quienes tienen ciertos permisos.

# permission_required: decorador que exige permisos concretos para entrar
from django.contrib.auth.decorators import permission_required
# render: junta una plantilla con datos y devuelve la página
from django.shortcuts import render

# Sugerencia: el modelo de 'catalogo' con las sugerencias recibidas
from catalogo.models import Sugerencia


# Con una lista se exigen TODOS los permisos (app.accion_modelo).
# raise_exception=True: si faltan, error 403 en vez de redirigir al login
@permission_required(
    ['catalogo.add_libro', 'catalogo.view_sugerencia'],
    raise_exception=True,
)
def panel(request):
    # Sugerencias de la más reciente a la más antigua
    sugerencias = Sugerencia.objects.order_by('-fecha')
    return render(
        request,
        'avanzado11/panel.html',
        {'sugerencias': sugerencias},
    )
