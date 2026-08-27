"""
============================================================
AUTOMATIZACIÓN DE ARCHIVOS CON CLI + ARGPARSE
============================================================

OBJETIVO

Crear una aplicación de consola que organice automáticamente
los archivos de una carpeta según su extensión.

Ejemplo:

    carpeta/
    ├── foto.jpg
    ├── informe.pdf
    ├── datos.csv
    ├── video.mp4
    └── presentacion.pptx

Después de ejecutar:

    python organizar.py carpeta

obtendremos:

    carpeta/
    ├── imagenes/
    │   └── foto.jpg
    ├── documentos/
    │   └── informe.pdf
    ├── datos/
    │   └── datos.csv
    ├── videos/
    │   └── video.mp4
    └── presentaciones/
        └── presentacion.pptx


CONCEPTOS QUE VAMOS A UTILIZAR

- CLI
- argparse
- pathlib
- funciones
- condicionales
- diccionarios
- archivos y carpetas
- automatización
- validación
- dry-run


============================================================
1. IMPORTAMOS LAS LIBRERÍAS
============================================================
"""

import argparse
from pathlib import Path
import shutil


"""
------------------------------------------------------------
¿Por qué utilizamos pathlib?

Path permite trabajar con archivos y carpetas de una forma
más sencilla y portable que manipular strings.

Por ejemplo:

    Path("documentos")

representa una ruta.

También podemos hacer:

    carpeta.exists()

    carpeta.is_dir()

    archivo.suffix

    archivo.name


------------------------------------------------------------
¿Por qué utilizamos shutil?

shutil contiene funciones para trabajar con archivos.

En nuestro caso utilizaremos:

    shutil.move()

para mover archivos.
"""


# ============================================================
# 2. DEFINIMOS LAS CATEGORÍAS
# ============================================================

"""
Vamos a definir qué extensiones pertenecen a cada categoría.

Por ejemplo:

.jpg -> imagenes
.png -> imagenes
.gif -> imagenes

.pdf -> documentos
.docx -> documentos
.txt -> documentos

.csv -> datos
.xlsx -> datos
.json -> datos

.mp4 -> videos
.avi -> videos

.pptx -> presentaciones
.ppt -> presentaciones
"""

CATEGORIAS = {

    "imagenes": [
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".webp"
    ],

    "documentos": [
        ".pdf",
        ".doc",
        ".docx",
        ".txt"
    ],

    "datos": [
        ".csv",
        ".xlsx",
        ".json"
    ],

    "videos": [
        ".mp4",
        ".avi",
        ".mkv",
        ".mov"
    ],

    "presentaciones": [
        ".ppt",
        ".pptx"
    ]

}


# ============================================================
# 3. FUNCIÓN PARA DETERMINAR LA CATEGORÍA
# ============================================================

def obtener_categoria(extension):
    """
    Recibe una extensión y devuelve la categoría
    correspondiente.

    Ejemplo:

        obtener_categoria(".jpg")

    devuelve:

        "imagenes"
    """

    extension = extension.lower()

    for categoria, extensiones in CATEGORIAS.items():

        if extension in extensiones:
            return categoria

    return "otros"


# ============================================================
# 4. FUNCIÓN PRINCIPAL DE AUTOMATIZACIÓN
# ============================================================

def organizar_archivos(carpeta, dry_run=False):
    """
    Organiza los archivos de una carpeta.

    Parámetros:

        carpeta:
            carpeta que queremos organizar.

        dry_run:
            si es True, solamente muestra qué haría
            el programa, pero no mueve archivos.
    """

    print()
    print("========================================")
    print("       ORGANIZADOR AUTOMÁTICO")
    print("========================================")
    print()

    # --------------------------------------------------------
    # Obtenemos todos los elementos de la carpeta
    # --------------------------------------------------------

    archivos = list(carpeta.iterdir())

    # Contador de archivos procesados

    cantidad = 0

    # --------------------------------------------------------
    # Recorremos los elementos
    # --------------------------------------------------------

    for archivo in archivos:

        # Si no es un archivo, lo ignoramos.
        #
        # Por ejemplo, si ya existe una carpeta:
        #
        # imagenes/
        #
        # no queremos intentar moverla.

        if not archivo.is_file():
            continue

        # ----------------------------------------------------
        # Obtenemos la extensión
        # ----------------------------------------------------

        extension = archivo.suffix

        # ----------------------------------------------------
        # Determinamos la categoría
        # ----------------------------------------------------

        categoria = obtener_categoria(extension)

        # ----------------------------------------------------
        # Creamos la carpeta destino
        # ----------------------------------------------------

        carpeta_destino = carpeta / categoria

        # ----------------------------------------------------
        # Ruta final del archivo
        # ----------------------------------------------------

        destino = carpeta_destino / archivo.name

        # ----------------------------------------------------
        # DRY RUN
        # ----------------------------------------------------

        if dry_run:

            print(
                f"[SIMULACIÓN] "
                f"{archivo.name} -> "
                f"{categoria}/"
            )

        else:

            # Creamos la carpeta si no existe.

            carpeta_destino.mkdir(
                exist_ok=True
            )

            # Movemos el archivo.

            shutil.move(
                str(archivo),
                str(destino)
            )

            print(
                f"[OK] "
                f"{archivo.name} -> "
                f"{categoria}/"
            )

        cantidad += 1

    # ========================================================
    # RESULTADO FINAL
    # ========================================================

    print()
    print("----------------------------------------")

    if dry_run:

        print(
            f"Se encontraron {cantidad} archivos."
        )

        print(
            "No se realizaron cambios "
            "(modo simulación)."
        )

    else:

        print(
            f"Se organizaron {cantidad} archivos."
        )

    print("----------------------------------------")


# ============================================================
# 5. ARGUMENTOS CLI
# ============================================================

"""
Ahora vamos a convertir nuestro programa en una aplicación
CLI.

Queremos poder ejecutar:

    python organizar.py carpeta


También queremos permitir:

    python organizar.py carpeta --dry-run


Y:

    python organizar.py --help
"""


parser = argparse.ArgumentParser(

    description=(
        "Organiza automáticamente los archivos "
        "de una carpeta según su extensión."
    )

)


# ============================================================
# 6. ARGUMENTO: CARPETA
# ============================================================

"""
La carpeta será un argumento obligatorio.

Ejemplo:

    python organizar.py descargas

Como queremos trabajar con rutas, podemos utilizar:

    type=Path

De esta manera argparse convierte automáticamente el texto
recibido en un objeto Path.
"""

parser.add_argument(

    "carpeta",

    type=Path,

    help="Carpeta que se desea organizar"

)


# ============================================================
# 7. ARGUMENTO: --DRY-RUN
# ============================================================

"""
Este argumento es opcional.

Si el usuario escribe:

    --dry-run

el programa NO realizará cambios.

Solamente mostrará qué archivos movería.

Esto es muy útil en automatización.

Antes de ejecutar una operación que modifica archivos,
podemos probarla primero.

action="store_true" le indica a argparse que ese argumento 
funciona como una bandera booleana.
Significa:
    Si el usuario no escribe --dry-run → args.dry_run vale False.
    Si el usuario escribe --dry-run → args.dry_run vale True.
"""

parser.add_argument(

    "--dry-run",

    action="store_true",

    help=(
        "Simula la operación sin mover archivos."
    )

)


# ============================================================
# 8. PROCESAMOS LOS ARGUMENTOS
# ============================================================

args = parser.parse_args()


# ============================================================
# 9. VALIDAMOS LA CARPETA
# ============================================================

"""
Antes de intentar organizar los archivos tenemos que verificar
que la ruta proporcionada exista y sea realmente una carpeta.
"""

if not args.carpeta.exists():

    parser.error(
        f"La carpeta '{args.carpeta}' no existe."
    )


if not args.carpeta.is_dir():

    parser.error(
        f"'{args.carpeta}' no es una carpeta."
    )


# ============================================================
# 10. EJECUTAMOS LA AUTOMATIZACIÓN
# ============================================================

organizar_archivos(

    carpeta=args.carpeta,

    dry_run=args.dry_run

)


"""
============================================================
EJEMPLOS DE USO
============================================================


1. CONSULTAR AYUDA

    python organizar.py --help


------------------------------------------------------------

2. ORGANIZAR UNA CARPETA

    python organizar.py descargas


------------------------------------------------------------

3. UTILIZAR UNA RUTA ABSOLUTA

    python organizar.py "C:/Users/Martin/Downloads"


En Linux/macOS:

    python organizar.py "/home/martin/Downloads"


------------------------------------------------------------

4. SIMULAR LA OPERACIÓN

    python organizar.py descargas --dry-run


El programa podría mostrar:

    [SIMULACIÓN] foto.jpg -> imagenes/
    [SIMULACIÓN] informe.pdf -> documentos/
    [SIMULACIÓN] datos.csv -> datos/
    [SIMULACIÓN] video.mp4 -> videos/

    Se encontraron 4 archivos.
    No se realizaron cambios (modo simulación).


------------------------------------------------------------

5. EJECUTAR REALMENTE

    python organizar.py descargas


Ahora sí se moverán los archivos.


============================================================
¿QUÉ ESTÁ PASANDO?

La arquitectura del programa es:

    TERMINAL
       |
       v
    argparse
       |
       v
    argumentos
       |
       v
    validación
       |
       v
    función organizar_archivos()
       |
       v
    pathlib + shutil
       |
       v
    ARCHIVOS


============================================================
EJEMPLO REAL DE AUTOMATIZACIÓN
============================================================

Supongamos que una empresa descarga diariamente archivos
de diferentes sistemas.

Antes:

    reportes/
    ├── ventas.csv
    ├── clientes.xlsx
    ├── logo.png
    ├── informe.pdf
    ├── video.mp4
    └── datos.json


Un empleado podría pasar varios minutos organizando
manualmente estos archivos.

Nuestro programa permite hacer:

    python organizar.py reportes


Y automáticamente:

    reportes/
    ├── datos/
    │   ├── ventas.csv
    │   ├── clientes.xlsx
    │   └── datos.json
    │
    ├── imagenes/
    │   └── logo.png
    │
    ├── documentos/
    │   └── informe.pdf
    │
    └── videos/
        └── video.mp4


Esto es automatización:

    Una tarea repetitiva
           +
    reglas definidas
           +
    un programa
           =
    proceso automatizado


============================================================
CONCEPTOS IMPORTANTES PARA LOS ALUMNOS
============================================================

CLI

Una interfaz para interactuar con un programa mediante
comandos escritos en la terminal.


ARGPARSE

Biblioteca estándar de Python para construir interfaces
de línea de comandos.


PATHLIB

Permite trabajar con rutas, archivos y directorios.


SHUTIL

Proporciona operaciones de alto nivel sobre archivos y
directorios.


DRY-RUN

Modo de simulación.

El programa muestra qué haría, pero no modifica los datos.


AUTOMATIZACIÓN

Consiste en utilizar un programa para ejecutar
automáticamente tareas que anteriormente requerían
intervención manual.


============================================================
IDEA CENTRAL
============================================================

La combinación:

    CLI
    +
    argparse
    +
    pathlib
    +
    funciones
    +
    lógica de negocio
    +
    automatización

permite transformar un script sencillo en una herramienta
que puede ser utilizada desde la terminal.

Este mismo patrón aparece en muchas herramientas
profesionales de desarrollo y administración de sistemas.
"""
