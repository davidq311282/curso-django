from utilidades import precio_con_iva, buscar

titulo = "Cien años de soledad"
autor = "Gabriel García Márquez"
anio = 1967
precio = 21.90
disponible = True
print(titulo, autor, anio, precio, disponible)
print(f"{titulo}, de {autor} ({anio})")
anio_texto = str(anio)
print("El año en texto es:", anio_texto)

if anio < 1900:
    print("Es un clásico")
elif anio < 2000:
    print("Es del siglo XX")
else:
    print("Es contemporáneo")
if disponible:
    print("Está disponible")
else:
    print("Está agotado")
precio_final = round(precio * 1.04, 2)
print("Con el 4 % de IVA:", precio_final)
titulos = ["Don Quijote de la Mancha", "La Tribuna", "Rayuela"]
for t in titulos:
    print("En el catálogo:", t)
contador = 0
while contador < 3:
    print("Ejemplar reservado número", contador + 1)
    contador += 1
for i in range(3):
    print("Estante número:", i)

# Listas
pendientes = ["Don Quijote de la Mancha", "La Tribuna"]
pendientes.append("Rayuela")
pendientes.remove("La Tribuna")
for p in pendientes:
    print("Pendiente de leer:", p)
# Tuplas
sede = (40.4168, -3.7038)
print("Coordenadas de la biblioteca:", sede)
# Diccionarios
favorito = {"titulo": "Nada", "autor": "Carmen Laforet", "anio": 1945}
print(favorito["titulo"])
favorito["anio"] = 1946
print(favorito)
# Sets
autores = [
"Cervantes", "Pardo Bazán", "Cervantes",
"Cortázar", "Laforet", "Pardo Bazán", "Laforet",
]
sin_repetir = set(autores)
print("Autores sin repetir:", sorted(sin_repetir))

# Ejercicio integrador: una lista de diccionarios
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
anteriores = 0
for libro in catalogo:
    print(f"{libro['titulo']} ({libro['anio']}), de {libro['autor']}")
    if libro["anio"] < 1900:
        anteriores += 1
print("Libros anteriores a 1900:", anteriores)

precio =catalogo[0]["precio"]
print("Precio con IVA calculado con función:", precio_con_iva(precio=precio))
print("Con el 21 % de IVA:", precio_con_iva(precio=precio, iva=21))
encontrados = buscar(catalogo, "años")
for libro in encontrados:
    print("Encontrado:", libro["titulo"])

class Libro:
    def __init__(self, titulo, autor, anio, precio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.precio = precio

    def __str__(self):

        return f"{self.titulo} ({self.anio})"

    def ficha(self):
        print(f"{self.titulo}, de {self.autor}: {self.precio} euros")


class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, precio, formato):
        super().__init__(titulo=titulo, autor=autor, anio=anio, precio=precio)
        self.formato = formato
libro1 = Libro(titulo="La Tribuna", autor="Emilia Pardo Bazán",
anio=1883, precio=9.95)
libro1.ficha()
print(libro1)
libro2 = LibroDigital(
titulo="Rayuela",
autor="Julio Cortázar",
anio=1963,
precio=18.50,
formato="EPUB",
)
libro2.ficha()
print("Formato:", libro2.formato)
precio_texto = input("¿Cuánto cuesta el libro en tu librería, en euros? ")
precio = float(precio_texto) # ahora precio es un número
print("Has escrito un precio de", precio, "euros")