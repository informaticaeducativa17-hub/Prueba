"""
============================================================
CLASE: APLICACIONES DE CONSOLA (CLI) CON ARGPARSE
============================================================

Objetivos de la clase:

1. Comprender qué es una aplicación CLI.
2. Crear programas que reciban información desde la terminal.
3. Utilizar argumentos posicionales y opcionales.
4. Utilizar argparse para construir interfaces de consola.
5. Validar los datos recibidos.
6. Crear comandos y opciones de ayuda.
7. Construir una pequeña aplicación CLI completa.

------------------------------------------------------------
¿QUÉ ES UNA CLI?
------------------------------------------------------------

CLI significa:

    Command Line Interface

Es una interfaz que permite interactuar con un programa
utilizando comandos escritos en una terminal.

Ejemplo:

    python calculadora.py 10 20

En lugar de tener botones o ventanas, el usuario escribe
instrucciones.

Las aplicaciones CLI son muy utilizadas en:

- Administración de servidores
- Automatización
- DevOps
- Ciencia de datos
- Machine Learning
- Bases de datos
- Herramientas de desarrollo
- Scripts de automatización
- Procesamiento de archivos
"""


# ============================================================
# 1. PRIMER EJEMPLO: LEER ARGUMENTOS DESDE LA TERMINAL
# ============================================================

"""
Antes de utilizar argparse, podemos acceder a los argumentos
de la terminal mediante sys.argv (vector de argumentos).

Por ejemplo:

    python programa.py Juan 25

Python recibe:

    sys.argv[0] -> programa.py
    sys.argv[1] -> Juan
    sys.argv[2] -> 25
"""

import sys

print("Argumentos recibidos:")

for argumento in sys.argv:
    print(argumento)


# ============================================================
# IMPORTANTE
# ============================================================

"""
El código anterior funciona, pero tiene varios problemas.

¿Qué ocurre si el usuario ejecuta?

    python programa.py

¿O si escribe?

    python programa.py Juan

¿Y si escribe?

    python programa.py Juan abc

Tenemos que encargarnos manualmente de:

- comprobar si existen los argumentos
- comprobar su posición
- validar los tipos
- mostrar mensajes de error
- explicar cómo utilizar el programa

Para solucionar este problema podemos utilizar: argparse
"""


# ============================================================
# 2. PRIMER PROGRAMA CON ARGPARSE
# ============================================================

import argparse


# Creamos el objeto parser.
#
# Este objeto será el encargado de:
#
# - definir los argumentos
# - leer los argumentos
# - validarlos
# - mostrar errores
# - generar automáticamente la ayuda

parser = argparse.ArgumentParser(
    description="Programa que saluda a un usuario."
)


# Agregamos un argumento.
#
# Este argumento es POSICIONAL.
#
# El usuario deberá escribirlo obligatoriamente.

parser.add_argument(
    "nombre",
    help="Nombre del usuario"
)


# Parseamos los argumentos recibidos.
args = parser.parse_args()


# Podemos acceder al argumento mediante:
#
# args.nombre

print(f"Hola, {args.nombre}!")


# ============================================================
# 3. ¿CÓMO EJECUTAMOS EL PROGRAMA?
# ============================================================

"""
Guardar el archivo como:

    saludo.py

Luego abrir una terminal y ejecutar:

    python saludo.py Juan

Resultado:

    Hola, Juan!

------------------------------------------------------------

También podemos solicitar ayuda:

    python saludo.py --help

argparse genera automáticamente una pantalla de ayuda.

Esto es una de las principales ventajas de utilizar argparse.
"""


# ============================================================
# 4. ARGUMENTOS POSICIONALES
# ============================================================

"""
Los argumentos posicionales son argumentos obligatorios.

Ejemplo:

    python saludo.py Juan

La posición indica qué representa cada dato.

Ejemplo:

    python calculadora.py 10 20

10 -> primer número
20 -> segundo número
"""


# ============================================================
# 5. EJEMPLO: CALCULADORA
# ============================================================

"""
Vamos a crear una calculadora sencilla.

Uso:

    python calculadora.py 10 5

El programa deberá sumar los números.
"""

parser = argparse.ArgumentParser(
    description="Suma dos números."
)

parser.add_argument(
    "numero1",
    type=float,
    help="Primer número"
)

parser.add_argument(
    "numero2",
    type=float,
    help="Segundo número"
)

args = parser.parse_args()

resultado = args.numero1 + args.numero2

print(f"Resultado: {resultado}")


# ============================================================
# 6. ¿POR QUÉ UTILIZAMOS type=float?
# ============================================================

"""
Si no especificamos type, argparse recibe los valores como
cadenas de texto.

Por ejemplo:

    "10"
    "20"

Pero nosotros queremos trabajar con números.

Al indicar:

    type=float

argparse convierte automáticamente:

    "10" -> 10.0
    "20" -> 20.0

También podemos utilizar:

    type=int

cuando necesitamos números enteros.
"""


# ============================================================
# 7. ARGUMENTOS OPCIONALES
# ============================================================

"""
Además de los argumentos posicionales podemos tener
ARGUMENTOS OPCIONALES.

Ejemplo:

    python saludo.py Juan --edad 25

Los argumentos opcionales normalmente comienzan con:

    -

o:

    --

Por ejemplo:

    --edad
    --nombre
    --precio
"""


# ============================================================
# 8. EJEMPLO CON --EDAD
# ============================================================

parser = argparse.ArgumentParser(
    description="Información de un usuario."
)

parser.add_argument(
    "nombre",
    help="Nombre del usuario"
)

parser.add_argument(
    "--edad",
    type=int,
    help="Edad del usuario"
)

args = parser.parse_args()

print(f"Nombre: {args.nombre}")

if args.edad is not None:
    print(f"Edad: {args.edad}")


# ============================================================
# 9. ARGUMENTOS OPCIONALES CON VALOR POR DEFECTO
# ============================================================

"""
Podemos indicar un valor por defecto utilizando:

    default=

Ejemplo:

    --cantidad

Si el usuario no especifica la cantidad,
utilizaremos 1.
"""

parser = argparse.ArgumentParser(
    description="Ejemplo de valor por defecto."
)

parser.add_argument(
    "producto",
    help="Nombre del producto"
)

parser.add_argument(
    "--cantidad",
    type=int,
    default=1,
    help="Cantidad de productos"
)

args = parser.parse_args()

print(f"Producto: {args.producto}")
print(f"Cantidad: {args.cantidad}")


# ============================================================
# 10. ARGUMENTOS BOOLEANOS: action="store_true"
# ============================================================

"""
A veces solamente queremos saber si el usuario activó
una determinada opción.

Por ejemplo:

    --descuento

Podemos utilizar:

    action="store_true"

Si el usuario escribe:

    --descuento

el valor será:

    True

Si no lo escribe:

    False
"""

parser = argparse.ArgumentParser(
    description="Calculadora de precios."
)

parser.add_argument(
    "precio",
    type=float,
    help="Precio del producto"
)

parser.add_argument(
    "--descuento",
    action="store_true",
    help="Aplicar un descuento del 10%"
)

args = parser.parse_args()

precio_final = args.precio

if args.descuento:
    precio_final *= 0.90

print(f"Precio final: ${precio_final:.2f}")


# ============================================================
# 11. SHORT OPTIONS
# ============================================================

"""
Podemos definir una opción larga y una corta.

Por ejemplo:

    -v
    --verbose

Ambas significan lo mismo.

Ejemplo:

    python programa.py --verbose

o:

    python programa.py -v
"""

parser = argparse.ArgumentParser(
    description="Ejemplo de opción corta y larga."
)

parser.add_argument(
    "-v",
    "--verbose",
    action="store_true",
    help="Mostrar información detallada"
)

args = parser.parse_args()

if args.verbose:
    print("Modo detallado activado.")
else:
    print("Modo normal.")


# ============================================================
# 12. REQUIRED=True
# ============================================================

"""
Un argumento opcional normalmente no es obligatorio.

Pero podemos convertirlo en obligatorio utilizando:

    required=True

Ejemplo:

    --nombre

será obligatorio.
"""

parser = argparse.ArgumentParser(
    description="Ejemplo de argumento opcional obligatorio."
)

parser.add_argument(
    "--nombre",
    required=True,
    help="Nombre del usuario"
)

args = parser.parse_args()

print(f"Hola, {args.nombre}!")


# ============================================================
# 13. ELECCIÓN ENTRE OPCIONES
# ============================================================

"""
Podemos limitar los valores permitidos utilizando:

    choices=

Por ejemplo, si nuestro programa tiene diferentes modos:

    resumen
    detalle

podemos hacer:

    choices=["resumen", "detalle"]

Entonces:

    python programa.py --modo resumen

es válido.

Pero:

    python programa.py --modo pepe

generará un error.
"""

parser = argparse.ArgumentParser(
    description="Ejemplo de choices."
)

parser.add_argument(
    "--modo",
    choices=["resumen", "detalle"],
    default="resumen",
    help="Modo de ejecución"
)

args = parser.parse_args()

print(f"Modo seleccionado: {args.modo}")


# ============================================================
# 14. EJEMPLO INTEGRADOR: ANALIZADOR DE VENTAS
# ============================================================

"""
Ahora vamos a construir una aplicación CLI más realista.

Supongamos que tenemos una empresa que quiere calcular
información básica sobre una venta.

El programa recibirá:

- producto
- precio
- cantidad

Y tendrá una opción:

    --descuento

Uso:

    python ventas.py Notebook 800000 2

o:

    python ventas.py Notebook 800000 2 --descuento
"""


parser = argparse.ArgumentParser(
    description="Calculadora de ventas."
)

parser.add_argument(
    "producto",
    help="Nombre del producto"
)

parser.add_argument(
    "precio",
    type=float,
    help="Precio unitario"
)

parser.add_argument(
    "cantidad",
    type=int,
    help="Cantidad vendida"
)

parser.add_argument(
    "--descuento",
    action="store_true",
    help="Aplicar un descuento del 10%"
)

args = parser.parse_args()


subtotal = args.precio * args.cantidad

if args.descuento:
    descuento = subtotal * 0.10
else:
    descuento = 0

total = subtotal - descuento


print()
print("========== VENTA ==========")
print(f"Producto:  {args.producto}")
print(f"Precio:    ${args.precio:.2f}")
print(f"Cantidad:  {args.cantidad}")
print(f"Subtotal:  ${subtotal:.2f}")
print(f"Descuento: ${descuento:.2f}")
print(f"TOTAL:     ${total:.2f}")
print("============================")


# ============================================================
# 15. VALIDACIÓN DE VALORES
# ============================================================

"""
argparse también nos permite controlar qué valores son válidos.

Por ejemplo, una cantidad no debería ser negativa.

Podemos crear una función de validación.
"""


def cantidad_positiva(valor):
    """
    Convierte el valor a entero y verifica que sea positivo.
    """

    numero = int(valor)

    if numero <= 0:
        raise argparse.ArgumentTypeError(
            "La cantidad debe ser mayor que cero."
        )

    return numero


parser = argparse.ArgumentParser(
    description="Venta con validación."
)

parser.add_argument(
    "producto",
    help="Nombre del producto"
)

parser.add_argument(
    "cantidad",
    type=cantidad_positiva,
    help="Cantidad vendida"
)

args = parser.parse_args()

print(
    f"Se registraron {args.cantidad} unidades "
    f"de {args.producto}."
)


# ============================================================
# 16. SUBCOMANDOS
# ============================================================

"""
Una CLI también puede tener diferentes comandos.

Por ejemplo:

    python sistema.py agregar
    python sistema.py listar
    python sistema.py eliminar

Este concepto aparece muchísimo en herramientas reales.

Ejemplos conocidos:

    git add
    git commit
    git push

En estos casos:

    git

es el programa.

Mientras que:

    add
    commit
    push

son comandos.


------------------------------------------------------------
Vamos a crear una pequeña CLI con subcomandos.
"""


parser = argparse.ArgumentParser(
    description="Sistema de productos."
)

subparsers = parser.add_subparsers(
    dest="comando"
)


# ------------------------------------------------------------
# COMANDO: agregar
# ------------------------------------------------------------

parser_agregar = subparsers.add_parser(
    "agregar",
    help="Agregar un producto"
)

parser_agregar.add_argument(
    "producto",
    help="Nombre del producto"
)

parser_agregar.add_argument(
    "precio",
    type=float,
    help="Precio del producto"
)


# ------------------------------------------------------------
# COMANDO: listar
# ------------------------------------------------------------

parser_listar = subparsers.add_parser(
    "listar",
    help="Listar productos"
)


args = parser.parse_args()


if args.comando == "agregar":

    print(
        f"Producto agregado: {args.producto}"
    )

    print(
        f"Precio: ${args.precio:.2f}"
    )

elif args.comando == "listar":

    print("Lista de productos:")

    print("- Notebook")
    print("- Mouse")
    print("- Teclado")


# ============================================================
# 17. EJEMPLOS DE USO
# ============================================================

"""
Podríamos ejecutar:

    python sistema.py agregar Notebook 800000

Resultado:

    Producto agregado: Notebook
    Precio: $800000.00


También:

    python sistema.py listar

Resultado:

    Lista de productos:
    - Notebook
    - Mouse
    - Teclado


Y podemos consultar:

    python sistema.py --help

o:

    python sistema.py agregar --help
"""


# ============================================================
# 18. PROYECTO FINAL DE LA CLASE
# ============================================================

"""
Vamos a crear una CLI que permita analizar ventas.

El programa tendrá tres comandos:

    ventas agregar
    ventas listar
    ventas resumen


Ejemplos:

    python ventas.py agregar Notebook 800000 2

    python ventas.py listar

    python ventas.py resumen


La idea es que los alumnos incorporen:

- argparse
- argumentos posicionales
- argumentos opcionales
- tipos
- choices
- subcomandos
- validaciones
- funciones
"""


# ============================================================
# PROYECTO FINAL
# ============================================================

import argparse


def cantidad_positiva(valor):
    """
    Valida que la cantidad sea un entero positivo.
    """

    numero = int(valor)

    if numero <= 0:
        raise argparse.ArgumentTypeError(
            "La cantidad debe ser mayor que cero."
        )

    return numero


def agregar_venta(args):
    """
    Procesa el comando agregar.
    """

    subtotal = args.precio * args.cantidad

    print()
    print("Venta registrada")
    print("----------------")
    print(f"Producto: {args.producto}")
    print(f"Precio: ${args.precio:.2f}")
    print(f"Cantidad: {args.cantidad}")
    print(f"Subtotal: ${subtotal:.2f}")


def listar_ventas(args):
    """
    Procesa el comando listar.

    En una aplicación real, aquí podríamos consultar
    una base de datos o un archivo.
    """

    print()
    print("Ventas registradas")
    print("------------------")
    print("1. Notebook - $800000 - 2 unidades")
    print("2. Mouse    - $25000  - 3 unidades")
    print("3. Teclado  - $45000  - 1 unidad")


def mostrar_resumen(args):
    """
    Procesa el comando resumen.
    """

    ventas = [
        1600000,
        75000,
        45000
    ]

    total = sum(ventas)

    print()
    print("Resumen de ventas")
    print("-----------------")
    print(f"Cantidad de ventas: {len(ventas)}")
    print(f"Facturación total: ${total:.2f}")
    print(f"Promedio por venta: ${total / len(ventas):.2f}")


# ------------------------------------------------------------
# CREACIÓN DEL PARSER PRINCIPAL
# ------------------------------------------------------------

parser = argparse.ArgumentParser(
    description="Sistema CLI para análisis de ventas."
)


# ------------------------------------------------------------
# SUBCOMANDOS
# ------------------------------------------------------------

subparsers = parser.add_subparsers(
    dest="comando",
    required=True
)


# ------------------------------------------------------------
# SUBCOMANDO: AGREGAR
# ------------------------------------------------------------

parser_agregar = subparsers.add_parser(
    "agregar",
    help="Registrar una nueva venta"
)

parser_agregar.add_argument(
    "producto",
    help="Nombre del producto"
)

parser_agregar.add_argument(
    "precio",
    type=float,
    help="Precio unitario"
)

parser_agregar.add_argument(
    "cantidad",
    type=cantidad_positiva,
    help="Cantidad vendida"
)

parser_agregar.set_defaults(
    funcion=agregar_venta
)


# ------------------------------------------------------------
# SUBCOMANDO: LISTAR
# ------------------------------------------------------------

parser_listar = subparsers.add_parser(
    "listar",
    help="Mostrar las ventas registradas"
)

parser_listar.set_defaults(
    funcion=listar_ventas
)


# ------------------------------------------------------------
# SUBCOMANDO: RESUMEN
# ------------------------------------------------------------

parser_resumen = subparsers.add_parser(
    "resumen",
    help="Mostrar un resumen de las ventas"
)

parser_resumen.set_defaults(
    funcion=mostrar_resumen
)


# ------------------------------------------------------------
# PROCESAR ARGUMENTOS
# ------------------------------------------------------------

args = parser.parse_args()


# ------------------------------------------------------------
# EJECUTAR EL COMANDO CORRESPONDIENTE
# ------------------------------------------------------------

args.funcion(args)


# ============================================================
# FIN DE LA CLASE
# ============================================================


"""
============================================================
RESUMEN CONCEPTUAL
============================================================

Durante esta clase vimos:

1. ¿Qué es una CLI?
   Una interfaz que permite interactuar con un programa
   mediante comandos escritos en la terminal.

2. sys.argv
   Permite acceder directamente a los argumentos recibidos.

3. argparse
   Permite construir CLIs de forma estructurada.

4. Argumentos posicionales

       python programa.py Juan

5. Argumentos opcionales

       python programa.py Juan --edad 25

6. type

       type=int
       type=float

7. Valores por defecto

       default=1

8. Booleanos

       action="store_true"

9. Opciones cortas y largas

       -v
       --verbose

10. choices

       choices=["resumen", "detalle"]

11. required

       required=True

12. Validación personalizada

       argparse.ArgumentTypeError

13. Subcomandos

       programa agregar
       programa listar
       programa resumen


============================================================
IDEA CLAVE PARA LOS ALUMNOS
============================================================

Una CLI no es simplemente "un programa que corre en la
terminal".

Es una interfaz.

El usuario debe poder entender:

- qué hace el programa
- qué información necesita
- qué opciones existen
- qué comandos puede ejecutar
- qué valores son válidos
- cómo solicitar ayuda

argparse nos permite construir esa interfaz de forma
profesional.


============================================================
EJEMPLOS FINALES
============================================================

Consultar ayuda:

    python ventas.py --help


Agregar una venta:

    python ventas.py agregar Notebook 800000 2


Listar ventas:

    python ventas.py listar


Obtener resumen:

    python ventas.py resumen


Consultar ayuda de un comando:

    python ventas.py agregar --help
"""
