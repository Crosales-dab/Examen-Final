def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Copias por género.")
    print("2. Búsqueda de álbumes por rango de precio.")
    print("3. Actualizar precio de álbum.")
    print("4. Agregar álbum.")
    print("5. Eliminar álbum.")
    print("6. Salir.")

def copias_genero(albumes, catalogo, genero):
    for llave in albumes:
        print(llave)

def busqueda_precio(albumes, catalogo, p_min, p_max):

def actualizar_precio(catalogo, codigo, nuevo, nuevo_precio):


def buscar_codigo(diccionario, codigo):

def validar_codigo(codigo):
    if codigo == "" or codigo == " ":
        return False
    else:
        return True

def validar_titulo(titulo):
    if titulo == "" or titulo == " ":
        return False
    else:
        return True

def validar_artista(artista):
    if artista == "" or artista == " ":
        return False
    else:
        return True

def validar_genero(genero):
    if genero == "" or genero == " ":
        return False
    else:
        return True

def validar_año_lanzamiento(año_lanzamiento):
    if año_lanzamiento < 0 :
        return False
    else:
        return True

def validar_sello_discografico(sello_discografico):
    if sello_discografico == "" or sello_discografico == " ":
        return False
    else:
        return True

def validar_es_nacional(es_nacional):
    if es_nacional == "s":
        return True
    elif es_nacional == "n":
        return False

def validar_precio(precio):
    if precio < 0:
        return False
    else:
        return True

def validar_copias(copias):
    if copias < 0 :
        return False
    else:
        return True

def agregar_album(albumes, catalogo):
    codigo = input("Ingrese código del álbum: ")
    titulo = input("Ingrese título: ")
    artista = input("Ingrese artista: ")
    genero = input("Ingrese género: ")
    año_lanzamiento = input("Ingrese año lanzamiento: ")
    sello_discografico = input("Ingrese sello discográfico: ")
    es_nacional = input("¿Es nacional? (s/n): ")
    precio = input("Ingrese precio: ")
    copias = input("Ingrese copias: ")

def eliminar_codigo(albumes, catalogo, codigo):


albumes = {}
catalogo = {}

while True:
    menu()

    opc = int(input("Ingrese una opción: "))

    if opc == 1:
        genero = input("Ingrese genero: ")
        copias_genero(albumes, catalogo, genero)
    elif opc == 2:
        p_min = int(input("Ingrese precio mínimo: "))
        p_max = int(input("Ingrese precio máximo: "))
        busqueda_precio(albumes, catalogo, p_min, p_max)
    elif opc == 3:
        actualizar_precio()
    elif opc ==4:
        agregar_album()
    elif opc == 5 :
        codigo_eliminar = input("Ingrese el código del album a eliminar: ")
        eliminar_codigo(albumes, catalogo, codigo_eliminar)
    elif opc == 6 :
        print("Adios!")
        break
    else:
        print("Debe ingresar un número entre 1 y 6!!")