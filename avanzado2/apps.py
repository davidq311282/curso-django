# Autor: David Quesada
# Configuración de la app 'avanzado2'.

# AppConfig: clase base de Django para configurar una app
from django.apps import AppConfig


# Clase con los datos de configuración de esta app
class Avanzado2Config(AppConfig):
    # Tipo de campo que se usa para el id de los modelos de esta app
    default_auto_field = 'django.db.models.BigAutoField'
    # Nombre de la app (el mismo que ponemos en INSTALLED_APPS)
    name = 'avanzado2'
