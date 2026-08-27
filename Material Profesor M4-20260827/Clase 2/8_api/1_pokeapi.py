import requests

# Nombre del Pokémon
pokemon = "pikachu"

# URL de la API
url = f"https://pokeapi.co/api/v2/pokemon/{pokemon}"

# Realizar la petición
respuesta = requests.get(url)

# Verificar que la petición fue exitosa
if respuesta.status_code == 200:
    datos = respuesta.json()
    print(datos)

    print("Información del Pokémon:")
    print(f"ID: {datos['id']}")
    print(f"Nombre: {datos['name'].title()}")
    print(f"Altura: {datos['height']}")
    print(f"Peso: {datos['weight']}")

    print("\nTipos:")
    for tipo in datos["types"]:
        print("-", tipo["type"]["name"])

    print("\nHabilidades:")
    for habilidad in datos["abilities"]:
        print("-", habilidad["ability"]["name"])

else:
    print("No se encontró el Pokémon.")