"""
Ejemplo de solución - Consumo de una API pública

API elegida:
https://api.chucknorris.io/

Descripción:
El programa consulta la API de Chuck Norris y muestra
un chiste aleatorio obtenido desde la API.
"""

import requests

# Endpoint de la API para obtener un chiste aleatorio
url = "https://api.chucknorris.io/jokes/random"

# Realizar la petición HTTP
respuesta = requests.get(url)

# Verificar que la consulta fue exitosa
if respuesta.status_code == 200:

    # Convertir la respuesta JSON en un diccionario Python
    datos = respuesta.json()

    print("=== Chuck Norris Joke ===")
    print()

    print(datos["value"])

    print()
    print("ID del chiste:")
    print(datos["id"])

else:
    print("Error al consultar la API.")
    print(f"Código de estado: {respuesta.status_code}")