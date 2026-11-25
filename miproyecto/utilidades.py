def precio_con_iva(precio, iva=4):
    return round(precio * (1 + iva / 100), 2)


def buscar(catalogo, texto):
    resultado = []
    for libro in catalogo:
        if texto.lower() in libro["titulo"].lower():
            resultado.append(libro)
    return resultado
