autor_buscado = input("¿De qué autor quieres ver los libros? ")

libros = [
    {"titulo": "Los pazos de Ulloa", "autor": "Emilia Pardo Bazán"},
    {"titulo": "La Tribuna", "autor": "Emilia Pardo Bazán"},
    {"titulo": "Nada", "autor": "Carmen Laforet"},
    {"titulo": "Rayuela", "autor": "Julio Cortázar"},
]

def libros_de(catalogo, autor):
    titulos = []
    # recorre el catálogo y añade a titulos
    # el título de cada libro de ese autor
    for libro in catalogo:
        if libro["autor"] == autor:
            titulos.append(libro["titulo"])
    return titulos

encontrados = libros_de(libros, autor_buscado)
for titulo in encontrados:
    print("Libro de", autor_buscado + ":", titulo)
print("Libros encontrados:", len(encontrados))
