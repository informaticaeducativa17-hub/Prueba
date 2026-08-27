import os

ARCHIVO = "alumnos.txt"


def mostrar_menu():
    print("\n========== MENÚ ==========")
    print("1. Registrar alumno")
    print("2. Mostrar alumnos")
    print("3. Buscar alumno")
    print("4. Salir")


def registrar_alumno():
    nombre = input("Nombre del alumno: ")
    nota = input("Nota: ")

    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(f"{nombre};{nota}\n")

    print("Alumno registrado correctamente.")


def mostrar_alumnos():
    if not os.path.exists(ARCHIVO):
        print("No existen alumnos registrados.")
        return

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()

    if len(lineas) == 0:
        print("El archivo está vacío.")
        return

    print("\nListado de alumnos:\n")

    for linea in lineas:
        nombre, nota = linea.strip().split(";")
        print(f"Alumno: {nombre} - Nota: {nota}")


def buscar_alumno():
    if not os.path.exists(ARCHIVO):
        print("No existen alumnos registrados.")
        return

    buscado = input("Ingrese el nombre del alumno: ").lower()

    encontrado = False

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            nombre, nota = linea.strip().split(";")

            if buscado in nombre.lower():
                print("\nAlumno encontrado")
                print(f"Nombre: {nombre}")
                print(f"Nota: {nota}")
                encontrado = True

    if not encontrado:
        print("No se encontró el alumno.")


def main():
    opcion = ""

    while opcion != "4":
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_alumno()

        elif opcion == "2":
            mostrar_alumnos()

        elif opcion == "3":
            buscar_alumno()

        elif opcion == "4":
            print("Fin del programa.")

        else:
            print("Opción incorrecta.")


main()