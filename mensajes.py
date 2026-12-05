def mensaje_error(mensaje):
    """
Muestra un mensaje de error al usuario.

Parámetros:
    mensaje (str): Texto descriptivo del error.
    """

    print(f"\033[33mERROR\033[0m {mensaje}")


def mensaje_exitoso(mensaje):
    """
Muestra un mensaje de confirmación al usuario.

Parámetros:
    mensaje (str): Texto descriptivo de la acción efectuada.
    """
    
    print(f"\033[32m\t {mensaje}\033[0m")




