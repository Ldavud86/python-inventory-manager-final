# TRABAJO PRACTICO - LEANDRO CRISCUELI - COMISION 26106
# ACTUALIZACION ENTREGA FINAL

import productos
import herramientas
from mensajes import mensaje_error
import time
import os



def mostrar_menu():
    print(f"\n\t\033[04mMenú - Lista de Productos\n\033[0m")
    print("\t1. Agregar un producto")  
    print("\t2. Mostrar productos")
    print("\t3. Buscar producto")
    print("\t4. Eliminar producto")
    print("\t5. Guardar lista como .txt")
    print("\t6. Cargar archivo de lista")
    print("\t7. Limpiar pantalla")
    print("\t8. Finalizar\n")


# REPETICION DE ACCIONES - MENU - ELECCION DE OPCIONES

while True:

    mostrar_menu()

    opcion = input("Elija la acción a realizar: ").strip()

    
    match opcion:

        case "":

            mensaje_error("Debe ingresar datos")

        
        case "1": # AGREGAR PRODUCTOS - producto, categoría y precio

            productos.crear_productos()

        

        case "2": # MOSTRAR PRODUCTO

            productos.mostrar_productos()

 
        case "3": # BUSQUEDA DE PRODUCTO por Nombre dentro de cada sublista

            productos.buscar_productos()

                
        case "4": # ELIMINAR PRODUCTOS (por nombre o número) 
            
            productos.eliminar_productos()

        case "5": # GUARDA LISTA DE PRODUCTOS en *.txt

            herramientas.guardar_productos(productos.lista_productos)

        case "6": # CARGAR LISTA DE PRODUCTOS del archivo productos.txt

            productos.lista_productos = herramientas.cargar_productos()
            
            
        case "7": # LIMPIEZA DE PANTALLA (vuelve al Menú)
            
            if os.name == "nt": # Si el sistema Operativo es Windows
                os.system("cls") # Limpia la pantalla en Windows
            
            else:
            
                os.system("clear") # Limpia la pantalla en Linux/Mac
           
        case "8": # SALIR DEL PROGRAMA
            
            time.sleep(1)
            print("Hasta luego\nEjercicio Práctico realizado por: \033[33m Leandro D. Criscueli\033[0m")
            break

        case _: # CUANDO USUARIO INGRESA OPCION FUERA DEL RANGO de 1 a 8
            mensaje_error("Debe ingresar una opción válida")