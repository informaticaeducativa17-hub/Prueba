# ===========================================================
# CLASE: USO DE JSON EN PYTHON
# ===========================================================


# ===========================================================
# 1. EL MÓDULO JSON
# ===========================================================

"""
Python incorpora una biblioteca estándar llamada json.

No es necesario instalar nada.
"""

import json


# ===========================================================
# 2. CORRESPONDENCIA ENTRE TIPOS DE DATOS
# ===========================================================

"""
Python              JSON
-------------------------
dict       -------> object
list       -------> array
tuple      -------> array
str        -------> string
int        -------> number
float      -------> number
True       -------> true
False      -------> false
None       -------> null
"""

persona = {
    "nombre": "Juan",
    "edad": 25,
    "activo": True,
    "telefono": None
}

print(persona)


# ===========================================================
# 3. CONVERTIR PYTHON A JSON
# ===========================================================

"""
json.dumps()

Convierte un objeto Python en un STRING con formato JSON.

NO crea archivos.
"""

persona = {
    "nombre": "Ana",
    "edad": 30
}

texto_json = json.dumps(persona)

print(texto_json)
print(type(texto_json))


# -----------------------------------------------------------
# INDENT
# -----------------------------------------------------------

"""
Hace que el JSON sea legible.
"""

print(json.dumps(persona, indent=4))


# -----------------------------------------------------------
# ensure_ascii=False
# -----------------------------------------------------------

"""
Permite conservar caracteres especiales.
"""

persona = {
    "nombre": "José"
}

print(json.dumps(persona))
print(json.dumps(persona, ensure_ascii=False))


# -----------------------------------------------------------
# sort_keys
# -----------------------------------------------------------

"""
Ordena las claves alfabéticamente.
"""

print(json.dumps(persona, indent=4, sort_keys=True))


# ===========================================================
# 4. CONVERTIR JSON A PYTHON
# ===========================================================

"""
json.loads()

Convierte un STRING JSON en un objeto Python.
"""

texto = """
{
    "nombre":"Carlos",
    "edad":40
}
"""

persona = json.loads(texto)

print(persona)
print(type(persona))
print(persona["nombre"])


# ===========================================================
# 5. GUARDAR JSON EN UN ARCHIVO
# ===========================================================

"""
json.dump()

Guarda un objeto Python en un archivo JSON.
"""

persona = {
    "nombre": "Laura",
    "edad": 29
}

with open("persona.json", "w", encoding="utf-8") as archivo:
    json.dump(persona, archivo)

print("Archivo creado correctamente.")


# -----------------------------------------------------------
# Mejor presentación
# -----------------------------------------------------------

with open("persona_formateada.json", "w", encoding="utf-8") as archivo:
    json.dump(
        persona,
        archivo,
        indent=4,
        ensure_ascii=False
    )


# ===========================================================
# 6. LEER UN ARCHIVO JSON
# ===========================================================

"""
json.load()

Lee un archivo JSON y devuelve un objeto Python.
"""

with open("2.1_persona_formateada.json", "r", encoding="utf-8") as archivo:
    persona = json.load(archivo)

print(persona)


# ===========================================================
# 7. RESUMEN
# ===========================================================

"""
dump()   -> Python -> Archivo

dumps()  -> Python -> String

load()   -> Archivo -> Python

loads()  -> String -> Python

Regla sencilla:

La letra S significa STRING.
"""


# ===========================================================
# 8. ACCEDIENDO A LOS DATOS
# ===========================================================

datos = {
    "nombre": "Pedro",
    "edad": 20,
    "materias": [
        "Python",
        "Base de Datos",
        "Redes"
    ]
}

print(datos["nombre"])
print(datos["materias"][1])


# ===========================================================
# 9. JSON ANIDADOS
# ===========================================================

empresa = {
    "nombre": "Tech",
    "empleados": [
        {
            "nombre": "Juan",
            "edad": 25
        },
        {
            "nombre": "Ana",
            "edad": 30
        }
    ]
}

print(empresa["empleados"][0]["nombre"])


# ===========================================================
# 10. RECORRIENDO JSON
# ===========================================================

persona = {
    "nombre": "Lucía",
    "edad": 28,
    "ciudad": "La Plata"
}

for clave, valor in persona.items():
    print(clave, valor)


print("\nRecorrer lista de objetos\n")

personas = [
    {
        "nombre": "Ana",
        "edad": 20
    },
    {
        "nombre": "Juan",
        "edad": 30
    },
    {
        "nombre": "Pedro",
        "edad": 22
    }
]

for persona in personas:
    print(persona["nombre"])


# ===========================================================
# 11. MODIFICAR DATOS
# ===========================================================

persona = {
    "nombre": "Juan",
    "edad": 25
}

persona["edad"] = 26

persona["ciudad"] = "La Plata"

print(persona)


# ===========================================================
# 12. ELIMINAR DATOS
# ===========================================================

persona = {
    "nombre": "Juan",
    "edad": 25,
    "ciudad": "La Plata"
}

del persona["edad"]

print(persona)

persona.pop("ciudad")

print(persona)


# ===========================================================
# 13. MANEJO DE ERRORES
# ===========================================================

"""
JSON inválido
"""

texto = """
{
    "nombre":"Juan",
}
"""

try:
    datos = json.loads(texto)

except json.JSONDecodeError:
    print("JSON inválido")


# -----------------------------------------------------------

"""
Archivo inexistente
"""

try:

    with open("archivo_inexistente.json", "r") as archivo:
        datos = json.load(archivo)

except FileNotFoundError:
    print("El archivo no existe.")


# ===========================================================
# 14. OBJETOS NO SERIALIZABLES
# ===========================================================

"""
No todos los objetos Python pueden convertirse a JSON.

Ejemplos:

- datetime
- bytes
- set
- funciones
- objetos personalizados
"""

from datetime import datetime

persona = {
    "nombre": "Juan",
    "fecha": datetime.now() # No se puede serializar, se debe convertir a string con datetime.now().isoformat()
}

try:
    print(json.dumps(persona))
    # tambien se puede usar json.dumps(persona, default=str)
    # print(json.dumps(persona, default=str))

except TypeError as e:
    print(e)


# ¿Y para volver a obtener un datetime?
"""
import json
from datetime import datetime

texto = '{"nombre": "Juan", "fecha": "2026-07-27T12:34:56.123456"}'

persona = json.loads(texto)

persona["fecha"] = datetime.fromisoformat(persona["fecha"])

print(persona)
print(type(persona["fecha"]))
"""


# ===========================================================
# 15. CASO PRÁCTICO COMPLETO
# ===========================================================

alumnos = [
    {
        "nombre": "Ana",
        "nota": 9
    },
    {
        "nombre": "Juan",
        "nota": 7
    },
    {
        "nombre": "Pedro",
        "nota": 10
    }
]

with open("alumnos.json", "w", encoding="utf-8") as archivo:
    json.dump(
        alumnos,
        archivo,
        indent=4,
        ensure_ascii=False
    )


with open("alumnos.json", "r", encoding="utf-8") as archivo:
    alumnos = json.load(archivo)

for alumno in alumnos:
    print(alumno["nombre"], alumno["nota"])


# ===========================================================
# 16. JSON Y APIS
# ===========================================================

"""
La mayoría de las APIs REST utilizan JSON.

Es necesario instalar la biblioteca requests.

pip install requests
"""

"""
import requests

respuesta = requests.get(
    "https://jsonplaceholder.typicode.com/users"
)

usuarios = respuesta.json()

print(usuarios[0]["name"])
"""

# El método .json() ya convierte automáticamente la respuesta
# a un objeto Python.


# ===========================================================
# 17. BUENAS PRÁCTICAS
# ===========================================================

"""
✔ Usar nombres descriptivos.

✔ Utilizar indent=4.

✔ Utilizar encoding="utf-8".

✔ Manejar excepciones.

✔ Validar el JSON recibido.

✔ Leer → modificar → guardar.

✔ Evitar modificar el archivo manualmente.

✔ Documentar la estructura del JSON cuando el proyecto crezca.
"""


# ===========================================================
# 18. ERRORES FRECUENTES
# ===========================================================

"""
ERROR 1

Confundir:

dump()
dumps()

ERROR 2

Confundir:

load()
loads()

ERROR 3

Pensar que JSON es un diccionario.

JSON es un formato de intercambio de datos.

ERROR 4

Olvidar importar json.

ERROR 5

Intentar guardar datetime, set o bytes.

ERROR 6

Usar comillas simples.

Incorrecto

{
    'nombre':'Juan'
}

Correcto

{
    "nombre":"Juan"
}

ERROR 7

Dejar una coma al final.

Incorrecto

{
    "nombre":"Juan",
}

Correcto

{
    "nombre":"Juan"
}
"""