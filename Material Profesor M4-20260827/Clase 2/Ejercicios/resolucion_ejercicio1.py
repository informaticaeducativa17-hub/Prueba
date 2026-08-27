import json

# ==========================
# Lista inicial de videojuegos
# ==========================

videojuegos = [
    {
        "titulo": "The Legend of Zelda: Tears of the Kingdom",
        "genero": "Aventura",
        "anio": 2023,
        "plataforma": "Nintendo Switch",
        "precio": 70000
    },
    {
        "titulo": "Elden Ring",
        "genero": "RPG",
        "anio": 2022,
        "plataforma": "PC",
        "precio": 65000
    },
    {
        "titulo": "God of War Ragnarok",
        "genero": "Acción",
        "anio": 2022,
        "plataforma": "PlayStation 5",
        "precio": 68000
    },
    {
        "titulo": "Cyberpunk 2077",
        "genero": "RPG",
        "anio": 2020,
        "plataforma": "PC",
        "precio": 50000
    },
    {
        "titulo": "Minecraft",
        "genero": "Sandbox",
        "anio": 2011,
        "plataforma": "Multiplataforma",
        "precio": 30000
    }
]

# ==========================
# 2. Guardar en videojuegos.json
# ==========================

with open("videojuegos.json", "w", encoding="utf-8") as archivo:
    json.dump(videojuegos, archivo, indent=4, ensure_ascii=False)

print("Archivo videojuegos.json creado correctamente.\n")

# ==========================
# 3. Leer nuevamente el archivo
# ==========================

with open("videojuegos.json", "r", encoding="utf-8") as archivo:
    videojuegos = json.load(archivo)

# ==========================
# 4. Mostrar todos los videojuegos
# ==========================

print("=== TODOS LOS VIDEOJUEGOS ===")

for juego in videojuegos:
    print(f"""
Título: {juego["titulo"]}
Género: {juego["genero"]}
Año: {juego["anio"]}
Plataforma: {juego["plataforma"]}
Precio: ${juego["precio"]}
""")

# ==========================
# 5. Mostrar videojuegos posteriores a 2020
# ==========================

print("=== VIDEOJUEGOS POSTERIORES A 2020 ===")

for juego in videojuegos:
    if juego["anio"] > 2020:
        print(f'{juego["titulo"]} ({juego["anio"]})')

# ==========================
# 6. Calcular el precio promedio
# ==========================

suma = 0

for juego in videojuegos:
    suma += juego["precio"]

promedio = suma / len(videojuegos)

print(f"\nPrecio promedio: ${promedio:.2f}")

# ==========================
# 7. Buscar videojuego por título
# ==========================

titulo_buscar = input("\nIngrese un título para buscar: ")

encontrado = False

for juego in videojuegos:
    if juego["titulo"].lower() == titulo_buscar.lower():
        print("\nVideojuego encontrado:")
        print(juego)
        encontrado = True
        break

if not encontrado:
    print("No se encontró el videojuego.")

# ==========================
# 8. Agregar un nuevo videojuego
# ==========================

print("\n=== AGREGAR NUEVO VIDEOJUEGO ===")

nuevo = {
    "titulo": input("Título: "),
    "genero": input("Género: "),
    "anio": int(input("Año: ")),
    "plataforma": input("Plataforma: "),
    "precio": float(input("Precio: "))
}

videojuegos.append(nuevo)

print("Videojuego agregado correctamente.")

# ==========================
# 9. Guardar nuevamente el archivo
# ==========================

with open("videojuegos.json", "w", encoding="utf-8") as archivo:
    json.dump(videojuegos, archivo, indent=4, ensure_ascii=False)

print("\nArchivo actualizado correctamente.")