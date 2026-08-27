import json
import os

ARCHIVO = "biblioteca.json"


# ========================================
# Funciones para cargar y guardar
# ========================================

def cargar_biblioteca():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    else:
        return []


def guardar_biblioteca(biblioteca):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(biblioteca, archivo, indent=4, ensure_ascii=False)


# ========================================
# Funciones del sistema
# ========================================

def agregar_libro(biblioteca):
    print("\n--- Agregar libro ---")

    isbn = input("ISBN: ")

    # Verificar que no exista
    for libro in biblioteca:
        if libro["ISBN"] == isbn:
            print("Ese ISBN ya existe.")
            return

    nuevo = {
        "ISBN": isbn,
        "titulo": input("Título: "),
        "autor": input("Autor: "),
        "editorial": input("Editorial: "),
        "anio": int(input("Año: ")),
        "disponible": True
    }

    biblioteca.append(nuevo)
    guardar_biblioteca(biblioteca)
    print("Libro agregado correctamente.")


def buscar_isbn(biblioteca):
    isbn = input("\nIngrese el ISBN: ")

    for libro in biblioteca:
        if libro["ISBN"] == isbn:
            print(libro)
            return

    print("Libro no encontrado.")


def buscar_autor(biblioteca):
    autor = input("\nIngrese el autor: ").lower()

    encontrado = False

    for libro in biblioteca:
        if autor in libro["autor"].lower():
            print(libro)
            encontrado = True

    if not encontrado:
        print("No se encontraron libros.")


def buscar_titulo(biblioteca):
    titulo = input("\nIngrese el título: ").lower()

    encontrado = False

    for libro in biblioteca:
        if titulo in libro["titulo"].lower():
            print(libro)
            encontrado = True

    if not encontrado:
        print("No se encontraron libros.")


def eliminar_libro(biblioteca):
    isbn = input("\nISBN del libro a eliminar: ")

    for libro in biblioteca:
        if libro["ISBN"] == isbn:
            biblioteca.remove(libro)
            guardar_biblioteca(biblioteca)
            print("Libro eliminado.")
            return

    print("Libro no encontrado.")


def modificar_libro(biblioteca):
    isbn = input("\nISBN del libro a modificar: ")

    for libro in biblioteca:
        if libro["ISBN"] == isbn:

            print("Deje vacío si no desea modificar el campo.")

            titulo = input(f"Título ({libro['titulo']}): ")
            autor = input(f"Autor ({libro['autor']}): ")
            editorial = input(f"Editorial ({libro['editorial']}): ")
            anio = input(f"Año ({libro['anio']}): ")
            disponible = input(
                f"Disponible ({libro['disponible']}) [True/False]: ")

            if titulo != "":
                libro["titulo"] = titulo

            if autor != "":
                libro["autor"] = autor

            if editorial != "":
                libro["editorial"] = editorial

            if anio != "":
                libro["anio"] = int(anio)

            if disponible != "":
                libro["disponible"] = disponible.lower() == "true"

            guardar_biblioteca(biblioteca)
            print("Libro modificado.")
            return

    print("Libro no encontrado.")


def mostrar_todos(biblioteca):
    print("\n===== BIBLIOTECA =====")

    if len(biblioteca) == 0:
        print("No hay libros.")
        return

    for libro in biblioteca:
        print(f"""
ISBN: {libro["ISBN"]}
Título: {libro["titulo"]}
Autor: {libro["autor"]}
Editorial: {libro["editorial"]}
Año: {libro["anio"]}
Disponible: {libro["disponible"]}
""")


def mostrar_disponibles(biblioteca):
    print("\n===== LIBROS DISPONIBLES =====")

    encontrado = False

    for libro in biblioteca:
        if libro["disponible"]:
            print(f'{libro["titulo"]} - {libro["autor"]}')
            encontrado = True

    if not encontrado:
        print("No hay libros disponibles.")


# ========================================
# Programa principal
# ========================================

biblioteca = cargar_biblioteca()

while True:

    print("""
======== GESTOR DE BIBLIOTECA ========

1. Agregar libro
2. Buscar por ISBN
3. Buscar por autor
4. Buscar por título
5. Eliminar libro
6. Modificar libro
7. Mostrar todos
8. Mostrar disponibles
9. Salir
""")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_libro(biblioteca)

    elif opcion == "2":
        buscar_isbn(biblioteca)

    elif opcion == "3":
        buscar_autor(biblioteca)

    elif opcion == "4":
        buscar_titulo(biblioteca)

    elif opcion == "5":
        eliminar_libro(biblioteca)

    elif opcion == "6":
        modificar_libro(biblioteca)

    elif opcion == "7":
        mostrar_todos(biblioteca)

    elif opcion == "8":
        mostrar_disponibles(biblioteca)

    elif opcion == "9":
        print("Hasta luego.")
        break

    else:
        print("Opción incorrecta.")