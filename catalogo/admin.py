# Autor: David Quesada
# Aquí se registran los modelos de 'catalogo' que queremos ver en el panel /admin/.

# admin: herramientas del panel de administración
from django.contrib import admin

# Modelos definidos en models.py de esta misma app
from .models import Autor, Genero, Libro, Sugerencia

# Registra aquí tus modelos.
admin.site.register(Sugerencia)
admin.site.register(Autor)
admin.site.register(Genero)

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    filter_horizontal = ('generos',)