# Autor: David Quesada
# ADMIN DE LA APP REPASO8: permite ver las reservas en /admin/
from django.contrib import admin
from .models import Reserva

admin.site.register(Reserva)
