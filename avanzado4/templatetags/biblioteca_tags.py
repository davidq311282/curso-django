from django import template
from  catalogo.datos import LIBROS
register = template.Library()

@register.filter
def euros (value):
    return f"{value:.2f}".replace('.', ',') + " €"

@register.filter
def recorte (texto, longitud):
    longitud = int(longitud)
    if len(texto) <= longitud:
        return texto[:longitud] + "..."
    
@register.simple_tag
def total_libros(solo_disponibles=False):
    if solo_disponibles:
        return len([libro for libro in LIBROS if libro["disponible"]])
    return len(LIBROS)