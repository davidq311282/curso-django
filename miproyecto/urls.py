# Autor: David Quesada
# RUTAS PRINCIPALES DEL PROYECTO: decide qué app atiende cada dirección.
"""
Configuración de las URLs del proyecto miproyecto.

"""
# admin: panel de administración de Django
from django.contrib import admin
# path: define una ruta. include: incorpora las rutas de otra app
from django.urls import path, include

from django.contrib.auth.views import LoginView, LogoutView

# Lista de rutas. Django la recorre de arriba abajo y usa la primera que coincide
urlpatterns = [
    # /admin/ -> panel de administración
    path('admin/', admin.site.urls),
    # / -> rutas de la app catalogo (catalogo/urls.py)
    path('', include('catalogo.urls')),
    # /avanzado11/panel/ -> rutas de la app avanzado11 (avanzado11/urls.py)
    path('', include('avanzado11.urls')),
    # /avanzado2/... -> rutas de la app avanzado2 (avanzado2/urls.py)
    path('avanzado2/', include('avanzado2.urls')),
    # /repaso3/... -> rutas de la app repaso3 (repaso3/urls.py)
    path('repaso3/', include('repaso3.urls')),
    path("", include("avanzado3.urls")),
    # /repaso4/... -> rutas de la app repaso4 (repaso4/urls.py)
    path('repaso4/', include('repaso4.urls')),
    # /repaso5/... -> rutas de la app repaso5 (repaso5/urls.py)
    path('repaso5/', include('repaso5.urls')),
    path('avanzado5/', include('avanzado5.urls')),
    # /repaso6/... -> rutas de la app repaso6 (repaso6/urls.py)
    path('repaso6/', include('repaso6.urls')),
    # /repaso7/... -> rutas de la app repaso7 (repaso7/urls.py)
    path('repaso7/', include('repaso7.urls')),
    # /repaso8/... -> rutas de la app repaso8 (repaso8/urls.py)
    path('repaso8/', include('repaso8.urls')),
    # /repaso9/... -> rutas de la app repaso9 (repaso9/urls.py)
    path('repaso9/', include('repaso9.urls')),
    # /repaso10/... -> rutas de la app repaso10 (repaso10/urls.py)
    path('repaso10/', include('repaso10.urls')),
    # /repaso11/... -> rutas de la app repaso11 (repaso11/urls.py)
    path('repaso11/', include('repaso11.urls')),
    # /repaso12/... -> rutas de la app repaso12 (repaso12/urls.py)
    path('repaso12/', include('repaso12.urls')),
    # /avanzado4/... -> rutas de la app avanzado4 (avanzado4/urls.py)
    path('avanzado4/', include('avanzado4.urls')),
    path('', include('avanzado4.urls')),
    path("login/", LoginView.as_view(template_name="login.html"), name="login",),
    path("logout/", LogoutView.as_view(), name="logout"),
   
]
