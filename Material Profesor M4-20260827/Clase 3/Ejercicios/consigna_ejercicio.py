"""
===========================================
Ejercicio: Organización de un proyecto con módulos
===========================================

Objetivo
--------
Desarrollar un programa organizado en varios módulos que permita ingresar
las notas de un grupo de estudiantes y luego calcular algunas estadísticas.

El programa deberá calcular:
- Promedio de las notas.
- Nota máxima.
- Nota mínima.
- Cantidad de aprobados (nota >= 6).

-------------------------------------------
Estructura del proyecto
-------------------------------------------

analizador_notas/
│
├── main.py
├── datos.py
├── estadisticas.py
└── utilidades.py

-------------------------------------------
Archivo: datos.py
-------------------------------------------

Crear una función llamada:

    obtener_notas()

La función deberá solicitar al usuario cuántas notas desea ingresar.
Luego deberá pedir cada nota por teclado y almacenarla en una lista.

Finalmente deberá devolver la lista completa.

Ejemplo:

¿Cuántas notas desea ingresar?: 4

Ingrese la nota 1: 8
Ingrese la nota 2: 6
Ingrese la nota 3: 10
Ingrese la nota 4: 7

-------------------------------------------
Archivo: estadisticas.py
-------------------------------------------

Crear las siguientes funciones:

    calcular_promedio(lista)
    obtener_maximo(lista)
    obtener_minimo(lista)
    contar_aprobados(lista)

Cada función debe recibir una lista de números y devolver el resultado
correspondiente.

-------------------------------------------
Archivo: utilidades.py
-------------------------------------------

Crear una función llamada:

    mostrar_resultado(nombre, valor)

que imprima un resultado con el siguiente formato:

Promedio: 7.75
Máxima: 10
Mínima: 6
Aprobados: 4

-------------------------------------------
Archivo: main.py
-------------------------------------------

Desde este archivo deberán:

1. Importar las funciones necesarias.
2. Obtener las notas ingresadas por el usuario.
3. Calcular todas las estadísticas.
4. Mostrar los resultados utilizando la función mostrar_resultado().

Este será el único archivo que deberá ejecutarse.

-------------------------------------------
Ejemplo de ejecución
-------------------------------------------

¿Cuántas notas desea ingresar?: 5

Ingrese la nota 1: 8
Ingrese la nota 2: 5
Ingrese la nota 3: 10
Ingrese la nota 4: 6
Ingrese la nota 5: 7

Promedio: 7.2
Máxima: 10
Mínima: 5
Aprobados: 4

-------------------------------------------
Restricciones
-------------------------------------------

- No escribir todo el código en un único archivo.
- Cada función debe realizar una única tarea.
- No utilizar variables globales.
- El programa debe ejecutarse únicamente desde main.py.

¡Éxitos!
"""