# Autor: David Quesada
from datetime import date

from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator
from django.forms import formset_factory


def validar_anio_no_futuro(valor):
    if valor > date.today().year:
        raise ValidationError("El año no puede ser posterior al actual.")


def validar_sin_espacios_extremos(valor):
    if valor != valor.strip():
        raise ValidationError(
            "El título no puede empezar ni acabar con espacios."
        )


class LibroSugeridoForm(forms.Form):
    titulo = forms.CharField(
        strip=False,
        validators=[MinLengthValidator(3), validar_sin_espacios_extremos],
    )
    autor = forms.CharField(max_length=100)
    anio = forms.IntegerField(
        min_value=1000,
        validators=[validar_anio_no_futuro],
    )


LibroSugeridoFormSet = formset_factory(LibroSugeridoForm, extra=3)
