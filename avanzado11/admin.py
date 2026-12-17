# Autor: David Quesada
# Admin de 'avanzado11': edita los libros de un autor desde la ficha del autor.

# admin: herramientas del panel de administración
from django.contrib import admin

# Modelos de 'catalogo' (su admin.py no se toca)
from catalogo.models import Autor, Libro

# catalogo ya registró Autor (va antes en INSTALLED_APPS): se anula ese registro
# porque un modelo no puede registrarse dos veces
admin.site.unregister(Autor)


# TabularInline: los libros del autor como una tabla dentro de su página
class LibroInline(admin.TabularInline):
    model = Libro
    # Una fila vacía para añadir un libro nuevo
    extra = 1


# Se registra Autor de nuevo, ahora con sus libros incrustados
@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    inlines = [LibroInline]
