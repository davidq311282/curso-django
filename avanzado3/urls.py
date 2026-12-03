# Autor: David Quesada
from django.urls import path
from . import views

urlpatterns = [
    path(
        "avanzado3/",
        views.sugerir_libro,
        name="avanzado3_sugerir",
    ),
    path(
        "avanzado3/varios/",
        views.sugerir_varios,
        name="avanzado3_varios",
    ),
]
