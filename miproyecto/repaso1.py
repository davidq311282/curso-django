# Autor: David Quesada
# REPASO 1: buscar los libros de un autor usando una función.

# Pide al usuario el nombre del autor
autor_buscado = input("¿De qué autor quieres ver los libros? ")

# Lista de diccionarios: cada diccionario es un libro
libros = [
    {"titulo": "Los pazos de Ulloa", "autor": "Emilia Pardo Bazán"},
    {"titulo": "La Tribuna", "autor": "Emilia Pardo Bazán"},
    {"titulo": "Nada", "autor": "Carmen Laforet"},
    {"titulo": "Rayuela", "autor": "Julio Cortázar"},
]

# Función que devuelve los títulos de los libros de un autor
def libros_de(catalogo, autor):
    # Lista vacía donde se guardan los títulos encontrados
    titulos = []
    # recorre el catálogo y añade a titulos
    # el título de cada libro de ese autor
    for libro in catalogo:
        # Comprueba si el autor del libro es exactamente el que buscamos
        if libro["autor"] == autor:
            # Añade el título a la lista
            titulos.append(libro["titulo"])
    # Devuelve todos los títulos encontrados
    return titulos

# Llama a la función con nuestros libros y el autor escrito por el usuario
encontrados = libros_de(libros, autor_buscado)
# Muestra cada título encontrado
for titulo in encontrados:
    print("Libro de", autor_buscado + ":", titulo)
# len() cuenta cuántos libros se han encontrado
print("Libros encontrados:", len(encontrados))
