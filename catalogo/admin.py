# Autor: David Quesada
# Aquí se registran los modelos de 'catalogo' que queremos ver en el panel /admin/.

# admin: herramientas del panel de administración
from django.contrib import admin

# Modelos definidos en models.py de esta misma app
from .models import Autor, Genero, Libro, Sugerencia

# Registra aquí tus modelos.
#admin.site.register(Sugerencia)
admin.site.register(Autor)
admin.site.register(Genero)

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'anio', 'precio', 'disponible')
    list_filter = ('disponible', 'autor')
    search_fields = ('titulo', 'autor__nombre')
    filter_horizontal = ('generos',)
    
@admin.register(Sugerencia)
class SugerenciaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'anio', 'fecha')