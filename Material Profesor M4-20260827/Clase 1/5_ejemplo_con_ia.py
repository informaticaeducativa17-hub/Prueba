def agregar_empleado():
    nombre = input("Nombre del empleado: ")
    puesto = input("Puesto: ")
    salario = float(input("Salario: "))

    with open("empleados.txt", "a") as archivo:
        archivo.write(f"{nombre},{puesto},{salario}\n")

    print("Empleado agregado correctamente.\n")


def mostrar_empleados():
    try:
        with open("empleados.txt", "r") as archivo:
            lineas = archivo.readlines()
            print(lineas)

            if len(lineas) == 0:
                print("No hay empleados registrados.\n")
                return

            print("\n----- LISTA DE EMPLEADOS -----")
            for linea in lineas:
                nombre, puesto, salario = linea.strip().split(",")
                print(f"Nombre: {nombre}")
                print(f"Puesto: {puesto}")
                print(f"Salario: ${float(salario):,.2f}")
                print("-" * 30)

    except FileNotFoundError:
        print("El archivo empleados.txt no existe.\n")


def promedio_salarios():
    try:
        with open("empleados.txt", "r") as archivo:
            total = 0 # acumulador
            cantidad = 0 # contador

            for linea in archivo:
                nombre, puesto, salario = linea.strip().split(",")
                total += float(salario)
                cantidad += 1

            if cantidad == 0:
                print("No hay empleados registrados.\n")
            else:
                promedio = total / cantidad
                print(f"\nPromedio de salarios: ${promedio:,.2f}\n")

    except FileNotFoundError:
        print("El archivo empleados.txt no existe.\n")


def main():
    while True:
        print("====== MENÚ ======")
        print("1. Agregar empleado")
        print("2. Mostrar empleados")
        print("3. Promedio de salarios")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_empleado()

        elif opcion == "2":
            mostrar_empleados()

        elif opcion == "3":
            promedio_salarios()

        elif opcion == "4":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.\n")


main()