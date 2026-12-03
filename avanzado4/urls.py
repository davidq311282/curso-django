from django.urls import path
from . import views

urlpatterns = [
    path("avanzado4/precios/", views.precios, name="avanzado4_precios"),
]