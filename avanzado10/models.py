# Autor: David Quesada
# Modelos de 'avanzado10': una lista de lectura con un modelo intermedio propio
# (through) para guardar el puesto de cada libro dentro de la lista.

# models: clases de Django para crear modelos y sus campos
from django.db import models

# Libro: el modelo de 'catalogo' al que apuntan las listas (no se modifica)
from catalogo.models import Libro


class ListaLectura(models.Model):
    nombre = models.CharField(max_length=100)
    # through='Entrada': la tabla intermedia es el modelo Entrada, escrito por mí
    # related_name='listas': desde un libro, libro.listas.all() da sus listas
    libros = models.ManyToManyField(
        Libro,
        through='Entrada',
        related_name='listas',
    )

    def __str__(self):
        return self.nombre


class Entrada(models.Model):
    # Las dos claves ajenas que forman la relación lista <-> libro
    lista = models.ForeignKey(ListaLectura, on_delete=models.CASCADE)
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE)
    # Datos propios de la relación
    posicion = models.PositiveIntegerField()
    # auto_now_add: se rellena sola con la fecha del día al crear la entrada
    fecha_alta = models.DateField(auto_now_add=True)

    class Meta:
        # Las entradas se devuelven ordenadas por su puesto en la lista
        ordering = ['posicion']

    def __str__(self):
        return f'{self.posicion}. {self.libro}'
