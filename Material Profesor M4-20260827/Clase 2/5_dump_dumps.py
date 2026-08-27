"""
====================================================
DIFERENCIA ENTRE json.dump() Y json.dumps()
====================================================

Aunque sus nombres son muy parecidos, cumplen funciones distintas.

----------------------------------------------------
1. json.dump()
----------------------------------------------------

- Convierte un objeto de Python a formato JSON.
- Guarda el resultado directamente en un archivo.

Sintaxis:

json.dump(objeto, archivo)

Ejemplo:
"""

import json

persona = {
    "nombre": "Ana",
    "edad": 20,
    "ciudad": "La Plata"
}

# Guardar el diccionario en un archivo JSON
with open("persona.json", "w", encoding="utf-8") as archivo:
    json.dump(persona, archivo, indent=4, ensure_ascii=False)

print("Archivo persona.json creado correctamente.")

"""
----------------------------------------------------
2. json.dumps()
----------------------------------------------------

- Convierte un objeto de Python a una cadena (str) con formato JSON.
- NO guarda nada en un archivo.

Sintaxis:

texto_json = json.dumps(objeto)

Ejemplo:
"""

texto_json = json.dumps(persona, indent=4, ensure_ascii=False)

print("\nContenido generado por dumps():")
print(texto_json)

print("\nTipo de dato devuelto por dumps():")
print(type(texto_json))


# si queremos guardar en un archivo con dumps()
""" 
persona = {
    "nombre": "Ana",
    "edad": 20,
    "ciudad": "La Plata"
}

with open("persona.json", "w", encoding="utf-8") as archivo:
    archivo.write(
        json.dumps(persona, indent=4, ensure_ascii=False)
    ) 
"""


"""
----------------------------------------------------
¿Cuándo usar cada uno?
----------------------------------------------------

Usar dump():
✔ Cuando quieras guardar un JSON en un archivo.

Usar dumps():
✔ Cuando necesites el JSON como texto.
✔ Para enviarlo por una API.
✔ Para mostrarlo por pantalla.
✔ Para almacenarlo en una variable.

----------------------------------------------------
Resumen
----------------------------------------------------

dump()  -> Python → Archivo JSON

dumps() -> Python → String (texto JSON)

La "s" de dumps() puede recordarse como:

    dumps() = String
               ↑
        Devuelve un string

Mientras que dump() escribe directamente en un archivo.

----------------------------------------------------
Error muy común
----------------------------------------------------

Muchos principiantes escriben algo como:

with open("datos.json", "w") as archivo:
    json.dumps(persona, archivo)

Esto produce un error porque dumps() NO recibe un archivo.

La forma correcta es:

json.dump(persona, archivo)

o, si ya tienes el string:

texto = json.dumps(persona)
archivo.write(texto)

----------------------------------------------------
Regla para recordar
----------------------------------------------------

Si hay un archivo abierto (with open(...)):
    → usa dump()

Si quieres obtener un texto JSON:
    → usa dumps()
"""