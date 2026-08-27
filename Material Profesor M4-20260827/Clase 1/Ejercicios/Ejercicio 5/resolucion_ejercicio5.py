# Nos solicitaron que desarrollemos un programa para eliminar el archivo productos.txt que esta corrupto.


# Resolución
import os

archivo_a_eliminar = "ejercicio5/productos.txt"

if os.path.exists(archivo_a_eliminar):
    os.remove(archivo_a_eliminar)
    print(f"El archivo '{archivo_a_eliminar}' ha sido eliminado correctamente.")
else:
    print(f"El archivo '{archivo_a_eliminar}' no existe.")