# Autor: David Quesada
# Punto de entrada para servidores web ASÍNCRONOS (ASGI). Se usa al publicar la web.
"""
Configuración ASGI del proyecto miproyecto.

Ofrece el objeto ASGI que usa el servidor en la variable ``application``.

Más información sobre este archivo:
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

# os: para trabajar con variables de entorno
import os

# Función de Django que crea la aplicación ASGI
from django.core.asgi import get_asgi_application

# Indica qué archivo de configuración debe usar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'miproyecto.settings')

# Objeto que el servidor web usa para comunicarse con el proyecto
application = get_asgi_application()
