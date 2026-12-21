# Autor: David Quesada
# CONFIGURACIÓN GENERAL DEL PROYECTO: apps, base de datos, idioma, seguridad...
"""
Configuración de Django para el proyecto miproyecto.

Generado con 'django-admin startproject' usando Django 5.2.19.

Más información sobre este archivo:
https://docs.djangoproject.com/en/5.2/topics/settings/

Lista completa de opciones y sus valores:
https://docs.djangoproject.com/en/5.2/ref/settings/
"""

# Path: sirve para manejar rutas de carpetas y archivos
from pathlib import Path
import os
from dotenv import load_dotenv
import dj_database_url
load_dotenv()

# Las rutas dentro del proyecto se crean así: BASE_DIR / 'subcarpeta'.
# Carpeta raíz del proyecto (donde está manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent


# Configuración rápida para desarrollo: no es adecuada para producción
# Ver https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# AVISO DE SEGURIDAD: mantén en secreto la clave que se use en producción
# Clave secreta que Django usa para firmar sesiones, cookies, etc. No se debe compartir
# Si no hay variable de entorno (por ejemplo, en local sin .env), usa una clave solo para desarrollo
SECRET_KEY = os.environ.get("SECRET_KEY", "django-insecure-clave-solo-para-desarrollo")

# AVISO DE SEGURIDAD: no actives DEBUG en producción
# True: muestra los errores con detalle. Solo para desarrollo; en producción, False
DEBUG = os.environ.get("DEBUG", "False") == "True"

# Dominios desde los que se puede acceder a la web.
# Vacío y con DEBUG = True, solo funciona en local (localhost)
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "").split(",")

RENDER_HOST = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if RENDER_HOST: ALLOWED_HOSTS.append(RENDER_HOST)

# Definición de las aplicaciones

# Aplicaciones activas. Cada app nueva hay que añadirla aquí, pero DESPUÉS de
# crearla con startapp: si se añade antes de que exista, manage.py da error
INSTALLED_APPS = [
    # Panel de administración (/admin/)
    'django.contrib.admin',
    # Usuarios, contraseñas, grupos y permisos
    'django.contrib.auth',
    # Registro interno de los modelos (lo usan los permisos)
    'django.contrib.contenttypes',
    # Sesiones: recuerda datos de cada visitante
    'django.contrib.sessions',
    # Mensajes de aviso para el usuario
    'django.contrib.messages',
    # Archivos estáticos: CSS, JavaScript e imágenes
    'django.contrib.staticfiles',
    # --- Nuestras apps ---
    # App del catálogo de libros
    'catalogo',
    # App del repaso de la sesión 2
    'repaso2',
    # App de la práctica avanzada 2
    'avanzado2',
     # App de la repaso de la sesión 3
    'repaso3',
    'avanzado3',
    'repaso4',
    'avanzado4',
    # App del repaso de la sesión 5 (calculadora de IVA)
    'repaso5',
    'avanzado5',
    'repaso6',
    # App del repaso de la sesión 7 (jQuery y AJAX: libros clásicos)
    'repaso7',
    # App del repaso de la sesión 8 (formularios: reservas)
    'repaso8',
    # App del repaso de la sesión 9 (modelos y relaciones: autores españoles)
    'repaso9',
    # App del repaso de la sesión 10 (relaciones avanzadas: índice de géneros)
    'repaso10',
    # App del repaso de la sesión 11 (seguridad: página protegida con login)
    'repaso11',
    # App del repaso de la sesión 12 (sesiones: libro favorito)
    'repaso12',
    # App de la práctica avanzada 10 (modelo intermedio through y anotaciones)
    'avanzado10',
    # App de la práctica avanzada 11 (grupos, permisos, inlines y pruebas)
    'avanzado11',

]

# Capas por las que pasa cada petición antes de llegar a la vista, y cada
# respuesta antes de llegar al navegador. El orden importa
MIDDLEWARE = [
    # Mejoras de seguridad (por ejemplo, redirigir a HTTPS si se configura)
    'django.middleware.security.SecurityMiddleware',
    # WhiteNoise: sirve los archivos estáticos en producción (va justo después de SecurityMiddleware)
    'whitenoise.middleware.WhiteNoiseMiddleware',
    # Activa las sesiones en cada petición
    'django.contrib.sessions.middleware.SessionMiddleware',
    # Ajustes generales, como añadir la barra final a las URLs
    'django.middleware.common.CommonMiddleware',
    # Protege los formularios contra ataques CSRF
    'django.middleware.csrf.CsrfViewMiddleware',
    # Añade request.user: el usuario que ha iniciado sesión
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    # Activa los mensajes de aviso
    'django.contrib.messages.middleware.MessageMiddleware',
    # Evita que otra web muestre la nuestra dentro de un marco (clickjacking)
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Archivo principal de rutas (URLs) del proyecto
ROOT_URLCONF = 'miproyecto.urls'

# Configuración de las plantillas HTML
TEMPLATES = [
    {
        # Motor de plantillas: el propio de Django
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Carpetas extra donde buscar plantillas (ninguna por ahora)
        #'DIRS': [],#
        'DIRS': [BASE_DIR / 'templates'],
        # Busca también en la carpeta 'templates' de cada app
        'APP_DIRS': True,
        'OPTIONS': {
            # Datos disponibles automáticamente en todas las plantillas
            'context_processors': [
                # request: la petición actual
                'django.template.context_processors.request',
                # user y perms: usuario actual y sus permisos
                'django.contrib.auth.context_processors.auth',
                # messages: los mensajes de aviso
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Aplicación WSGI que usa el servidor (definida en miproyecto/wsgi.py)
WSGI_APPLICATION = 'miproyecto.wsgi.application'


# Base de datos
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

# Base de datos: SQLite, que guarda todo en el archivo db.sqlite3
DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}"
        )
}


# Validación de contraseñas
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

# Reglas que deben cumplir las contraseñas de los usuarios
AUTH_PASSWORD_VALIDATORS = [
    {
        # No puede parecerse a los datos del usuario
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        # Debe tener una longitud mínima (8 por defecto)
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        # No puede ser una contraseña muy común
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        # No puede estar formada solo por números
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Idioma y zona horaria (internacionalización)
# https://docs.djangoproject.com/en/5.2/topics/i18n/

# Idioma del proyecto: español de España
LANGUAGE_CODE = 'es-es'

# Zona horaria
TIME_ZONE = 'Europe/Madrid'

# Activa las traducciones
USE_I18N = True

# Guarda las fechas teniendo en cuenta la zona horaria
USE_TZ = True


# Archivos estáticos (CSS, JavaScript, imágenes)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

# Dirección desde la que se sirven los archivos estáticos
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
        },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }

# Tipo de campo por defecto para la clave primaria
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field


# Tipo de campo que se usa por defecto para el id de los modelos
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'
LOGIN_URL = 'login'

SESSION_COOKIE_AGE = 60