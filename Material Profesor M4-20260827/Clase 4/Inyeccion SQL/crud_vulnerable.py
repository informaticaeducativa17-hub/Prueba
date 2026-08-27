import sqlite3


# ============================================================
# CONEXIÓN
# ============================================================

def conectar():
    return sqlite3.connect("empleados.db")


# ============================================================
# CREAR TABLA
# ============================================================

def crear_tabla():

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

    conexion.commit()
    conexion.close()


# ============================================================
# CREATE - CREAR EMPLEADO
# ============================================================

def crear_empleado():

    print("\n--- CREAR EMPLEADO ---")

    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    departamento = input("Departamento: ")
    salario = float(input("Salario: "))

    conexion = conectar()
    cursor = conexion.cursor()

    # ⚠️ VULNERABLE
    #
    # Los datos del usuario se concatenan directamente
    # dentro de la consulta SQL.

    sql = f"""
        INSERT INTO empleados
        (nombre, edad, departamento, salario)
        VALUES (
            '{nombre}',
            {edad},
            '{departamento}',
            {salario}
        )
    """

    print("\nSQL generado:")
    print(sql)

    cursor.execute(sql)

    conexion.commit()
    conexion.close()

    print("\nEmpleado creado correctamente.")


# ============================================================
# READ - LISTAR EMPLEADOS
# ============================================================

def listar_empleados():

    conexion = conectar()
    cursor = conexion.cursor()

    # SELECT no recibe datos del usuario,
    # por lo que esta consulta no tiene el problema
    # de concatenación de entradas externas.

    cursor.execute("""
        SELECT id, nombre, edad, departamento, salario
        FROM empleados
    """)

    empleados = cursor.fetchall()

    conexion.close()

    print("\n--- LISTA DE EMPLEADOS ---")

    if not empleados:
        print("No hay empleados registrados.")
        return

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

    print("\n--- BUSCAR EMPLEADO ---")

    nombre = input("Ingrese el nombre a buscar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    # ⚠️ VULNERABLE
    #
    # El dato ingresado por el usuario se concatena
    # directamente en la consulta.

    sql = f"""
        SELECT id, nombre, edad, departamento, salario
        FROM empleados
        WHERE nombre = '{nombre}'
    """

    print("\nSQL generado:")
    print(sql)

    cursor.execute(sql)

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

    print("\n--- ACTUALIZAR EMPLEADO ---")

    id_empleado = input("ID del empleado: ")

    nombre = input("Nuevo nombre: ")
    edad = input("Nueva edad: ")
    departamento = input("Nuevo departamento: ")
    salario = input("Nuevo salario: ")

    conexion = conectar()
    cursor = conexion.cursor()

    # ⚠️ VULNERABLE
    #
    # Todos los datos son incorporados directamente
    # a la consulta SQL.

    sql = f"""
        UPDATE empleados
        SET nombre = '{nombre}',
            edad = {edad},
            departamento = '{departamento}',
            salario = {salario}
        WHERE id = {id_empleado}
    """

    print("\nSQL generado:")
    print(sql)

    cursor.execute(sql)

    conexion.commit()

    if cursor.rowcount == 0:
        print("\nNo existe un empleado con ese ID.")
    else:
        print("\nEmpleado actualizado correctamente.")

    conexion.close()


# ============================================================
# DELETE - ELIMINAR EMPLEADO
# ============================================================

def eliminar_empleado():

    print("\n--- ELIMINAR EMPLEADO ---")

    id_empleado = input("ID del empleado a eliminar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    # ⚠️ VULNERABLE
    #
    # El ID se concatena directamente en el SQL.

    sql = f"""
        DELETE FROM empleados
        WHERE id = {id_empleado}
    """

    print("\nSQL generado:")
    print(sql)

    cursor.execute(sql)

    conexion.commit()

    if cursor.rowcount == 0:
        print("\nNo existe un empleado con ese ID.")
    else:
        print("\nEmpleado eliminado correctamente.")

    conexion.close()


# ============================================================
# MENÚ
# ============================================================

def menu():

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

        if opcion == "1":

            crear_empleado()

        elif opcion == "2":

            listar_empleados()

        elif opcion == "3":

            buscar_empleado()

        elif opcion == "4":

            actualizar_empleado()

        elif opcion == "5":

            eliminar_empleado()

        elif opcion == "6":

            print("\nPrograma finalizado.")
            break

        else:

            print("\nOpción inválida.")


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================

crear_tabla()

menu()