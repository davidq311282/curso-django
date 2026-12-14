# Autor: David Quesada
# Aquí se registran los modelos de 'catalogo' que queremos ver en el panel /admin/.
# Todavía no hay ninguno.
from .models import Sugerencia

# admin: herramientas del panel de administración
from django.contrib import admin
from .models import Autor

# Libro: el modelo definido en models.py de esta misma app
from .models import Libro

# Registra aquí tus modelos.
admin.site.register(Libro)
admin.site.register(Sugerencia)
admin.site.register(Autor)