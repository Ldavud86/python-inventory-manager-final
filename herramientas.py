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


def pedir_entero(mensaje):
    """
    Solicita un número positivo al usuario.

    Valida que el dato ingresado sea numérico
    y mayor a cero.

    Salida:
        int: Número entero validado.
    """

    while True:
        entero = input(mensaje).strip()

        if not entero.isdigit() or int(entero) <= 0:
            mensaje_error("Debe ingresar un número")

        else:
            entero = int(entero)
            return entero
        

def pedir_real(mensaje):
    """
    Solicita un número positivo entero o real al usuario.

    Valida que el dato ingresado sea numérico
    y mayor a cero.

    Salida:
        float: Número validado convertido a real.
    """

    while True:
        numero = input(mensaje).strip()

        try:
            numero = float(numero)

            if numero <= 0:
                mensaje_error("Debe ingresar un número mayor a cero")

            else:
                return numero

        except ValueError:
            mensaje_error("Debe ingresar un número válido")
        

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


