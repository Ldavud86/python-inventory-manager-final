from mensajes import mensaje_error, mensaje_exitoso


def pedir_texto(mensaje):
    """
    Solicita un texto al usuario y valida que no esté vacío.

    Parámetros:
        mensaje (str): Texto que se mostrará al solicitar el dato.

    Salida:
        str: Texto ingresado y validado por el usuario.
    """
    dato = input(mensaje).strip()

    while not dato:
        mensaje_error("Debe ingresar datos")
        dato = input(mensaje).strip()

    return dato


def pedir_precio():
    """
    Solicita un precio al usuario sin decimales.

    Valida que el dato ingresado sea numérico
    y mayor a cero.

    Salida:
        int: Precio validado convertido a entero.
    """

    while True:
        precio = input("Precio (sin decimales): ").strip()

        if not precio.isdigit() or int(precio) <= 0:
            mensaje_error("Debe ingresar un número")

        else:
            precio = int(precio)
            return precio
        

def es_salida(texto):
    """
    Verifica si el usuario ingresó la palabra "salir".

    Ignora diferencias entre mayúsculas, minúsculas
    y espacios adicionales.

    Parámetros:
        texto (str): Texto ingresado por el usuario.

    Salida:
        bool: True si el usuario ingresó "salir",
        False en caso contrario.
    """
    return texto.strip().lower() == "salir"


def confirmar_accion(mensaje):
    """
    Solicita una confirmación al usuario mediante
    una respuesta S o N.

    Repite la solicitud hasta recibir una opción válida.

    Parámetros:
        mensaje (str): Texto que se mostrará al solicitar
        la confirmación.

    Salida:
        bool: True si el usuario responde "s",
        False si responde "n".
    """

    while True:

        respuesta = input(mensaje).strip().lower()

    

        if respuesta == "s":
            return True

        elif respuesta == "n":
            return False

        else:

            mensaje_error("Debe ingresar una opción válida")


def guardar_productos(lista_productos):
    """
    Guarda los productos en un archivo de texto.

    Recorre la lista de productos y almacena sus datos
    en el archivo "productos.txt".

    Si no existen productos cargados, muestra un mensaje
    de error al usuario.

    Salida:
        Ninguna.
    """
     
    if not lista_productos:
        mensaje_error("No hay datos existentes")
        return

    with open("productos.txt", "w") as archivo:
        for producto in lista_productos:
            archivo.write(f"{producto['nombre']},{producto['categoria']},{producto['precio']}\n")

    mensaje_exitoso("Guardado correctamente")


def cargar_productos():
    """
    Carga los productos desde un archivo de texto.

    Vacía la lista actual de productos y reconstruye
    su contenido utilizando los datos almacenados en
    "productos.txt".

    Si el archivo no existe, muestra un mensaje
    de error al usuario.

    Salida:
        Ninguna.
    """

    
    try:
        productos_cargados = []

        with open("productos.txt", "r") as archivo:
            for linea in archivo:
                nombre, categoria, precio = linea.strip().split(",")

                productos_cargados.append({
                    "nombre": nombre,
                    "categoria": categoria,
                    "precio": int(precio)
                })

        mensaje_exitoso("Archivo cargado")

    except FileNotFoundError:
        mensaje_error("No existe el archivo")

    return productos_cargados