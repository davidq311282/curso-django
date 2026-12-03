#!/usr/bin/env python
# Autor: David Quesada
# Herramienta de línea de comandos del proyecto. Se usa siempre así:
#   python manage.py <comando>   (runserver, startapp, migrate, check...)
# Lo genera Django y normalmente no hace falta modificarlo.
"""Utilidad de línea de comandos de Django para tareas de administración."""
# os: permite leer y crear variables de entorno
import os
# sys: da acceso a lo que escribimos en la terminal (sys.argv)
import sys


# Función principal: prepara Django y ejecuta el comando pedido
def main():
    """Ejecuta las tareas de administración."""
    # Le dice a Django dónde está la configuración (miproyecto/settings.py)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'miproyecto.settings')
    # Intenta importar Django
    try:
        from django.core.management import execute_from_command_line
    # Si Django no está instalado (o el venv no está activado), muestra un
    # mensaje de error más claro
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # Ejecuta el comando escrito en la terminal, por ejemplo: runserver
    execute_from_command_line(sys.argv)


# Solo se ejecuta si lanzamos este archivo directamente, no si se importa
if __name__ == '__main__':
    main()
