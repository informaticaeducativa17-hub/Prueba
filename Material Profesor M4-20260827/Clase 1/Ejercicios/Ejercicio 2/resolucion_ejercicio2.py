# Crear un archivo llamado productos.txt y agregar los siguientes productos uno abajo del otro:
# SmartGlasses VISION-X, EcoBot CleanMaster, FitTech Smartwatch Pro, NutriBlend Pro, EcoBike Commuter, ArtCanvas Studio Kit, Drone Explorer X1


# Resolución
productos = [
    "SmartGlasses VISION-X",
    "EcoBot CleanMaster",
    "FitTech Smartwatch Pro",
    "NutriBlend Pro",
    "EcoBike Commuter",
    "ArtCanvas Studio Kit",
    "Drone Explorer X1"
]

with open("productos.txt", "w+") as archivo:
    # Escribe cada producto en una línea del archivo
    for producto in productos:
        archivo.write(producto + "\n")
    content = archivo.seek(0)
    content = archivo.read()
    print(content)
