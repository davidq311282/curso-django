# Autor: David Quesada
# PRÁCTICA 1: repaso de Python (variables, condicionales, bucles, colecciones,
# funciones y clases).

# Importa las funciones creadas en utilidades.py
from utilidades import precio_con_iva, buscar

# Variables de distintos tipos: texto (str), entero (int), decimal (float) y booleano (bool)
titulo = "Cien años de soledad"
autor = "Gabriel García Márquez"
anio = 1967
precio = 21.90
disponible = True
# Muestra todas las variables en una misma línea
print(titulo, autor, anio, precio, disponible)
# f-string: permite meter variables dentro de un texto usando llaves {}
print(f"{titulo}, de {autor} ({anio})")
# str() convierte el número en texto
anio_texto = str(anio)
print("El año en texto es:", anio_texto)

# Condicional: clasifica el libro según su año
if anio < 1900:
    print("Es un clásico")
elif anio < 2000:
    print("Es del siglo XX")
else:
    print("Es contemporáneo")
# Comprueba si el libro está disponible (True) o agotado (False)
if disponible:
    print("Está disponible")
else:
    print("Está agotado")
# Calcula el precio con el 4 % de IVA y lo redondea a 2 decimales
precio_final = round(precio * 1.04, 2)
print("Con el 4 % de IVA:", precio_final)
# Lista de títulos
titulos = ["Don Quijote de la Mancha", "La Tribuna", "Rayuela"]
# Bucle for: recorre la lista y muestra cada título
for t in titulos:
    print("En el catálogo:", t)
# Bucle while: se repite mientras el contador sea menor que 3
contador = 0
while contador < 3:
    print("Ejemplar reservado número", contador + 1)
    # Suma 1 al contador; sin esto, el bucle no terminaría nunca
    contador += 1
# range(3) genera los números 0, 1 y 2
for i in range(3):
    print("Estante número:", i)

# Listas
# Una lista se puede modificar: permite añadir y quitar elementos
pendientes = ["Don Quijote de la Mancha", "La Tribuna"]
# append() añade un elemento al final
pendientes.append("Rayuela")
# remove() elimina el elemento indicado
pendientes.remove("La Tribuna")
# Muestra los libros que quedan en la lista
for p in pendientes:
    print("Pendiente de leer:", p)
# Tuplas
# Una tupla es parecida a una lista, pero no se puede modificar
sede = (40.4168, -3.7038)
print("Coordenadas de la biblioteca:", sede)
# Diccionarios
# Un diccionario guarda los datos como pares clave: valor
favorito = {"titulo": "Nada", "autor": "Carmen Laforet", "anio": 1945}
# Accede a un valor por medio de su clave
print(favorito["titulo"])
# Cambia el valor de la clave 'anio'
favorito["anio"] = 1946
print(favorito)
# Sets
# Lista con autores repetidos
autores = [
"Cervantes", "Pardo Bazán", "Cervantes",
"Cortázar", "Laforet", "Pardo Bazán", "Laforet",
]
# set() crea un conjunto y elimina los repetidos
sin_repetir = set(autores)
# sorted() ordena los autores alfabéticamente
print("Autores sin repetir:", sorted(sin_repetir))

# Ejercicio integrador: una lista de diccionarios
# Cada diccionario de la lista representa un libro
catalogo = [
{
"titulo": "Don Quijote de la Mancha",
"autor": "Miguel de Cervantes",
"anio": 1605,
"precio": 19.90,
"disponible": True,
},
{
"titulo": "Los pazos de Ulloa",
"autor": "Emilia Pardo Bazán",
"anio": 1886,
"precio": 10.50,
"disponible": False,
},
{
"titulo": "Cien años de soledad",
"autor": "Gabriel García Márquez",
"anio": 1967,
"precio": 21.90,
"disponible": True,
},
{
"titulo": "Nada",
"autor": "Carmen Laforet",
"anio": 1945,
"precio": 16.90,
"disponible": True,
},
]
# Contador de libros anteriores a 1900
anteriores = 0
# Recorre el catálogo y muestra los datos de cada libro
for libro in catalogo:
    print(f"{libro['titulo']} ({libro['anio']}), de {libro['autor']}")
    # Si el libro es anterior a 1900, suma 1 al contador
    if libro["anio"] < 1900:
        anteriores += 1
print("Libros anteriores a 1900:", anteriores)

# Toma el precio del primer libro (las listas empiezan a contar en 0)
precio =catalogo[0]["precio"]
# Usa la función con el IVA por defecto (4 %)
print("Precio con IVA calculado con función:", precio_con_iva(precio=precio))
# Usa la misma función, pero indicando un 21 % de IVA
print("Con el 21 % de IVA:", precio_con_iva(precio=precio, iva=21))
# Busca los libros cuyo título contiene 'años'
encontrados = buscar(catalogo, "años")
# Muestra los libros encontrados
for libro in encontrados:
    print("Encontrado:", libro["titulo"])

# Clase: molde para crear objetos de tipo libro
class Libro:
    # Constructor: se ejecuta al crear un libro y guarda sus datos
    def __init__(self, titulo, autor, anio, precio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.precio = precio

    # Define el texto que se muestra al hacer print() del objeto
    def __str__(self):

        return f"{self.titulo} ({self.anio})"

    # Método que muestra una ficha con los datos del libro
    def ficha(self):
        print(f"{self.titulo}, de {self.autor}: {self.precio} euros")


# Clase hija: hereda todo de Libro y además añade el formato
class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, precio, formato):
        # super() llama al constructor de la clase padre (Libro)
        super().__init__(titulo=titulo, autor=autor, anio=anio, precio=precio)
        # Atributo propio, que solo tienen los libros digitales
        self.formato = formato
# Crea un objeto de la clase Libro
libro1 = Libro(titulo="La Tribuna", autor="Emilia Pardo Bazán",
anio=1883, precio=9.95)
# Llama a su método ficha()
libro1.ficha()
# Aquí se usa automáticamente el método __str__
print(libro1)
# Crea un objeto de la clase LibroDigital
libro2 = LibroDigital(
titulo="Rayuela",
autor="Julio Cortázar",
anio=1963,
precio=18.50,
formato="EPUB",
)
# ficha() está en Libro, pero LibroDigital también lo tiene por herencia
libro2.ficha()
print("Formato:", libro2.formato)
# input() pide un dato al usuario y siempre lo devuelve como texto
precio_texto = input("¿Cuánto cuesta el libro en tu librería, en euros? ")
# float() convierte el texto en número decimal (hay que escribirlo con punto: 19.90)
precio = float(precio_texto) # ahora precio es un número
print("Has escrito un precio de", precio, "euros")