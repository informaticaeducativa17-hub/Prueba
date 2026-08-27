# Crear un programa que permita mediante ingreso de datos por teclado ir agregando empleados (nombre y apellido)
# y los guarde en un archivo llamado empleados.txt


# Resolución:
def agregar_empleado():
    nombre = input("Ingrese el nombre del empleado: ")
    apellido = input("Ingrese el apellido del empleado: ")
    
    with open("empleados.txt", "a") as archivo:
        archivo.write(f"{nombre} {apellido}\n")
    print(f"El empleado {nombre} {apellido} ha sido agregado correctamente.")

salir = False
while not salir:
    print("\n1. Agregar empleado")
    print("2. Salir")
        
    opcion = input("Seleccione una opción: ")
        
    if opcion == "1":
        agregar_empleado()
    elif opcion == "2":
        print("Saliendo del programa...")
        salir = True
    else:
        print("Opción no válida. Por favor, seleccione una opción válida.")