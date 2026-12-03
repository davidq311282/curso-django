# Autor: David Quesada
from django.shortcuts import render

from .forms import LibroSugeridoForm, LibroSugeridoFormSet


def sugerir_libro(request):
    if request.method == "POST":
        form = LibroSugeridoForm(request.POST)
        if form.is_valid():
            return render(
                request,
                "avanzado3/gracias.html",
                {"libros": [form.cleaned_data]},
            )
    else:
        form = LibroSugeridoForm()
    return render(
        request,
        "avanzado3/sugerir.html",
        {"form": form},
    )


def sugerir_varios(request):
    if request.method == "POST":
        formset = LibroSugeridoFormSet(request.POST)
        if formset.is_valid():
            libros = [f.cleaned_data for f in formset if f.cleaned_data]
            return render(
                request,
                "avanzado3/gracias.html",
                {"libros": libros},
            )
    else:
        formset = LibroSugeridoFormSet()
    return render(
        request,
        "avanzado3/varios.html",
        {"formset": formset},
    )
