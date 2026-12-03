# Autor: David Quesada
# Punto de entrada para servidores web SÍNCRONOS (WSGI). Se usa al publicar la web.
"""
Configuración WSGI del proyecto miproyecto.

Ofrece el objeto WSGI que usa el servidor en la variable ``application``.

Más información sobre este archivo:
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

# os: para trabajar con variables de entorno
import os

# Función de Django que crea la aplicación WSGI
from django.core.wsgi import get_wsgi_application

# Indica qué archivo de configuración debe usar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'miproyecto.settings')

# Objeto que el servidor web usa para comunicarse con el proyecto
application = get_wsgi_application()
