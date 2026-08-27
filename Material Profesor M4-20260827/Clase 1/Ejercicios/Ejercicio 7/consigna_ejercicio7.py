"""
============================================================
TRABAJO PRÁCTICO
Tema: Funciones y Archivos
============================================================

OBJETIVO

Desarrollar un programa que permita registrar las notas de
los alumnos de una materia utilizando un archivo de texto.

El programa deberá utilizar:

- Funciones
- Menú de opciones
- Archivos de texto (.txt)
- Lectura y escritura de archivos
- Ciclos
- Condicionales

============================================================
CONSIGNA
============================================================

Desarrollar un programa que administre un archivo llamado:

    alumnos.txt

Cada línea del archivo deberá tener el siguiente formato:

Nombre;Nota

Ejemplo:

Juan Pérez;8
María Gómez;10
Carlos López;6

============================================================
MENÚ
============================================================

El programa deberá mostrar el siguiente menú hasta que el
usuario seleccione la opción "Salir".

================= MENÚ =================

1. Registrar alumno
2. Mostrar todos los alumnos
3. Buscar alumno
4. Salir

Seleccione una opción:

============================================================
OPCIÓN 1 - REGISTRAR ALUMNO
============================================================

Solicitar:

- Nombre del alumno
- Nota (entre 0 y 10)

Guardar los datos en el archivo alumnos.txt.

Cada nuevo alumno deberá agregarse al final del archivo.

============================================================
OPCIÓN 2 - MOSTRAR TODOS LOS ALUMNOS
============================================================

Leer el archivo y mostrar todos los registros con el
siguiente formato:

Alumno: Juan Pérez - Nota: 8
Alumno: María Gómez - Nota: 10
Alumno: Carlos López - Nota: 6

Si el archivo no existe o está vacío, informar al usuario.

============================================================
OPCIÓN 3 - BUSCAR ALUMNO
============================================================

Solicitar el nombre de un alumno.

Buscar en el archivo y mostrar su nota.

La búsqueda NO debe distinguir entre mayúsculas y
minúsculas.

Ejemplo:

Ingrese el nombre:
juan

Resultado:

Alumno encontrado
Nombre: Juan Pérez
Nota: 8

Si el alumno no existe, informar al usuario.

============================================================
OPCIÓN 4 - SALIR
============================================================

Finalizar el programa mostrando un mensaje de despedida.

============================================================
REQUISITOS
============================================================

El programa deberá estar dividido en funciones.

Como mínimo deberán implementarse las siguientes:

- mostrar_menu()
- registrar_alumno()
- mostrar_alumnos()
- buscar_alumno()
- main()

El código principal únicamente deberá llamar a la función
main().

============================================================
IMPORTANTE
============================================================

- Utilizar la sentencia with para trabajar con archivos.
- Utilizar los modos de apertura adecuados.
- No repetir código.
- El menú deberá ejecutarse hasta que el usuario seleccione
  la opción Salir.

============================================================
"""