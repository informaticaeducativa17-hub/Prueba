# Cuando el JSON comienza con {}, al cargarlo en Python obtendremos un diccionario

import json

with open("3_pedido.json", encoding="utf-8") as archivo:
    pedido = json.load(archivo)

print(pedido["cliente"]["nombre"])
print(pedido["estado"])
print(pedido["productos"][0]["nombre"])


# recorrer los productos
for producto in pedido["productos"]:
    print(
        f"{producto['cantidad']} x {producto['nombre']} "
        f"- ${producto['precio_unitario']}"
    )