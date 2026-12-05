# TRABAJO PRACTICO - LEANDRO CRISCUELI - COMISION 26106
# ACTUALIZACION ENTREGA FINAL

from base_de_datos import crear_tabla
import productos
import herramientas
from mensajes import mensaje_error
import time
import os

crear_tabla()


def mostrar_menu():
    """
    Muestra en pantalla el menú principal del sistema.

    Presenta las opciones disponibles para gestionar
    los productos almacenados en la base de datos.

    Salida:
        Ninguna.
    """
    print(f"\n\t\033[04mMenú - Lista de Productos\n\033[0m")
    print("\t1. Agregar un producto")  
    print("\t2. Mostrar productos")
    print("\t3. Buscar producto")
    print("\t4. Eliminar producto")
    print("\t5. Modificar producto")
    print("\t6. Reporte de stock bajo")
    print("\t7. Limpiar pantalla")
    print("\t8. Finalizar\n")


#  BUCLE PRINCIPAL DEL PROGRAMA

while True:

    mostrar_menu()

    opcion = input("Elija la acción a realizar: ").strip()

    
    match opcion:

        case "":

            mensaje_error("Debe ingresar datos")

        
        case "1": # AGREGAR PRODUCTOS

            productos.crear_productos()

        

        case "2": # MOSTRAR PRODUCTO

            productos.mostrar_productos()

 
        case "3": # BUSQUEDA DE PRODUCTO (por Nombre o ID)

            productos.buscar_productos()

                
        case "4": # ELIMINAR PRODUCTOS (por Nombre o ID) 
            
            productos.eliminar_productos()

        case "5": # MODIFICAR PRODUCTOS

            productos.modificar_producto()

        case "6": # REPORTES DE STOCK BAJO

            productos.reporte_stock_bajo()
            
        case "7": # LIMPIEZA DE PANTALLA (vuelve al Menú)
            
            if os.name == "nt": # Si el sistema Operativo es Windows
                os.system("cls") # Limpia la pantalla en Windows
            
            else:
            
                os.system("clear") # Limpia la pantalla en Linux/Mac
           
        case "8": # SALIR DEL PROGRAMA
            
            time.sleep(1)
            print("Hasta luego\nEjercicio Práctico realizado por: \033[33m Leandro D. Criscueli\033[0m")
            break

        case _: # OPCION FUERA DEL RANGO de 1 a 8 
            mensaje_error("Debe ingresar una opción válida")