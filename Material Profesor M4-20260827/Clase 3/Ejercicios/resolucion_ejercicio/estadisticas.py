def calcular_promedio(lista):
    return sum(lista) / len(lista)


def obtener_maximo(lista):
    return max(lista)


def obtener_minimo(lista):
    return min(lista)


def contar_aprobados(lista):
    contador = 0

    for nota in lista:
        if nota >= 6:
            contador += 1

    return contador