"""
============================================================
CRUD DE EMPLEADOS CON PYTHON + SQLITE
============================================================

INTRODUCCIÓN
============================================================

Hoy vamos a ver cómo "darle memoria" a nuestras aplicaciones.

Cuando trabajamos solamente con variables de Python, los datos
se encuentran en la memoria del programa.

Por ejemplo:

    nombre = "Ana"
    edad = 25

Si cerramos el programa, esos datos desaparecen.

Una BASE DE DATOS permite almacenar información de forma
PERSISTENTE.

PERSISTENCIA significa que los datos continúan existiendo
aunque el programa que los creó termine.


Sin persistencia:

    Ejecutamos programa
           |
           v
    Creamos datos
           |
           v
    Cerramos programa
           |
           v
    Los datos desaparecen


Con persistencia:

    Ejecutamos programa
           |
           v
    Creamos datos
           |
           v
    Guardamos en la base de datos
           |
           v
    Cerramos programa
           |
           v
    Ejecutamos nuevamente
           |
           v
    Los datos siguen existiendo


En este ejemplo utilizaremos SQLITE.

SQLite permite almacenar una base de datos completa en
un archivo, por ejemplo:

    empleados.db


============================================================
ARCHIVOS VS. BASES DE DATOS
============================================================

Una aplicación puede guardar información de diferentes formas.

Por ejemplo:

    archivos TXT
    archivos CSV
    archivos JSON
    bases de datos


ARCHIVOS

Los archivos son una alternativa sencilla para almacenar
información.

Por ejemplo:

    empleados.csv

        id,nombre,edad,departamento
        1,Ana,25,Ventas
        2,Juan,32,IT


Los archivos son muy útiles para:

    - Intercambiar datos.
    - Guardar configuraciones.
    - Exportar información.
    - Trabajar con datasets pequeños.


BASES DE DATOS

Una base de datos está diseñada específicamente para
almacenar y gestionar datos.

Además de almacenar información, permite:

    - Consultar datos mediante SQL.
    - Modificar registros.
    - Eliminar registros.
    - Aplicar restricciones.
    - Mantener integridad de los datos.
    - Trabajar con grandes cantidades de información.
    - Relacionar diferentes conjuntos de datos.


La diferencia fundamental es:

    ARCHIVO
        Principalmente almacena información.

    BASE DE DATOS
        Almacena Y proporciona mecanismos para
        gestionar y consultar esa información.


No significa que una opción sea siempre mejor que la otra.

Por ejemplo:

    CSV
        Puede ser excelente para intercambiar un dataset.

    BASE DE DATOS
        Puede ser más apropiada para una aplicación que
        necesita consultar y modificar datos constantemente.


En este ejercicio utilizaremos SQLite porque nos permite
trabajar con una base de datos real sin necesidad de
instalar ni administrar un servidor.


============================================================
¿QUÉ ES CRUD?
============================================================

CRUD es un acrónimo formado por cuatro operaciones básicas:

    C - Create  -> Crear
    R - Read    -> Leer / Consultar
    U - Update  -> Actualizar / Modificar
    D - Delete  -> Eliminar


CRUD describe QUÉ operaciones queremos realizar sobre los datos.

No es un lenguaje de programación.

No es una biblioteca de Python.

No es una base de datos.

Es un CONCEPTO utilizado para describir las operaciones
fundamentales de gestión de datos.


============================================================
EJEMPLO DE CRUD EN LA VIDA REAL
============================================================

Pensemos en una aplicación de empleados.

CREATE
    Registrar un nuevo empleado.

READ
    Consultar los empleados registrados.

UPDATE
    Modificar los datos de un empleado.

DELETE
    Eliminar un empleado.


También podemos encontrar CRUD en aplicaciones cotidianas.

RED SOCIAL

    CREATE
        Crear una publicación.

    READ
        Ver una publicación.

    UPDATE
        Editar una publicación.

    DELETE
        Eliminar una publicación.

        
TIENDA ONLINE

    CREATE
        Registrar un producto.

    READ
        Consultar productos.

    UPDATE
        Modificar el precio de un producto.

    DELETE
        Eliminar un producto.


SISTEMA DE USUARIOS

    CREATE
        Registrar un usuario.

    READ
        Consultar usuarios.

    UPDATE
        Modificar datos del usuario.

    DELETE
        Eliminar una cuenta.


Por eso CRUD aparece constantemente en el desarrollo
de aplicaciones.


============================================================
CRUD ES INDEPENDIENTE DEL LENGUAJE
============================================================

El concepto CRUD no pertenece exclusivamente a Python.

Podemos implementar operaciones CRUD utilizando:

    Python
    Java
    JavaScript
    C#
    PHP
    etc.


También podemos trabajar con diferentes tecnologías
de almacenamiento:

    SQLite
    PostgreSQL
    MySQL
    SQL Server
    MongoDB
    etc.


Lo importante es el concepto:

    CREAR
    LEER
    ACTUALIZAR
    ELIMINAR


En este ejercicio utilizaremos:

    Python
        +
    SQLite


============================================================
CRUD Y SQL
============================================================

Cuando trabajamos con bases de datos relacionales,
las operaciones CRUD se relacionan directamente con
las principales instrucciones SQL.


    CRUD          SQL
    -------------------------
    CREATE        INSERT
    READ          SELECT
    UPDATE        UPDATE
    DELETE        DELETE


Por ejemplo:


    CREATE
        |
        v
    INSERT INTO empleados ...


    READ
        |
        v
    SELECT ... FROM empleados


    UPDATE
        |
        v
    UPDATE empleados SET ...


    DELETE
        |
        v
    DELETE FROM empleados ...


Es importante entender que:

    CRUD describe la OPERACIÓN.

    SQL expresa esa operación para la BASE DE DATOS.


Por ejemplo:

    "Quiero crear un empleado"

            |
            v

        CREATE

            |
            v

        INSERT

            |
            v

        SQLite


============================================================
FLUJO DE NUESTRA APLICACIÓN
============================================================

Nuestro programa tendrá aproximadamente este flujo:


                    USUARIO
                       |
                       v
                     MENÚ
                       |
                       v
                FUNCIÓN PYTHON
                       |
                       v
                      SQL
                       |
                       v
                    SQLITE
                       |
                       v
                 empleados.db


Por ejemplo, cuando el usuario selecciona:

    1. Crear empleado


el flujo será:


    Usuario
       |
       v
    menu()
       |
       v
    crear_empleado()
       |
       v
    INSERT
       |
       v
    SQLite
       |
       v
    empleados.db


============================================================
CRUD Y LAS FUNCIONES DE PYTHON
============================================================

En nuestro programa cada operación CRUD estará representada
por una función independiente.


    CREATE
        |
        v
    crear_empleado()


    READ
        |
        +----> listar_empleados()
        |
        +----> buscar_empleado()


    UPDATE
        |
        v
    actualizar_empleado()


    DELETE
        |
        v
    eliminar_empleado()


Separar las operaciones en funciones permite organizar mejor
el programa y facilita su mantenimiento.


============================================================
PERSISTENCIA Y CRUD
============================================================

CRUD también puede entenderse como un ciclo básico de
gestión de los datos.


                CREATE
                   |
                   v
                REGISTRO
                   |
                   v
                 READ
                   |
                   v
                UPDATE
                   |
                   v
                 READ
                   |
                   v
                DELETE
                   |
                   v
              ELIMINADO


Por ejemplo, un empleado puede:

    1. Ser registrado.
    2. Ser consultado.
    3. Ser modificado.
    4. Volver a ser consultado.
    5. Finalmente ser eliminado.


La base de datos permite que este ciclo sea persistente.


============================================================
SQLITE
============================================================

SQLite es un sistema de gestión de bases de datos relacionales.

Una de sus principales características es que no necesita
un servidor independiente.

La base de datos se almacena directamente en un archivo.


En nuestro caso:

    empleados.db


Python incluye el módulo sqlite3 para trabajar con SQLite:

    import sqlite3


Por lo tanto, no necesitamos instalar una biblioteca externa
para realizar este ejercicio.


============================================================
TABLA EMPLEADOS
============================================================

Nuestra base de datos tendrá una tabla llamada:

    empleados


La tabla tendrá las siguientes columnas:

    id
    nombre
    edad
    departamento
    salario


Conceptualmente:


    empleados
    ------------------------------------------------------
    id | nombre | edad | departamento | salario
    ------------------------------------------------------
     1 | Ana    | 25   | Ventas      | 700000
     2 | Juan   | 32   | IT          | 900000
     3 | Laura  | 28   | RRHH        | 800000


Cada fila representa un empleado.

Cada columna representa un atributo del empleado.


============================================================
PRIMARY KEY
============================================================

Utilizaremos:

    id INTEGER PRIMARY KEY AUTOINCREMENT


PRIMARY KEY significa que el campo identifica de manera
única cada registro.

Por ejemplo:


    1 -> Ana
    2 -> Juan
    3 -> Laura


No deberíamos tener dos empleados con el mismo ID.


AUTOINCREMENT permite que SQLite genere automáticamente
el siguiente identificador.


Por eso, cuando hacemos un INSERT no necesitamos indicar
manualmente el ID.


============================================================
CONEXIÓN
============================================================

Para trabajar con SQLite primero debemos conectarnos
a la base de datos.


    sqlite3.connect("empleados.db")


Si el archivo empleados.db no existe, SQLite lo crea
automáticamente.


============================================================
CURSOR
============================================================

El cursor permite ejecutar instrucciones SQL.


    cursor = conexion.cursor()


Después podemos ejecutar una consulta:


    cursor.execute("SELECT ...")


Podemos pensar en el cursor como el objeto que utilizamos
para enviar instrucciones a la base de datos y obtener
sus resultados.


============================================================
EXECUTE()
============================================================

execute() ejecuta una instrucción SQL.


    cursor.execute("SELECT * FROM empleados")


También podemos utilizarlo con INSERT:

"""
    # cursor.execute("""
    #     INSERT INTO empleados (...)
    #     VALUES (...)
    # """)

"""
============================================================
COMMIT()
============================================================

commit() confirma los cambios realizados en la base de datos.


    conexion.commit()


Es especialmente importante después de:

    INSERT
    UPDATE
    DELETE


Por ejemplo:
"""

    # cursor.execute("""
    #     INSERT INTO empleados (...)
    #     VALUES (...)
    # """)

    # conexion.commit()

"""
El INSERT realiza la operación y commit() confirma
los cambios.


============================================================
FETCHALL()
============================================================

fetchall() obtiene todos los registros devueltos por
un SELECT.


    empleados = cursor.fetchall()


Por ejemplo, el resultado puede ser:


    [
        (1, "Ana", 25, "Ventas", 700000),
        (2, "Juan", 32, "IT", 900000)
    ]


Cada tupla representa un registro de la tabla.


============================================================
PARÁMETROS ?
============================================================

Cuando una consulta necesita datos proporcionados por
el usuario, debemos utilizar consultas parametrizadas.


INCORRECTO:
"""

    # sql = f"""
    #     SELECT *
    #     FROM empleados
    #     WHERE nombre = '{nombre}'
    # """

"""
Estamos mezclando los datos del usuario con el código SQL.


CORRECTO:


    cursor.execute(
        "SELECT * FROM empleados WHERE nombre = ?",
        (nombre,)
    )


El signo ? funciona como un MARCADOR DE POSICIÓN.


Por ejemplo:


    SELECT *
    FROM empleados
    WHERE nombre = ?


El valor se envía separado:


    (nombre,)


SQLite se encarga de colocar el valor en el parámetro.


Esto ayuda a:

    - Evitar SQL Injection.
    - Separar el código SQL de los datos.
    - Manejar correctamente los valores.


REGLA PRÁCTICA:

    No concatenar directamente datos del usuario
    dentro de una consulta SQL.

    Utilizar parámetros.


============================================================
WHERE
============================================================

WHERE determina qué registros serán afectados por
una operación.


Por ejemplo:


    DELETE FROM empleados
    WHERE id = ?


Solamente se eliminará el empleado cuyo ID coincida.


Sin WHERE:


    DELETE FROM empleados;


se eliminarían TODOS los registros.


Lo mismo ocurre con UPDATE.


Correcto:


    UPDATE empleados
    SET salario = 1000000
    WHERE id = ?


Sin WHERE:


    UPDATE empleados
    SET salario = 1000000


se modificaría el salario de TODOS los empleados.


Por eso debemos prestar especial atención al WHERE
cuando utilizamos UPDATE y DELETE.


============================================================
ROWCOUNT
============================================================

cursor.rowcount indica cuántos registros fueron afectados
por una operación.


Por ejemplo:


    DELETE FROM empleados
    WHERE id = 100


Si el empleado 100 no existe:


    cursor.rowcount == 0


Esto nos permite informar al usuario:


    "No existe un empleado con ese ID."


Si rowcount es mayor que cero, sabemos que la operación
afectó uno o más registros.


============================================================
OBJETIVO DE LA ACTIVIDAD
============================================================

Vamos a construir una aplicación para administrar empleados.

La aplicación permitirá:


    1. Crear empleados.
    2. Listar empleados.
    3. Buscar empleados.
    4. Actualizar empleados.
    5. Eliminar empleados.


Al finalizar tendremos una aplicación Python que:

    - Utiliza SQLite.
    - Almacena datos de forma persistente.
    - Ejecuta consultas SQL.
    - Implementa operaciones CRUD.
    - Utiliza funciones para separar responsabilidades.


La idea fundamental es:


    PYTHON
       +
    SQL
       +
    SQLITE
       +
    CRUD
       =
    APLICACIÓN CON DATOS PERSISTENTES


============================================================
"""


import sqlite3


# ============================================================
# CONEXIÓN
# ============================================================

def conectar():
    """
    Crea una conexión con la base de datos SQLite.

    Si empleados.db no existe, SQLite crea el archivo.
    """

    return sqlite3.connect("empleados.db")


# ============================================================
# CREACIÓN DE LA TABLA
# ============================================================

def crear_tabla():
    """
    Crea la tabla empleados si todavía no existe.

    CREATE TABLE IF NOT EXISTS significa:

    "Crear la tabla solamente si todavía no existe".
    """

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS empleados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            edad INTEGER,
            departamento TEXT,
            salario REAL
        )
    """)

    # CREATE TABLE modifica la estructura de la base de datos,
    # por eso confirmamos la operación.
    conexion.commit()

    conexion.close()


# ============================================================
# CREATE - CREAR EMPLEADO
# ============================================================

def crear_empleado():
    """
    CREATE del CRUD.

    SQL utilizado:
        INSERT

    Permite agregar un nuevo empleado a la tabla.
    """

    print("\n--- CREAR EMPLEADO ---")

    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    departamento = input("Departamento: ")
    salario = float(input("Salario: "))

    conexion = conectar()
    cursor = conexion.cursor()

    # Los ? son marcadores de posición.
    #
    # Los valores se envían como segundo argumento de execute().
    #
    # Esto es preferible a construir el SQL concatenando
    # directamente los datos ingresados por el usuario.

    cursor.execute("""
        INSERT INTO empleados
        (nombre, edad, departamento, salario)
        VALUES (?, ?, ?, ?)
    """, (nombre, edad, departamento, salario))

    # Confirmamos el INSERT.
    conexion.commit()

    conexion.close()

    print("\nEmpleado creado correctamente.")


# ============================================================
# READ - LISTAR EMPLEADOS
# ============================================================

def listar_empleados():
    """
    READ del CRUD.

    SQL utilizado:
        SELECT

    Obtiene todos los empleados registrados.
    """

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, edad, departamento, salario
        FROM empleados
    """)

    # fetchall() obtiene todos los registros
    # devueltos por el SELECT.
    empleados = cursor.fetchall()

    conexion.close()

    print("\n--- LISTA DE EMPLEADOS ---")

    if not empleados:
        print("No hay empleados registrados.")
        return

    # Cada elemento de empleados representa un registro.
    #
    # Ejemplo:
    #
    # (1, "Ana", 25, "Ventas", 700000)

    for empleado in empleados:

        print(
            f"ID: {empleado[0]} | "
            f"Nombre: {empleado[1]} | "
            f"Edad: {empleado[2]} | "
            f"Departamento: {empleado[3]} | "
            f"Salario: ${empleado[4]:.2f}"
        )


# ============================================================
# READ - BUSCAR EMPLEADO
# ============================================================

def buscar_empleado():
    """
    READ del CRUD.

    También utilizamos SELECT para realizar búsquedas.

    En este caso buscamos empleados cuyo nombre contenga
    el texto introducido por el usuario.
    """

    print("\n--- BUSCAR EMPLEADO ---")

    nombre = input("Ingrese el nombre a buscar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    # LIKE permite realizar búsquedas por coincidencia de texto.
    #
    # Los % permiten que el texto pueda aparecer en cualquier
    # parte del nombre.
    #
    # Ejemplo:
    #
    # Si nombre = "ana"
    #
    # %ana%
    #
    # podría encontrar:
    #
    # Ana
    # Mariana
    # Anabela

    cursor.execute("""
        SELECT id, nombre, edad, departamento, salario
        FROM empleados
        WHERE nombre LIKE ?
    """, (f"%{nombre}%",))
    # WHERE nombre LIKE ?  --> WHERE nombre = ? (A diferencia de LIKE, el operador = busca coincidencias exactas)

    empleados = cursor.fetchall()

    conexion.close()

    if not empleados:
        print("\nNo se encontraron empleados.")
        return

    print("\n--- RESULTADOS ---")

    for empleado in empleados:

        print(
            f"ID: {empleado[0]} | "
            f"Nombre: {empleado[1]} | "
            f"Edad: {empleado[2]} | "
            f"Departamento: {empleado[3]} | "
            f"Salario: ${empleado[4]:.2f}"
        )


# ============================================================
# UPDATE - ACTUALIZAR EMPLEADO
# ============================================================

def actualizar_empleado():
    """
    UPDATE del CRUD.

    SQL utilizado:
        UPDATE

    Busca un empleado por su ID y modifica sus datos.
    """

    print("\n--- ACTUALIZAR EMPLEADO ---")

    id_empleado = int(
        input("Ingrese el ID del empleado: ")
    )

    nombre = input("Nuevo nombre: ")
    edad = int(input("Nueva edad: "))
    departamento = input("Nuevo departamento: ")
    salario = float(input("Nuevo salario: "))

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE empleados
        SET nombre = ?,
            edad = ?,
            departamento = ?,
            salario = ?
        WHERE id = ?
    """, (
        nombre,
        edad,
        departamento,
        salario,
        id_empleado
    ))

    # Confirmamos el UPDATE.
    conexion.commit()

    # rowcount indica cuántos registros fueron modificados.
    #
    # Si el ID no existe, será 0.

    if cursor.rowcount == 0:

        print("\nNo existe un empleado con ese ID.")

    else:

        print("\nEmpleado actualizado correctamente.")

    conexion.close()


# ============================================================
# DELETE - ELIMINAR EMPLEADO
# ============================================================

def eliminar_empleado():
    """
    DELETE del CRUD.

    SQL utilizado:
        DELETE

    Elimina un empleado utilizando su ID.
    """

    print("\n--- ELIMINAR EMPLEADO ---")

    id_empleado = int(
        input("Ingrese el ID del empleado: ")
    )

    conexion = conectar()
    cursor = conexion.cursor()

    # IMPORTANTE:
    #
    # El WHERE determina qué registro será eliminado.
    #
    # Sin WHERE:
    #
    # DELETE FROM empleados;
    #
    # se eliminarían TODOS los registros.

    cursor.execute("""
        DELETE FROM empleados
        WHERE id = ?
    """, (id_empleado,))

    # Confirmamos el DELETE.
    conexion.commit()

    if cursor.rowcount == 0:

        print("\nNo existe un empleado con ese ID.")

    else:

        print("\nEmpleado eliminado correctamente.")

    conexion.close()


# ============================================================
# MENÚ PRINCIPAL
# ============================================================

def menu():
    """
    Muestra el menú principal y permite al usuario
    seleccionar una operación CRUD.
    """

    while True:

        print("\n================================")
        print("       CRUD DE EMPLEADOS")
        print("================================")
        print("1. Crear empleado")
        print("2. Listar empleados")
        print("3. Buscar empleado")
        print("4. Actualizar empleado")
        print("5. Eliminar empleado")
        print("6. Salir")
        print("================================")

        opcion = input("Seleccione una opción: ")

        # CREATE
        if opcion == "1":

            crear_empleado()

        # READ
        elif opcion == "2":

            listar_empleados()

        # READ
        elif opcion == "3":

            buscar_empleado()

        # UPDATE
        elif opcion == "4":

            actualizar_empleado()

        # DELETE
        elif opcion == "5":

            eliminar_empleado()

        # SALIR
        elif opcion == "6":

            print("\nPrograma finalizado.")
            break

        else:

            print("\nOpción inválida.")


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================

# Primero creamos la tabla.
#
# IF NOT EXISTS evita que se produzca un error si la tabla
# ya existe.

crear_tabla()


# Después iniciamos el menú principal.

menu()