# Autor: David Quesada
# VISTAS DE LA APP REPASO3: reciben una petición (request) y devuelven una respuesta.

# render: muestra una plantilla. redirect: envía al navegador a otra ruta
from django.shortcuts import redirect, render
# El repaso está definido en la app catalogo
from catalogo.forms import RepasoForm


# Muestra el formulario (GET) y procesa el envío (POST)
def repaso(request):
    if request.method == 'POST':
        # Envío: rellena el formulario con los datos recibidos
        form = RepasoForm(request.POST)
        if form.is_valid():# Si son los datos correctos
            return redirect('repaso3_gracias')
        # Datos incorrectos: se vuelve a mostrar el formulario con los errores
    else:
        # formulario vacío
        form = RepasoForm()

    return render(request, 'repaso3/formulario.html', {'form': form})


# Página de confirmación tras un envío correcto
def gracias_repaso(request):
    return render(request, 'repaso3/gracias.html')
