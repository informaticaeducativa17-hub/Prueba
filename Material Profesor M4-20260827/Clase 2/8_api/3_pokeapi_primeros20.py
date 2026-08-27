import requests

url = "https://pokeapi.co/api/v2/pokemon?limit=20"

respuesta = requests.get(url)

if respuesta.status_code == 200:
    datos = respuesta.json()

    print("Primeros 20 Pokémon:\n")

    for pokemon in datos["results"]:
        print(pokemon["name"])