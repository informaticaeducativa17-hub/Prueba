import requests

nombre = input("Ingrese el nombre del Pokémon: ").lower()

url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"

respuesta = requests.get(url)

if respuesta.status_code == 200:
    pokemon = respuesta.json()

    print("\n===== POKÉMON =====")
    print("Nombre:", pokemon["name"].title())
    print("ID:", pokemon["id"])
    print("Experiencia Base:", pokemon["base_experience"])

    print("\nEstadísticas:")

    for stat in pokemon["stats"]:
        print(f"{stat['stat']['name']}: {stat['base_stat']}")

else:
    print("Ese Pokémon no existe.")