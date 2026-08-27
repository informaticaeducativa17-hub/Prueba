"""
================================================================
CRUD DE EMPLEADOS CON PYTHON + SQLALCHEMY + SQLITE
================================================================

En este ejemplo vamos a construir una aplicación CRUD para
administrar empleados.

Utilizaremos:

    Python
        +
    SQLAlchemy
        +
    SQLite


CRUD significa:

    C - Create  -> Crear
    R - Read    -> Leer / Consultar
    U - Update  -> Actualizar
    D - Delete  -> Eliminar


La principal diferencia con trabajar directamente con
sqlite3 es que aquí utilizaremos SQLAlchemy ORM.

ORM significa:

    Object-Relational Mapping

    Mapeo Objeto-Relacional


El ORM permite trabajar con objetos Python que representan
registros de una base de datos.

Por ejemplo:

    Objeto Python
          |
          v
      Empleado
          |
          v
    Registro de la tabla
          |
          v
      empleados


La idea principal es que nosotros trabajaremos con objetos
Python y SQLAlchemy se encargará de comunicarse con la
base de datos.


================================================================
INSTALACIÓN
================================================================

SQLAlchemy no viene incluido con Python.

Para instalarlo debemos ejecutar:

    pip install sqlalchemy


Si estamos utilizando Google Colab:

    !pip install sqlalchemy


SQLite, en cambio, no necesita instalarse porque Python
ya incluye soporte para SQLite.


================================================================
"""


# ============================================================
# IMPORTACIONES
# ============================================================

# create_engine permite crear la conexión con la base de datos.

from sqlalchemy import create_engine


# declarative_base permite crear la clase base a partir
# de la cual construiremos nuestros modelos ORM.
#
# sessionmaker permite crear sesiones para trabajar
# con la base de datos.

from sqlalchemy.orm import declarative_base, sessionmaker


# Estos objetos representan los tipos de datos de las
# columnas de nuestra tabla.

from sqlalchemy import Column, Integer, String, Float


# ============================================================
# CONEXIÓN
# ============================================================

# Creamos un ENGINE.
#
# El engine es el componente que permite a SQLAlchemy
# comunicarse con la base de datos.
#
# En este caso utilizaremos SQLite.
#
# "sqlite:///empleados.db"
#
# significa:
#
#     Motor: SQLite
#     Base de datos: empleados.db
#
#
# Si empleados.db no existe, SQLite creará el archivo.

engine = create_engine(
    "sqlite:///empleados.db"
)


# ============================================================
# BASE
# ============================================================

# Esta clase base será utilizada por nuestros modelos ORM.
#
# Podemos pensar en Base como la clase a partir de la cual
# SQLAlchemy va a conocer nuestros modelos.

Base = declarative_base()


# ============================================================
# MODELO
# ============================================================

# En un ORM, una clase puede representar una tabla
# de una base de datos.
#
# En este caso:
#
#     Clase Python       -> Tabla SQL
#
#     Empleado           -> empleados
#
#
# Por eso nuestra clase Empleado heredará de Base.

class Empleado(Base):

    # __tablename__ indica el nombre de la tabla
    # que representará esta clase.

    __tablename__ = "empleados"


    # --------------------------------------------------------
    # COLUMNAS
    # --------------------------------------------------------

    # Cada atributo de la clase representa una columna
    # de la tabla.
    #
    # Por ejemplo:
    #
    #     id
    #     nombre
    #     edad
    #     departamento
    #     salario
    #
    #
    # Column() recibe como argumento el tipo de dato
    # que tendrá la columna.
    #
    # Integer -> números enteros
    # String  -> texto
    # Float   -> números decimales

    id = Column(
        Integer,
        primary_key=True
    )

    nombre = Column(
        String
    )

    edad = Column(
        Integer
    )

    departamento = Column(
        String
    )

    salario = Column(
        Float
    )


# ============================================================
# CREAR TABLA
# ============================================================

# Le pedimos a SQLAlchemy que cree todas las tablas
# correspondientes a nuestros modelos.
#
# En este caso tenemos un solo modelo:
#
#     Empleado
#
# por lo tanto, se creará la tabla:
#
#     empleados
#
#
# Si la tabla ya existe, no vuelve a crearla.

Base.metadata.create_all(
    engine
)


# ============================================================
# SESIÓN
# ============================================================

# Una Session representa una sesión de trabajo
# con la base de datos.
#
# A través de la sesión podremos:
#
#     - Crear registros.
#     - Consultar registros.
#     - Modificar registros.
#     - Eliminar registros.
#
#
# sessionmaker es una herramienta que permite crear
# objetos Session asociados a nuestro engine.

Session = sessionmaker(
    bind=engine
)


# Creamos una sesión.

session = Session()


# A partir de ahora utilizaremos "session" para
# comunicarnos con la base de datos.


# ============================================================
# CREATE
# ============================================================

def crear_empleado():

    """
    CREATE del CRUD.

    Permite crear un nuevo empleado.
    """

    print("\n--- CREAR EMPLEADO ---")


    # Pedimos los datos al usuario.

    nombre = input(
        "Nombre: "
    )

    edad = int(
        input("Edad: ")
    )

    departamento = input(
        "Departamento: "
    )

    salario = float(
        input("Salario: ")
    )


    # --------------------------------------------------------
    # CREAR OBJETO
    # --------------------------------------------------------

    # Creamos un objeto de la clase Empleado.
    #
    # Este objeto representa un posible registro
    # de la tabla empleados.
    #
    # Todavía no estamos guardando nada en la base de datos.
    #
    # Simplemente estamos creando un objeto Python.

    empleado = Empleado(

        nombre=nombre,

        edad=edad,

        departamento=departamento,

        salario=salario

    )


    # --------------------------------------------------------
    # AGREGAR OBJETO A LA SESIÓN
    # --------------------------------------------------------

    # Agregamos el objeto a la sesión.
    #
    # SQLAlchemy ahora sabe que queremos guardar
    # este objeto en la base de datos.

    session.add(
        empleado
    )


    # --------------------------------------------------------
    # CONFIRMAR CAMBIOS
    # --------------------------------------------------------

    # commit() confirma los cambios realizados.
    #
    # En este caso SQLAlchemy generará internamente
    # un INSERT.
    #
    # Conceptualmente:
    #
    #
    #     session.add(empleado)
    #              |
    #              v
    #           INSERT
    #              |
    #              v
    #          SQLite

    session.commit()


    print(
        "Empleado creado correctamente."
    )


# ============================================================
# READ
# ============================================================

def listar_empleados():

    """
    READ del CRUD.

    Obtiene todos los empleados registrados.
    """

    print("\n--- EMPLEADOS ---")


    # --------------------------------------------------------
    # CONSULTAR
    # --------------------------------------------------------

    # query() permite realizar consultas utilizando
    # nuestros modelos ORM.
    #
    # En este caso estamos diciendo:
    #
    #     "Quiero todos los objetos Empleado."
    #
    #
    # all() obtiene todos los resultados.

    empleados = session.query(
        Empleado
    ).all()


    # Si la lista está vacía significa que
    # todavía no hay empleados.

    if not empleados:

        print(
            "No hay empleados registrados."
        )

        return


    # --------------------------------------------------------
    # MOSTRAR RESULTADOS
    # --------------------------------------------------------

    # Cada elemento de la lista es un objeto Empleado.

    for empleado in empleados:

        print(

            f"{empleado.id} | "

            f"{empleado.nombre} | "

            f"{empleado.edad} | "

            f"{empleado.departamento} | "

            f"${empleado.salario:.2f}"

        )


# ============================================================
# READ - BUSCAR
# ============================================================

def buscar_empleado():

    """
    READ del CRUD.

    Busca empleados cuyo nombre contenga
    el texto ingresado por el usuario.
    """

    print("\n--- BUSCAR EMPLEADO ---")


    nombre = input(
        "Nombre a buscar: "
    )


    # --------------------------------------------------------
    # FILTRAR
    # --------------------------------------------------------

    # filter() permite agregar una condición a nuestra
    # consulta.
    #
    # En este caso:
    #
    #     Empleado.nombre
    #
    # representa la columna nombre.
    #
    #
    # like() permite realizar una búsqueda por patrón.
    #
    # Si el usuario escribe:
    #
    #     ana
    #
    # la consulta utilizará:
    #
    #     %ana%
    #
    # El símbolo % significa:
    #
    #     "cualquier cantidad de caracteres"
    #
    #
    # Por lo tanto podría encontrar:
    #
    #     Ana
    #     Mariana
    #     Anabela


    empleados = session.query(
        Empleado
    ).filter(
        Empleado.nombre.like(
            f"%{nombre}%"
        )
    ).all()


    # Si no encontramos resultados...

    if not empleados:

        print(
            "No se encontraron empleados."
        )

        return


    # Mostramos los resultados.

    for empleado in empleados:

        print(

            f"{empleado.id} | "

            f"{empleado.nombre} | "

            f"{empleado.departamento} | "

            f"${empleado.salario:.2f}"

        )


# ============================================================
# UPDATE
# ============================================================

def actualizar_empleado():

    """
    UPDATE del CRUD.

    Busca un empleado y modifica sus datos.
    """

    print(
        "\n--- ACTUALIZAR EMPLEADO ---"
    )


    # Pedimos el ID del empleado.

    id_empleado = int(
        input(
            "ID del empleado: "
        )
    )


    # --------------------------------------------------------
    # BUSCAR POR ID
    # --------------------------------------------------------

    # session.get() permite buscar un objeto
    # utilizando su clave primaria.
    #
    # En este caso:
    #
    #     Empleado
    #
    # es el modelo que queremos buscar.
    #
    #     id_empleado
    #
    # es el ID que estamos buscando.

    empleado = session.get(
        Empleado,
        id_empleado
    )


    # Si no existe un empleado con ese ID,
    # session.get() devuelve None.

    if empleado is None:

        print(
            "No existe ese empleado."
        )

        return


    # --------------------------------------------------------
    # MODIFICAR OBJETO
    # --------------------------------------------------------

    # Acá ocurre algo importante del ORM.
    #
    # No escribimos:
    #
    #     UPDATE empleados
    #     SET ...
    #
    #
    # Simplemente modificamos los atributos
    # del objeto Python.

    empleado.nombre = input(
        "Nuevo nombre: "
    )

    empleado.edad = int(
        input("Nueva edad: ")
    )

    empleado.departamento = input(
        "Nuevo departamento: "
    )

    empleado.salario = float(
        input("Nuevo salario: ")
    )


    # SQLAlchemy detecta los cambios realizados
    # sobre el objeto.
    #
    # Cuando hacemos commit(), genera internamente
    # el UPDATE correspondiente.

    session.commit()


    print(
        "Empleado actualizado correctamente."
    )


# ============================================================
# DELETE
# ============================================================

def eliminar_empleado():

    """
    DELETE del CRUD.

    Elimina un empleado por su ID.
    """

    print(
        "\n--- ELIMINAR EMPLEADO ---"
    )


    # Pedimos el ID.

    id_empleado = int(
        input(
            "ID del empleado: "
        )
    )


    # Buscamos el empleado.

    empleado = session.get(
        Empleado,
        id_empleado
    )


    # Verificamos que exista.

    if empleado is None:

        print(
            "No existe ese empleado."
        )

        return


    # Mostramos el nombre del empleado
    # antes de eliminarlo.

    confirmar = input(

        f"¿Eliminar a "
        f"{empleado.nombre}? (s/n): "

    )


    # --------------------------------------------------------
    # CONFIRMAR ELIMINACIÓN
    # --------------------------------------------------------

    if confirmar.lower() == "s":

        # Marcamos el objeto para eliminarlo.

        session.delete(
            empleado
        )


        # Confirmamos el cambio.

        session.commit()


        print(
            "Empleado eliminado."
        )


    else:

        print(
            "Operación cancelada."
        )


# ============================================================
# MENÚ
# ============================================================

def menu():

    """
    Menú principal de la aplicación.
    """

    while True:

        print(
            "\n=============================="
        )

        print(
            "       CRUD EMPLEADOS"
        )

        print(
            "=============================="
        )

        print(
            "1. Crear"
        )

        print(
            "2. Listar"
        )

        print(
            "3. Buscar"
        )

        print(
            "4. Actualizar"
        )

        print(
            "5. Eliminar"
        )

        print(
            "6. Salir"
        )

        print(
            "=============================="
        )


        opcion = input(
            "Opción: "
        )


        # CREATE

        if opcion == "1":

            crear_empleado()


        # READ

        elif opcion == "2":

            listar_empleados()


        # READ - BUSCAR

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

            print(
                "Programa finalizado."
            )

            break


        else:

            print(
                "Opción inválida."
            )


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================

# Ejecutamos el menú.

menu()