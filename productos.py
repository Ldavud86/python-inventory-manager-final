from mensajes import mensaje_error
from herramientas import (
    pedir_texto,
    pedir_precio,
    es_salida,
    confirmar_accion
)


lista_productos = []


def crear_productos():
    """
    Permite ingresar nuevos productos al sistema.

    Solicita nombre, categoría y precio al usuario,
    valida los datos ingresados y almacena cada producto
    en la lista de productos.

    El proceso finaliza cuando el usuario escribe
    la palabra "salir".

    Salida:
        Ninguna.
    """

    print("\nEscriba la palabra 'salir' (en Nombre o Categoría) para detener la carga\n")

    while True: # BUCLE PRINCIPAL: controla la carga continua y valida nombres vacíos o "salir"
        nombre = input("Nombre: ").strip().title()
        
        if not nombre:
            mensaje_error("Debe ingresar datos")
            continue
        
        elif es_salida(nombre):
            break
        
             
        else:

            categoria = pedir_texto("Categoría: ").title()

            if es_salida(categoria):
                break

                                   
            precio = pedir_precio() # Solicita y valida el precio mendiante la función 'pedir_precio' 

            producto = {
                "nombre": nombre,
                "categoria": categoria,
                "precio": precio
            } # Al terminar la iteración almacena los 3 datos en un DICCIONARIO dentro de la lista de productos
        
            lista_productos.append(producto) # Agrega la sublista producto en la lista "lista_productos"

            print(f"Producto agregado: \033[32m{nombre} - {categoria} - $ {precio}\033[0m") # Muestra exitosamente el producto agregado


def mostrar_productos():
    """
    Muestra todos los productos almacenados en la lista.

    Recorre la lista de productos e imprime su número,
    nombre, categoría y precio.

    Si no existen productos cargados, muestra un mensaje
    de error al usuario.

    Salida:
        Ninguna.
    """

    if not lista_productos: # Mensaje de inexistencia de datos
        mensaje_error("No hay datos para mostrar")
            
    else:
        for idproducto, producto in enumerate(lista_productos, start=1): # Recorrido de la lista con su posición comenzando en índice 1
            print(f"\n\033[04mProducto:\033[0m \033[33m{idproducto}\033[0m")
            print(f"\033[04mNombre:\033[0m {producto['nombre']}") # Muestra la clave par valor, NOMBRE
            print(f"\033[04mCategoría:\033[0m {producto['categoria']}") # Muestra la clave par valor, CATEGORIA
            print(f"\033[04mPrecio:\033[0m ${producto['precio']}") # Muestra la clave par valor, PRECIO

        print(f"\nTotal de productos: \033[1;36m{len(lista_productos)}\033[0m") # Total de productos ingresados


def buscar_productos():
    """
    Solicita al usuario un nombre para buscar productos.

    Recorre la lista de productos para encontrar
    coincidencias por nombre y muestra los datos
    del producto encontrado.

    Si no existen productos cargados, muestra un mensaje
    de error al usuario.

    La búsqueda finaliza al encontrar un producto
    o cuando el usuario escribe "salir".

    Salida:
        Ninguna.
    """

    if not lista_productos:
        mensaje_error("No hay datos para buscar")
        return

    while True:

        buscar = input("Producto a buscar ('salir' para cancelar): ").strip()

        if not buscar:
            mensaje_error("Debe ingresar datos")
            continue

        if es_salida(buscar):
            break

        resultados = []

        for producto in lista_productos:
            if producto['nombre'].lower() == buscar.lower():
                resultados.append(producto)

        if resultados:

            for producto in resultados:
                print(f"\nNombre: {producto['nombre']}")
                print(f"Categoría: {producto['categoria']}")
                print(f"Precio: ${producto['precio']}")

            break

        else:
            mensaje_error("Producto no encontrado, intente nuevamente")


def eliminar_productos():
    """
    Permite eliminar productos de la lista.

    El usuario puede seleccionar el producto a eliminar
    ingresando su número de posición o su nombre.

    Antes de eliminar, solicita una confirmación mediante
    una respuesta S/N.

    Si no existen productos cargados, muestra un mensaje
    de error al usuario.

    Salida:
        Ninguna.
    """

    if not lista_productos:
        
        mensaje_error("No hay productos para eliminar")
        return

    while True:

        eliminar = input("Producto a eliminar (número o nombre) o 'salir': ").strip()

        if not eliminar:
            mensaje_error("Debe ingresar datos")
            continue

        if es_salida(eliminar):
            break

        # -------------------
        # BUSCAR POR NÚMERO
        # -------------------
        if eliminar.isdigit():

            numero = int(eliminar)

            if numero >= 1 and numero <= len(lista_productos):

                producto = lista_productos[numero - 1]

                print("\nProducto seleccionado:")
                print(f"Nombre: {producto['nombre']}")
                print(f"Categoría: {producto['categoria']}")
                print(f"Precio: ${producto['precio']}")

                if confirmar_accion(f"\n¿Eliminar este producto? S/N: "):

                    lista_productos.pop(numero - 1)
                    print("Producto eliminado")
                    break
                else:
                    continue

            else:
                mensaje_error("El número de producto no existe")
                continue

                

        # -------------------
        # BUSCAR POR NOMBRE
        # -------------------
        else:

            encontrado = False

            for producto in lista_productos:

                if producto['nombre'].lower() == eliminar.lower():

                    if confirmar_accion(f"¿Eliminar {producto['nombre']}? S/N: "):
                        lista_productos.remove(producto)
                        print("Producto eliminado")
                        encontrado = True
                        break
                    else:
                        encontrado = True
                        break

            if not encontrado:
                mensaje_error("No existe ese producto")