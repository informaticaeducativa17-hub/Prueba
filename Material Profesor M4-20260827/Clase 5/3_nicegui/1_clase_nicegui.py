# ============================================================
# INTRODUCCIÓN A NICEGUI
# ============================================================
#
# NiceGUI es una biblioteca de Python que nos permite crear
# interfaces web utilizando Python.
#
# En esta clase vamos a aprender progresivamente:
#
# 1. Importar NiceGUI
# 2. Crear textos
# 3. Crear botones
# 4. Responder a eventos
# 5. Crear campos de entrada
# 6. Obtener los datos ingresados por el usuario
# 7. Modificar elementos de la interfaz
# 8. Utilizar checkbox
# 9. Utilizar listas desplegables
# 10. Organizar elementos
# 11. Crear una pequeña aplicación
#
# La idea NO es aprender todos los componentes de NiceGUI.
#
# La idea es comprender el mecanismo fundamental:
#
#       USUARIO
#          ↓
#       INTERFAZ
#          ↓
#       EVENTO
#          ↓
#       FUNCIÓN
#          ↓
#       CAMBIO EN LA INTERFAZ
#
# ============================================================


# ============================================================
# 1. IMPORTAR NICEGUI
# ============================================================

# Importamos "ui" desde NiceGUI.
#
# "ui" contiene las herramientas que vamos a utilizar para
# construir nuestra interfaz.

from nicegui import ui


# ============================================================
# 2. CREAR UN TEXTO
# ============================================================

# ui.label() permite mostrar texto en nuestra aplicación.

ui.label('Mi primera aplicación con NiceGUI')


# Podemos pensar esta instrucción como:
#
# "Agregá un texto a la interfaz".
#
# NiceGUI utiliza Python para describir qué queremos mostrar.


# ============================================================
# 3. AGREGAR OTRO TEXTO
# ============================================================

ui.label('Estamos aprendiendo a construir interfaces web con Python')


# En este momento tenemos una interfaz muy simple.
#
# Tenemos dos elementos:
#
#     - un texto
#     - otro texto
#
# Todavía no existe interacción.


# ============================================================
# 4. CREAR UN BOTÓN
# ============================================================

# ui.button() permite crear un botón.

ui.button('Hacer clic')


# Si ejecutamos el programa podemos ver el botón.
#
# Pero todavía no ocurre nada cuando hacemos clic.
#
# Esto nos permite introducir una idea fundamental:
#
# CREAR UN ELEMENTO
#
# no es lo mismo que
#
# PROGRAMAR SU COMPORTAMIENTO.


# ============================================================
# 5. FUNCIONES Y EVENTOS
# ============================================================

# Vamos a crear una función.

def saludar():
    """
    Esta función se ejecutará cuando
    el usuario presione un botón.
    """

    ui.notify('¡Hola! Presionaste el botón.')


# La función está definida, pero todavía NO se ejecutó.
#
# Definir una función significa decirle a Python:
#
# "Cuando te indique que ejecutes esta función,
# hacé estas instrucciones".


# ============================================================
# 6. CONECTAR EL BOTÓN CON LA FUNCIÓN
# ============================================================

# Ahora creamos un botón y le asociamos la función.

ui.button(
    'Saludar',
    on_click=saludar
)


# on_click significa:
#
# "Cuando el usuario haga clic en este botón,
# ejecutá esta función".
#
# Es muy importante entender que escribimos:
#
#     on_click=saludar
#
# y NO:
#
#     on_click=saludar()
#
# Los paréntesis ejecutarían la función inmediatamente.
#
# Sin paréntesis estamos pasando la función para que
# NiceGUI pueda ejecutarla cuando ocurra el evento.


# ============================================================
# 7. CREAR UN INPUT
# ============================================================

# Ahora vamos a permitir que el usuario ingrese información.
#
# ui.input() crea un campo de texto.

nombre = ui.input(
    label='Ingresá tu nombre'
)


# En este caso guardamos el componente en una variable.
#
# ¿Por qué?
#
# Porque posteriormente vamos a necesitar acceder
# a la información que contiene.


# ============================================================
# 8. LEER EL VALOR DEL INPUT
# ============================================================

def saludar_persona():

    # .value contiene el valor actual del input.

    nombre_ingresado = nombre.value

    # Mostramos el valor ingresado.

    ui.notify(
        f'¡Hola, {nombre_ingresado}!'
    )


# Creamos un botón que ejecutará la función.

ui.button(
    'Saludar',
    on_click=saludar_persona
)


# ============================================================
# IDEA IMPORTANTE
# ============================================================
#
# Hasta ahora tenemos este flujo:
#
#     usuario escribe
#           ↓
#     input almacena el valor
#           ↓
#     usuario hace clic
#           ↓
#     se ejecuta una función
#           ↓
#     la función lee .value
#
# Este patrón lo vamos a utilizar constantemente.


# ============================================================
# 9. MODIFICAR UN LABEL
# ============================================================

# Hasta ahora utilizamos ui.notify() para mostrar información.
#
# Pero también podemos modificar elementos que ya existen.
#
# Para demostrarlo vamos a crear un label y guardarlo
# en una variable.

mensaje = ui.label(
    'Todavía no presionaste el botón'
)


# Ahora creamos una función que modificará ese label.

def cambiar_mensaje():

    mensaje.text = '¡El botón fue presionado!'


# Creamos el botón.

ui.button(
    'Cambiar mensaje',
    on_click=cambiar_mensaje
)


# Esta parte es MUY importante para los alumnos.
#
# Antes teníamos:
#
#     mensaje = ui.label(...)
#
# Ahora podemos acceder al componente mediante:
#
#     mensaje
#
# y modificar una de sus propiedades:
#
#     mensaje.text
#
# Es decir:
#
#     mensaje.text = 'Nuevo texto'
#
# La interfaz cambia como consecuencia de una acción
# del usuario.


# ============================================================
# 10. CHECKBOX
# ============================================================

# Un checkbox permite representar una opción
# verdadera o falsa.

acepta = ui.checkbox(
    'Acepto los términos y condiciones'
)


# Podemos consultar su valor utilizando .value.
#
# En este caso:
#
#     False
#
# significa que no está seleccionado.
#
#     True
#
# significa que está seleccionado.


def verificar_checkbox():

    if acepta.value:

        ui.notify(
            'El usuario aceptó los términos.'
        )

    else:

        ui.notify(
            'El usuario todavía no aceptó los términos.'
        )


ui.button(
    'Verificar',
    on_click=verificar_checkbox
)


# ============================================================
# 11. SELECT
# ============================================================

# Un select permite que el usuario seleccione
# una opción de una lista.

categoria = ui.select(
    ['Electrónica', 'Ropa', 'Alimentos'],
    label='Categoría'
)


# También podemos acceder al valor seleccionado
# utilizando .value.


def mostrar_categoria():

    ui.notify(
        f'Categoría seleccionada: {categoria.value}'
    )


ui.button(
    'Mostrar categoría',
    on_click=mostrar_categoria
)


# ============================================================
# 12. ORGANIZAR ELEMENTOS
# ============================================================

# Hasta ahora los elementos aparecen uno después del otro.
#
# NiceGUI permite organizar los componentes.
#
# Por ejemplo:
#
#     ui.column()
#
# coloca los elementos verticalmente.


with ui.column():

    ui.label('Ejemplo organizado')

    ui.input(
        label='Nombre'
    )

    ui.input(
        label='Apellido'
    )

    ui.button(
        'Guardar'
    )


# ============================================================
# 13. ORGANIZAR ELEMENTOS HORIZONTALMENTE
# ============================================================

# También podemos utilizar:
#
#     ui.row()
#
# para colocar elementos uno al lado del otro.

with ui.row():

    ui.button('Anterior')

    ui.button('Siguiente')


# Esto nos permite comenzar a pensar en la interfaz
# como una estructura de componentes.


# ============================================================
# 14. EJEMPLO INTEGRADOR
# ============================================================
#
# Ahora vamos a crear una pequeña aplicación.
#
# La aplicación tendrá:
#
#     Producto
#     Precio
#     Cantidad
#
# Y calculará:
#
#     Importe = Precio × Cantidad
#
# Este ejemplo nos acerca un poco más a una aplicación
# relacionada con análisis de datos.


with ui.column():

    ui.label('CALCULADORA DE VENTAS')


    # --------------------------------------------------------
    # DATOS DE ENTRADA
    # --------------------------------------------------------

    producto = ui.input(
        label='Producto'
    )


    precio = ui.number(
        label='Precio',
        min=0
    )


    cantidad = ui.number(
        label='Cantidad',
        min=1
    )


    # --------------------------------------------------------
    # ELEMENTO DONDE MOSTRAREMOS EL RESULTADO
    # --------------------------------------------------------

    resultado = ui.label(
        'Importe: $0'
    )


    # --------------------------------------------------------
    # FUNCIÓN
    # --------------------------------------------------------

    def calcular_venta():

        # Primero obtenemos los valores ingresados.

        nombre_producto = producto.value

        valor_precio = precio.value

        valor_cantidad = cantidad.value


        # Verificamos que el usuario haya ingresado
        # los datos necesarios.

        if not nombre_producto:

            ui.notify(
                'Ingresá un producto'
            )

            return


        if valor_precio is None:

            ui.notify(
                'Ingresá un precio'
            )

            return


        if valor_cantidad is None:

            ui.notify(
                'Ingresá una cantidad'
            )

            return


        # Calculamos el importe.

        importe = valor_precio * valor_cantidad


        # Actualizamos el texto de la interfaz.

        resultado.text = (
            f'{nombre_producto} | '
            f'Importe: ${importe:.2f}'
        )


    # --------------------------------------------------------
    # BOTÓN
    # --------------------------------------------------------

    ui.button(
        'Calcular venta',
        on_click=calcular_venta
    )


# ============================================================
# 15. ¿QUÉ ACABAMOS DE HACER?
# ============================================================
#
# Nuestra aplicación ahora tiene un flujo completo:
#
#
#     1. El usuario ingresa un producto
#
#                  ↓
#
#     2. Ingresa el precio
#
#                  ↓
#
#     3. Ingresa la cantidad
#
#                  ↓
#
#     4. Presiona el botón
#
#                  ↓
#
#     5. Se ejecuta calcular_venta()
#
#                  ↓
#
#     6. La función obtiene los valores mediante .value
#
#                  ↓
#
#     7. Realiza un cálculo
#
#                  ↓
#
#     8. Modifica resultado.text
#
#                  ↓
#
#     9. El usuario ve el resultado
#
#
# Este es uno de los patrones fundamentales
# de una aplicación interactiva.


# ============================================================
# 16. UNA IDEA MUY IMPORTANTE:
#    LOS COMPONENTES SON OBJETOS
# ============================================================
#
# Cuando hacemos:
#
#     producto = ui.input(...)
#
# la variable "producto" no contiene simplemente
# el texto que escribió el usuario.
#
# Contiene el componente de NiceGUI.
#
# Ese componente tiene propiedades y métodos.
#
# Por ejemplo:
#
#     producto.value
#
# nos permite obtener el valor.
#
# Y podemos utilizar el componente para interactuar
# con la interfaz.
#
#
# Podemos pensar:
#
#     producto
#         │
#         ├── value
#         ├── visible
#         ├── enabled
#         └── ...
#
#
# Esto introduce un concepto importante de programación:
#
#     OBJETOS
#
# Los componentes de NiceGUI son objetos con propiedades
# y comportamientos.


# ============================================================
# 17. DESHABILITAR UN COMPONENTE
# ============================================================
#
# Podemos modificar propiedades de los componentes.
#
# Por ejemplo, podemos deshabilitar un botón.


boton_prueba = ui.button(
    'Botón de prueba'
)


def deshabilitar_boton():

    boton_prueba.disable()


ui.button(
    'Deshabilitar botón',
    on_click=deshabilitar_boton
)


# Ahora tenemos dos botones.
#
# El segundo botón modifica el estado del primero.
#
# Esto demuestra nuevamente que:
#
#     un evento
#          ↓
#     ejecuta una función
#          ↓
#     modifica un componente


# ============================================================
# 18. RESUMEN DE CONCEPTOS
# ============================================================
#
# Durante esta primera introducción vimos:
#
#
# IMPORTAR
# ------------------------------------------------------------
#
# from nicegui import ui
#
# Permite utilizar NiceGUI.


#
# LABEL
# ------------------------------------------------------------
#
# ui.label('Texto')
#
# Muestra información.


#
# BUTTON
# ------------------------------------------------------------
#
# ui.button('Texto')
#
# Crea un botón.


#
# EVENTO
# ------------------------------------------------------------
#
# on_click=funcion
#
# Indica qué función ejecutar cuando se produce un clic.


#
# INPUT
# ------------------------------------------------------------
#
# ui.input(...)
#
# Permite ingresar texto.


#
# NUMBER
# ------------------------------------------------------------
#
# ui.number(...)
#
# Permite ingresar números.


#
# VALUE
# ------------------------------------------------------------
#
# componente.value
#
# Permite acceder al valor actual del componente.


#
# CAMBIAR TEXTO
# ------------------------------------------------------------
#
# componente.text = 'Nuevo texto'
#
# Permite modificar un texto existente.


#
# NOTIFY
# ------------------------------------------------------------
#
# ui.notify(...)
#
# Muestra una notificación.


#
# CHECKBOX
# ------------------------------------------------------------
#
# ui.checkbox(...)
#
# Permite manejar valores True / False.


#
# SELECT
# ------------------------------------------------------------
#
# ui.select(...)
#
# Permite seleccionar una opción.


#
# COLUMN
# ------------------------------------------------------------
#
# with ui.column():
#
# Organiza elementos verticalmente.


#
# ROW
# ------------------------------------------------------------
#
# with ui.row():
#
# Organiza elementos horizontalmente.


#
# RUN
# ------------------------------------------------------------
#
# ui.run()
#
# Inicia la aplicación.


# ============================================================
# 19. IDEA CLAVE PARA LOS ALUMNOS
# ============================================================
#
# Una aplicación NiceGUI puede pensarse como:
#
#
#          COMPONENTES
#               +
#             DATOS
#               +
#            EVENTOS
#               +
#           FUNCIONES
#               ↓
#          APLICACIÓN
#
#
# Por ejemplo:
#
#
# Usuario
#    │
#    │ escribe datos
#    ↓
# Input
#    │
#    │ .value
#    ↓
# Función
#    │
#    │ procesa los datos
#    ↓
# Resultado
#    │
#    │ modifica la interfaz
#    ↓
# Usuario ve el resultado
#
#
# Este patrón se va a repetir en aplicaciones mucho
# más grandes.
#
# ============================================================


# ============================================================
# 20. EJECUTAR LA APLICACIÓN
# ============================================================
#
# Finalmente iniciamos NiceGUI.
#
# Esta instrucción debe ejecutarse al final del programa.

ui.run()


# ============================================================
# FIN
# ============================================================