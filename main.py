from modulos.autenticacion import registro_usuario, login
from modulos.menu import menu_principal, leer_int
from modulos.biblioteca import buscar_libros, devolver_libro, calcular_stock_total
from modulos.gestion_datos import usuarios, libros

#Funcion principal que sirve como entrada al programa y su ejecución
def principal():
    #variables de control de la aplicación su entrada y salida
    sesion_activa= False
    usuario_logueado= None

#Bucle While True para mantener el programa activo hasta que el usuario decida cerrar sesión.
    while True:
        if not sesion_activa:
            menu_principal()
            opcion = leer_int("Selecciona una opción: ")

            if opcion == 1: 
                registro_usuario() #Se ejecutua la función para el registro de usuario
            elif opcion == 2:
                usuario_logueado, rol = login() #Se llama a la función login para iniciar sesión (sesión_activa)
                if usuario_logueado:
                    sesion_activa = True
            elif opcion == 3:    #Uso de break para terminar el bucle y salir de la sesión
                print("Saliendo del sistema de biblioteca")
                break
            else:
                print("Opción no válida, ingrese nuevamente")
#Al cambiar sesion_activa a True da paso al menu correspondiente al usuario logueado. Se utiliza capitalize para que el nombre de usuario se imprima con la primera letra mayúscula dando mayor seriedad.                
        else:
            print(f"Menu de {usuario_logueado.capitalize()}")
            print("1.- Buscar libros")
            print("2.- Realizar devolución")
            print("3.- Ver mis préstamos")
            print("4.- Ver catálogo") 
            print("5.- Cerrar sesión") 

            opcion = input(" Seleccione una opción: ")

            if opcion == "1":
                buscar_libros(usuario_logueado)


            elif opcion == "2":
                devolver_libro(usuario_logueado)
                

            elif opcion == "3":   #Se busca visualizar los préstamos, título y cantidad a través de los diccionarios creados para ellos.
                prestamos = usuarios[usuario_logueado]["prestamos"]
                print("----Mis préstamos----")
                if prestamos:
                 for i, (titulo,cant) in enumerate(prestamos.items(), 1):  #se listan de forma ordenada los items del deccionario a través del enumerate()
                    print(f"{i} .- Tienes {cant} ejemplares de {titulo}")
                else:
                    print("No tienes préstamos activos.")
                    
            elif opcion == "4":
                print("\n--- Catálogo de Libros Disponibles ---")
                print(f"{'Título':<35} | {'Autor':<25} | {'Stock':<5}") #se crea cabecera espaciada para obtener una visualización de los datos tipo tabla
                print("-" * 75)
                
                hay_libros = False
                for codigo, datos in libros.items():
                    # Solo mostramos los que tienen stock mayor a 0
                    if datos['stock'] > 0:
                        print(f"{datos['titulo']:<35} | {datos['autor']:<25} | {datos['stock']:<5}")
                        hay_libros = True
                
                if not hay_libros:
                    print("Lo sentimos, no hay libros con stock disponible en este momento.")
                
                #Se utiliza función recursiva calcular_stock_total para calcular la cantidad total de libros de la biblioteca
                solo_stocks = [datos['stock'] for datos in libros.values()]
                total = calcular_stock_total(solo_stocks)
                
                print("-" * 75)
                print(f"Total de ejemplares en la biblioteca: {total}")
                
            elif opcion == "5":
                sesion_activa = False
                usuario_logueado = None
                print("Cerrando sesión")
            
            else:
                print("Error, ingrese una opción válida") 

if __name__ == "__main__":
    principal()