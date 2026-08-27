import sqlite3


conexion = sqlite3.connect("empleados.db")
cursor = conexion.cursor()


# Crear la tabla si no existe
cursor.execute("""
    CREATE TABLE IF NOT EXISTS empleados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        edad INTEGER,
        departamento TEXT,
        salario REAL
    )
""")


# Datos de prueba
empleados = [
    ("Ana García", 25, "Ventas", 650000),
    ("Juan Pérez", 32, "IT", 950000),
    ("Laura Gómez", 28, "RRHH", 780000),
    ("Carlos López", 41, "Finanzas", 1100000),
    ("María Rodríguez", 35, "Marketing", 870000),
    ("Diego Fernández", 29, "IT", 920000),
    ("Sofía Martínez", 31, "Ventas", 710000),
    ("Pablo Sánchez", 45, "Gerencia", 1350000),
    ("Lucía Romero", 27, "Marketing", 820000),
    ("Federico Torres", 38, "Finanzas", 1050000)
]


# Insertar empleados
cursor.executemany("""
    INSERT INTO empleados
    (nombre, edad, departamento, salario)
    VALUES (?, ?, ?, ?)
""", empleados)


conexion.commit()
conexion.close()

print("Se generaron 10 empleados correctamente.")