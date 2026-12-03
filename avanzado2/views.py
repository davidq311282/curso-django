# Autor: David Quesada
# VISTAS DE LA APP AVANZADO2 (práctica avanzada 2, todavía en desarrollo).

# render: sirve para mostrar plantillas HTML (todavía no se usa)
from django.shortcuts import render
# TemplateView: vista basada en clases que muestra una plantilla HTML
from django.views.generic import TemplateView
# Importa la lista de libros de la app catalogo
from catalogo.datos import LIBROS
from django.http import Http404, HttpResponse

# Creamos la clase: vista que muestra la plantilla acerca.html
class AcercaView(TemplateView):
    # Plantilla HTML que se va a mostrar
    template_name = "avanzado2/acerca.html"
    
    # Prepara los datos (contexto) que se envían a la plantilla
    def get_context_data(self, **kwargs):
        # Recupera los datos que Django ya prepara por defecto
        contexto = super().get_context_data(**kwargs)
        # Añade la lista de libros: en la plantilla se usará como 'libros'
        contexto["mensaje"] = "Esta vista es una clase, no una función"
        
        contexto["total"] = len(LIBROS)
        # Devuelve todos los datos a la plantilla
        return contexto
    
# Vista basada en función (fuera de la clase): busca libros por título con ?q=
def buscar(request):
    termino = request.GET.get("q", "")
    if not termino:
        return HttpResponse("Escribe algo para buscar, con ?q=don en la URL")

    encontrados = []
    for libro in LIBROS:
        if termino.lower() in libro["titulo"].lower():
            encontrados.append(libro["titulo"])

    if not encontrados:
        return HttpResponse("No hay libros con ese título")
    return HttpResponse("<br>".join(encontrados))


# Vista basada en función: muestra un libro por su id
def detalle(request, id):
    for libro in LIBROS:
        if libro["id"] == id:
            return HttpResponse(f"{libro['titulo']} ({libro['anio']})")
    raise Http404("Ese libro no existe")

def precios(request):
    return render(request, "avanzado4/precios.html", {"libros": LIBROS})
