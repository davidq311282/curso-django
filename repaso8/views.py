# Autor: David Quesada
# VISTAS DE LA APP REPASO8: el formulario de reserva y la página de confirmación.

# render: junta plantilla y datos. redirect: manda al navegador a otra ruta
from django.shortcuts import render, redirect
# ReservaForm: el ModelForm de esta app (repaso8/forms.py)
from .forms import ReservaForm


# /repaso8/ -> muestra el formulario y, si se envía bien, guarda la reserva
def reservar(request):
    if request.method == 'POST':
        # Se ha enviado el formulario: lo rellenamos con los datos recibidos
        form = ReservaForm(request.POST)
        if form.is_valid():
            # Crea la fila en la tabla Reserva con los datos ya validados
            form.save()
            # Redirige para que F5 no vuelva a enviar el formulario
            return redirect('reserva_confirmada')
    else:
        # Primera visita (GET): formulario vacío
        form = ReservaForm()

    # Si es GET o hay errores, se vuelve a pintar el formulario (con sus errores)
    return render(request, 'repaso8/reservar.html', {'form': form})


# /repaso8/confirmada/ -> página que se ve tras una reserva correcta
def confirmada(request):
    return render(request, 'repaso8/confirmada.html')
