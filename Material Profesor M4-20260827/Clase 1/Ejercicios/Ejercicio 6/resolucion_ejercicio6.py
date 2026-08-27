# Nos solicitaron crear un programa que cuente cuantas palabras tiene el archivo preambulo.txt


# Resolución:
with open("ejercicio6/preambulo.txt", "r") as archivo:
    contenido = archivo.read()
    palabras = contenido.split()
    cantidad_palabras = len(palabras)

print(f"El archivo preambulo.txt contiene {cantidad_palabras} palabras.")
