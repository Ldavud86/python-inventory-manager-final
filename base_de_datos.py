import sqlite3

DB_NAME = "inventario.db"           # Constante que almacena el nombre de la base de datos

def conectar():
    """
    Establece una conexión con la base de datos SQLite.

    Salida:
        Conexión activa a la base de datos.
    """
    return sqlite3.connect(DB_NAME)

def crear_tabla():
    """
    Crea la tabla productos en la base de datos.

    Si la tabla ya existe, no realiza cambios.

    Salida:
        Ninguna.
    """

    conexion = conectar()           # Conexión a la base de datos
    cursor = conexion.cursor()      # Permite ejecutar consultas SQL

    # Crea la tabla productos si aún no existe
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT NOT NULL,
            categoria TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL
        )
    """)

    conexion.commit()               # Guarda permanentemente los cambios en la base de datos
    conexion.close()                # Cierra la conexión con SQLite


def insertar_producto(nombre, descripcion, categoria, cantidad, precio):
    """
    Inserta un producto en la base de datos.

    Crea un nuevo registro en la tabla productos
    utilizando los datos recibidos.

    Parámetros:
        nombre (str): Nombre del producto.
        descripcion (str): Descripción del producto.
        categoria (str): Categoría del producto.
        cantidad (int): Cantidad disponible del producto.
        precio (float): Precio del producto.

    Salida:
        Ninguna.
    """

    conexion = conectar()           # Conexión a la base de datos
    cursor = conexion.cursor()      # Permite ejecutar consultas SQL

    # Inserta un nuevo producto en la tabla productos
    cursor.execute(
        """
        INSERT INTO productos
        (nombre, descripcion, categoria, cantidad, precio)
        VALUES (?, ?, ?, ?, ?)
        """,
        (nombre, descripcion, categoria, cantidad, precio)
    )

    conexion.commit()               # Guarda los cambios realizados
    conexion.close()                # Cierra la conexión con SQLite


def obtener_productos():
    """
    Obtiene todos los productos almacenados
    en la base de datos.
    
    Recupera todos los registros de la tabla
    productos.

    Salida:
        Lista de tuplas con los registros encontrados.
    """
    
    conexion = conectar()           # Conexión a la base de datos
    cursor = conexion.cursor()      # Permite ejecutar consultas SQL
    
    # Obtiene todos los registros de la tabla productos
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()   # Recupera todos los registros encontrados

       
    conexion.close()                # Cierra la conexión con SQLite

    return productos


def obtener_producto_por_id(id_producto):
    """
    Obtiene un producto según su ID.

    Busca en la base de datos el registro cuyo
    ID coincide con el valor recibido.

    Parámetros:
        id_producto (int): ID del producto a buscar.

    Salida:
        Tupla con los datos del producto si existe.
        None si no se encuentra el registro.
    """

    conexion = conectar()           # Conexión a la base de datos
    cursor = conexion.cursor()      # Permite ejecutar consultas SQL    
    
    # Busca un producto cuyo ID coincide con el valor indicado
    cursor.execute("SELECT * FROM productos WHERE id = ? ", (id_producto,))
    producto = cursor.fetchone()    # Recupera un único registro encontrado
          
    conexion.close()                # Cierra la conexión con SQLite

    return producto


def obtener_productos_por_nombre(nombre):
    """
    Obtiene todos los productos que coinciden con un nombre.

    Busca en la base de datos los registros cuyo
    nombre coincide con el valor recibido.

    Parámetros:
        nombre (str): Nombre del producto a buscar.

    Salida:
        Lista de tuplas con los productos encontrados.
    """

    conexion = conectar()           # Conexión a la base de datos
    cursor = conexion.cursor()      # Permite ejecutar consultas SQL

    # Busca productos cuyo nombre coincide con el valor indicado
    cursor.execute("SELECT * FROM productos WHERE nombre = ?", (nombre,))
    productos = cursor.fetchall()   # Recupera todos los registros encontrados

    conexion.close()                # Cierra la conexión con SQLite

    return productos


def modificar_productos(id_producto, nombre, descripcion, categoria, cantidad, precio):
    """
    Modifica los datos de un producto según su ID.

    Actualiza el nombre, descripción, categoría,
    cantidad y precio del producto seleccionado.

    Parámetros:
        id_producto (int): ID del producto a modificar.
        nombre (str): Nuevo nombre del producto.
        descripcion (str): Nueva descripción del producto.
        categoria (str): Nueva categoría del producto.
        cantidad (int): Nueva cantidad disponible.
        precio (float): Nuevo precio del producto.

    Salida:
        Ninguna.
    """

    conexion = conectar()           # Conexión a la base de datos
    cursor = conexion.cursor()      # Permite ejecutar consultas SQL

    # Actualiza los datos del producto seleccionado
    cursor.execute(
        """
        UPDATE productos
        SET nombre = ?, descripcion = ?, categoria = ?, cantidad = ?, precio = ?
        WHERE id = ?
        """,
        (nombre, descripcion, categoria, cantidad, precio, id_producto)
    )
    
    conexion.commit()               # Guarda los cambios realizados
    conexion.close()                # Cierra la conexión con SQLite


def buscar_productos_stock_bajo(cantidad):
    """
    Obtiene los productos cuyo stock es igual o inferior
    a una cantidad determinada.

    Parámetros:
        cantidad (int): Cantidad máxima de stock a buscar.

    Salida:
        Lista de tuplas con los productos encontrados.
    """

    conexion = conectar()           # Conexión a la base de datos
    cursor = conexion.cursor()      # Permite ejecutar consultas SQL
    
    # Busca productos con stock igual o inferior al valor indicado
    cursor.execute("SELECT * FROM productos WHERE cantidad <= ? ", (cantidad,))
    productos = cursor.fetchall()   # Recupera todos los registros encontrados  
          
    conexion.close()                # Cierra la conexión con SQLite

    return productos


def borrar_producto_por_id(id_producto):
    """
    Elimina un producto de la base de datos según su ID.

    Verifica previamente que el producto exista
    antes de realizar la eliminación.

    Parámetros:
        id_producto (int): ID del producto a eliminar.

    Salida:
        True si el producto fue eliminado correctamente.
        False si el producto no existe.
    """

    conexion = conectar()           # Conexión a la base de datos
    cursor = conexion.cursor()      # Permite ejecutar consultas SQL
    
    cursor.execute("SELECT id FROM productos WHERE id = ? ", (id_producto,))
    producto = cursor.fetchone()    # Recupera un único registro encontrado

    if producto is None:
        
        conexion.close()
        return False

    cursor.execute("DELETE FROM productos WHERE id = ? ", (id_producto,))
    conexion.commit()               # Guarda los cambios realizados
    conexion.close()                # Cierra la conexión con SQLite

    return True









    

