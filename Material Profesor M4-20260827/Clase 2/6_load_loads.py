"""
====================================================
DIFERENCIA ENTRE json.load() Y json.loads()
====================================================

Aunque sus nombres son muy parecidos, cumplen funciones distintas.

----------------------------------------------------
1. json.load()
----------------------------------------------------

- Lee un archivo JSON.
- Convierte su contenido en un objeto de Python.

Sintaxis:

objeto = json.load(archivo)

Ejemplo:
"""

import json

# Suponiendo que existe un archivo llamado persona.json
with open("persona.json", "r", encoding="utf-8") as archivo:
    persona = json.load(archivo)

print("Contenido leído con load():")
print(persona)

print("\nTipo de dato obtenido:")
print(type(persona))

"""
----------------------------------------------------
2. json.loads()
----------------------------------------------------

- Lee una cadena (str) que contiene JSON.
- Convierte esa cadena en un objeto de Python.
- NO lee archivos.

Sintaxis:

objeto = json.loads(texto_json)

Ejemplo:
"""

texto_json = """
{
    "nombre": "Ana",
    "edad": 20,
    "ciudad": "La Plata"
}
"""

persona = json.loads(texto_json)

print("\nContenido leído con loads():")
print(persona)

print("\nTipo de dato obtenido:")
print(type(persona))

"""
----------------------------------------------------
¿Cuándo usar cada uno?
----------------------------------------------------

Usar load():
✔ Cuando los datos están almacenados en un archivo .json.

Usar loads():
✔ Cuando el JSON ya está en una variable de tipo str.
✔ Cuando recibes datos desde una API.
✔ Cuando lees JSON desde una base de datos.
✔ Cuando el JSON llega por una conexión de red.

----------------------------------------------------
Resumen
----------------------------------------------------

load()  -> Archivo JSON → Python

loads() -> String JSON → Python

La "s" de loads() puede recordarse como:

    loads() = String
               ↑
       Lee un string

Mientras que load() lee directamente desde un archivo.

----------------------------------------------------
Error muy común
----------------------------------------------------

Muchos principiantes escriben algo como:

with open("persona.json", "r") as archivo:
    persona = json.loads(archivo)

Esto produce un error porque loads() espera un string,
no un archivo abierto.

La forma correcta es:

persona = json.load(archivo)

o, si primero lees el contenido:

texto = archivo.read()
persona = json.loads(texto)

----------------------------------------------------
Relación entre las cuatro funciones
----------------------------------------------------

Es útil recordar las cuatro funciones de json:

dump()   -> Python → Archivo JSON

dumps()  -> Python → String JSON

load()   -> Archivo JSON → Python

loads()  -> String JSON → Python

----------------------------------------------------
Regla para recordar
----------------------------------------------------

Si trabajas con un archivo abierto (with open(...)):
    → usa load()

Si tienes un texto (str) con formato JSON:
    → usa loads()
"""