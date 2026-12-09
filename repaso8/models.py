# Autor: David Quesada
# MODELOS DE LA APP REPASO8: la tabla donde se guardan las reservas.

# models: contiene la clase Model y los tipos de campo
from django.db import models


# Cada objeto Reserva es una fila de la tabla repaso8_reserva
class Reserva(models.Model):
    # Nombre de quien reserva (texto corto, como mucho 100 caracteres)
    nombre = models.CharField(max_length=100)
    # Título del libro que quiere reservar (texto corto)
    titulo_libro = models.CharField(max_length=200)
    # Día de la reserva (solo fecha, sin hora)
    fecha = models.DateField()

    # Texto que se ve en el admin y en el shell para cada reserva
    def __str__(self):
        return f'{self.nombre} - {self.titulo_libro} ({self.fecha})'
