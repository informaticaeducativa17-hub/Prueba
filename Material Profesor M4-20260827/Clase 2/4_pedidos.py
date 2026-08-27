# Cuando el JSON comienza con [], al cargarlo en Python obtendremos una lista

import json

with open("4_pedidos.json", encoding="utf-8") as archivo:
    pedidos = json.load(archivo)

print(type(pedidos))
# Cada elemento de esa lista es un diccionario:
print(type(pedidos[0]))

# Acceder a los datos
# Primer pedido:
print(pedidos[0])

# Nombre del cliente del primer pedido:
print(pedidos[0]["cliente"])

# Recorrer todos los pedidos:
for pedido in pedidos:
    print(f"Pedido #{pedido['id_pedido']} - {pedido['cliente']} - {pedido['estado']}")