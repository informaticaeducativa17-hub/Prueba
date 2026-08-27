from .utils import longitud_lista

def media(lista):
    return sum(lista) / longitud_lista(lista)

def mediana(lista):
    lista_ordenada = sorted(lista)
    n = longitud_lista(lista_ordenada)
    mitad = n // 2
    
    if n % 2 == 0:
        return (lista_ordenada[mitad - 1] + lista_ordenada[mitad]) / 2
    else:
        return lista_ordenada[mitad]
