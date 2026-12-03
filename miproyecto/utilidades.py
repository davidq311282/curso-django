# Autor: David Quesada
# Funciones de ayuda que se reutilizan en otros archivos (por ejemplo, en practica1.py).

# Devuelve el precio con el IVA sumado. Si no se indica el IVA, usa el 4 %
def precio_con_iva(precio, iva=4):
    # round(..., 2) redondea el resultado a 2 decimales
    return round(precio * (1 + iva / 100), 2)


# Devuelve los libros del catálogo cuyo título contiene el texto indicado
def buscar(catalogo, texto):
    # Lista vacía donde se guardan los libros encontrados
    resultado = []
    # Recorre los libros uno a uno
    for libro in catalogo:
        # lower() pasa todo a minúsculas para no distinguir entre mayúsculas y minúsculas
        if texto.lower() in libro["titulo"].lower():
            resultado.append(libro)
    # Devuelve la lista (estará vacía si no se encontró nada)
    return resultado
