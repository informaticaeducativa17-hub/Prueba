# Abrir el archivo empleados.txt en modo lectura y mostrar por pantalla los empleados


# Resolución
with open("empleados.txt", "r", encoding="utf-8") as archivo:

    for linea in archivo:
        print(linea.strip())