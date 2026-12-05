from base_de_datos import (
    insertar_producto, 
    obtener_productos,
    obtener_producto_por_id,
    obtener_productos_por_nombre,
    modificar_productos,
    buscar_productos_stock_bajo,
    borrar_producto_por_id,
)

from mensajes import mensaje_error, mensaje_exitoso
from herramientas import (
    pedir_texto,
    pedir_entero,
    pedir_real,
    es_salida,
    confirmar_accion
)

import time


def crear_productos():
    """
    Permite ingresar nuevos productos al sistema.

    Solicita nombre, descripción, categoría,
    cantidad y precio al usuario.

    Los datos ingresados se almacenan en la
    base de datos.

    El proceso finaliza cuando el usuario escribe
    la palabra "salir" en el nombre.

    Salida:
        Ninguna.
    """

    print("\nEscriba la palabra 'salir' (en Nombre) para detener la carga\n")

    while True:

        nombre = input("Nombre: ").strip().title()

        if not nombre:
            mensaje_error("Debe ingresar datos")
            continue

        elif es_salida(nombre):
            break

        descripcion = pedir_texto("Descripción: ").capitalize()

        categoria = pedir_texto("Categoría: ").title()

        cantidad = pedir_entero("Cantidad: ")

        precio = pedir_real("Precio: ")

        insertar_producto(
            nombre,
            descripcion,
            categoria,
            cantidad,
            precio
        )

        

        print(
            f"Producto agregado: "
            f"\033[32m{nombre} - {categoria} - $ {precio}\033[0m"
        )

def mostrar_producto(producto):
    """
    Muestra en pantalla los datos de un producto.

    Recibe una tupla con la información del producto
    obtenida desde la base de datos e imprime su ID,
    nombre, descripción, categoría, cantidad y precio.

    Parámetros:
        producto (tupla): Registro de producto obtenido
        desde la base de datos.

    Salida:
        Ninguna.
    """

    print("\n")
    print("-" * 50)
    print(f"\033[04mID:\033[0m {producto[0]}")
    print(f"\033[04mNombre:\033[0m {producto[1]}")
    print(f"\033[04mDescripción:\033[0m {producto[2]}")
    print(f"\033[04mCategoría:\033[0m {producto[3]}")
    print(f"\033[04mCantidad:\033[0m {producto[4]}")
    print(f"\033[04mPrecio:\033[0m ${producto[5]}")
    print("-" * 50)
    

def mostrar_productos():
    """
    Muestra todos los productos almacenados en la base de datos.

    Obtiene los registros de productos y recorre la lista
    resultante para mostrar los datos de cada producto.

    Además, calcula y muestra el valor total del inventario
    y la cantidad total de productos registrados.

    Si no existen productos cargados, muestra un mensaje
    de error al usuario.

    Salida:
        Ninguna.
    """


    productos = obtener_productos()
    total_capital = 0

    if not productos: # Mensaje de inexistencia de datos
        mensaje_error("No hay datos para mostrar")
            
    else:
        for producto in productos: # Recorre los productos obtenidos de la base de datos
            total_capital += producto[4] * producto[5]

                     
            mostrar_producto(producto)

        print(f"\nTotal de productos: \033[1;36m{len(productos)}\033[0m") # Cantidad total de productos registrados
        print(f"\nValor total de inventario: \033[1;36m ${total_capital:.2f}\033[0m") # Valor total del inventario



def buscar_productos():
    """
    Solicita al usuario un dato para buscar productos.

    Si el dato es numérico busca en la Tabla por ID, 
    Si el dato es texto, busca los productos por nombre
    y recorre la lista de registros obtenidos desde
    la base de datos para mostrar sus datos.
    Si no se encuentran coincidencias, muestra un mensaje
    de error al usuario.

    La búsqueda finaliza al encontrar un producto
    o cuando el usuario escribe "salir".

    Salida:
        Muestra en pantalla los registros encontrados.
    """

    
    while True:

        buscar = input("Producto a buscar ('salir' para cancelar): ").strip().title()

        if not buscar:
            mensaje_error("Debe ingresar datos")
            continue

        if es_salida(buscar):
            break

        if buscar.isdigit():

            id_producto = int(buscar)

            producto = obtener_producto_por_id(id_producto)

            if producto:

                mostrar_producto(producto)

                break

            else:

                mensaje_error("Producto no encontrado")



        else:

            nombre = buscar
            
            productos = obtener_productos_por_nombre(nombre)

            if productos:

                print(f"Coincidencias encontradas: {len(productos)}")

                for producto in productos:
                    
                    mostrar_producto(producto)

                break

                    

            else:

                mensaje_error("Producto no encontrado")



def eliminar_productos():
    """
    Permite eliminar productos de la base de datos.

    El usuario puede buscar por ID o por nombre.
    Antes de eliminar los registros encontrados,
    solicita una confirmación mediante una respuesta
    S/N.

    La operación finaliza al eliminar un producto
    o cuando el usuario escribe "salir".

    Salida:
        Ninguna.
    """

    
    while True:

        eliminar = input("Producto a eliminar (nombre o ID) o 'salir' para cancelar: ").strip().title()

        if not eliminar:
            mensaje_error("Debe ingresar datos")
            continue

        if es_salida(eliminar):
            break

        # -------------------
        # ELIMINAR POR NÚMERO
        # -------------------
        if eliminar.isdigit():

            id_producto = int(eliminar)
            
            producto = obtener_producto_por_id(id_producto)

            if producto:
                
                mostrar_producto(producto)

                if confirmar_accion(f"\n¿Eliminar este producto? S/N: "):

                    borrar_producto_por_id(id_producto)
                    time.sleep(1); mensaje_exitoso("Producto eliminado correctamente")
                    break
                else:
                    continue

            else:
                mensaje_error("Producto no encontrado")
                continue

                

# -------------------
# ELIMINAR POR NOMBRE
# -------------------
        else:

            coincidencias = obtener_productos_por_nombre(eliminar)

            if coincidencias:

                ids_validos = []

                for producto in coincidencias:
                    mostrar_producto(producto)

                    ids_validos.append(producto[0])

                # UNA SOLA COINCIDENCIA
                if len(coincidencias) == 1:

                    producto = coincidencias[0]

                # VARIAS COINCIDENCIAS
                else:

                    id_eliminar = pedir_entero("Elija el ID a Eliminar: ")

                    if id_eliminar not in ids_validos:
                        mensaje_error("Debe elegir uno de los IDs mostrados")
                        continue

                    producto = obtener_producto_por_id(id_eliminar)

                if confirmar_accion(f"¿Eliminar {producto[1]}? S/N: "):

                    borrar_producto_por_id(producto[0])
                    time.sleep(1)
                    mensaje_exitoso("Producto eliminado correctamente")

                    break

            else:

                mensaje_error("Producto no encontrado")
                continue

            

def modificar_producto():
    """
    Modifica los datos de un producto existente.

    Solicita un ID, muestra la información actual
    del producto y permite ingresar nuevos valores
    para actualizar sus datos.

    Si el ID no existe, muestra un mensaje de error.

    Salida:
        Ninguna.
    """
    
    id_producto = pedir_entero("ID del producto a modificar: ")

    producto = obtener_producto_por_id(id_producto)

    if not producto:
        mensaje_error("Producto no encontrado")
        return

    mostrar_producto(producto)

    # Solicita los nuevos datos del producto
    nombre = pedir_texto("Nuevo nombre: ").title()
    descripcion = pedir_texto("Nueva descripción: ").capitalize()
    categoria = pedir_texto("Nueva categoría: ").title()
    cantidad = pedir_entero("Nueva cantidad: ")
    precio = pedir_real("Nuevo precio: ")

    modificar_productos(
        id_producto,
        nombre,
        descripcion,
        categoria,
        cantidad,
        precio
    )

    time.sleep(1)
    mensaje_exitoso("Producto modificado correctamente.")  


def reporte_stock_bajo():
    """
    Muestra los productos con stock bajo.

    Solicita una cantidad al usuario y muestra
    todos los productos cuyo stock es igual o
    inferior al valor indicado.

    Salida:
        Ninguna.
    """
    stock_bajo = pedir_entero("Escriba una cantidad de unidades: ")

    productos = buscar_productos_stock_bajo(stock_bajo)

    if not productos:
        print("No hay productos que coincidan")
        return
    
    for producto in productos: # Recorre los productos con stock bajo

        mostrar_producto(producto)

        
    
 