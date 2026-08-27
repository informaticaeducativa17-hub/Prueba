from datos import obtener_notas
from estadisticas import (
    calcular_promedio,
    obtener_maximo,
    obtener_minimo,
    contar_aprobados,
)
from utilidades import mostrar_resultado


def main():
    notas = obtener_notas()

    promedio = calcular_promedio(notas)
    maxima = obtener_maximo(notas)
    minima = obtener_minimo(notas)
    aprobados = contar_aprobados(notas)

    print("\nResultados")
    print("-" * 20)

    mostrar_resultado("Promedio", round(promedio, 2))
    mostrar_resultado("Máxima", maxima)
    mostrar_resultado("Mínima", minima)
    mostrar_resultado("Aprobados", aprobados)



main()