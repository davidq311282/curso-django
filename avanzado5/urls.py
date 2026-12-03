from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista, name="avanzado5_lista"),
]