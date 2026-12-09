# Autor: David Quesada
# FORMULARIOS DE LA APP REPASO8: formulario de reservas generado desde el modelo.

# date: para saber la fecha de hoy con date.today()
from datetime import date

# forms: clases de formularios y ValidationError
from django import forms
# Reserva: el modelo del que sale el formulario
from .models import Reserva


# ModelForm: crea los campos automáticamente a partir del modelo Reserva
class ReservaForm(forms.ModelForm):

    class Meta:
        # Modelo del que se generan los campos
        model = Reserva
        # Campos que se muestran y en qué orden
        fields = ['nombre', 'titulo_libro', 'fecha']
        # Texto que aparece junto a cada campo
        labels = {
            'nombre': 'Tu nombre',
            'titulo_libro': 'Título del libro',
            'fecha': 'Fecha de la reserva',
        }
        # type="date" hace que el navegador muestre un calendario
        widgets = {'fecha': forms.DateInput(attrs={'type': 'date'})}

    # Validación propia del campo fecha: se ejecuta sola al llamar a is_valid()
    def clean_fecha(self):
        fecha = self.cleaned_data['fecha']
        # Si la fecha es anterior a hoy, el formulario no es válido
        if fecha < date.today():
            raise forms.ValidationError(
                'La fecha no puede ser anterior a hoy.'
            )
        # Si todo está bien, se devuelve el valor ya limpio
        return fecha
