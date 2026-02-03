from modulos.gestion_datos import libros, usuarios
def buscar_libros(usuario_nombre):
   #Función que gestiona la búsqueda y préstamo de libros. 
    print("----Búsqueda y préstamo de libros----")
    #Captura y normalización de datos de entrada.
    busqueda = input("Ingrese el nombre o código del libro: ").strip().lower()
    encontrado = None
  #Se utiliza bucle for para iterar sobre el diccionario de libros y se almacena el resultado como tupla.  
    for codigo, datos in libros.items(): 
        if busqueda == codigo.lower() or busqueda == datos["titulo"].lower():
            encontrado = codigo, datos
            break
    
    if encontrado:
        codigo,datos = encontrado
        #Se usa condicional para imprimir los datos del libro encontrado si hay stock.
        if datos['stock'] > 0:
         print(f"Libro encontrado: {datos['titulo']}")
         print(f"Autor: {datos['autor']}; Género: {datos['genero']}; Stock: {datos['stock']}") 
         print("Libro disponible para préstamo")
         #Se trabaja con las excenpciones try-except en caso de que el usuario ingrese una entrada numérica
         try:
             cantidad = int(input("¿Cuantos ejemplares desea pedir?: "))
             
             if 0< cantidad <= datos['stock']:
                  opcion = input ("¿¿Confirmas el préstamo? (s/n): ").lower()
                  if opcion == 's':
                     titulo = datos["titulo"]
                     #Se actualizan datos del stock del inventario
                     datos['stock'] -= cantidad

                #Se gestiona la información de libros pedidos dentro del diccionario de usuarios.
                     if titulo in usuarios[usuario_nombre]["prestamos"]:
                      usuarios[usuario_nombre]["prestamos"][titulo] += cantidad
                     else:
                      usuarios[usuario_nombre]["prestamos"][titulo] = cantidad
                      print(f"Has pedido {cantidad} ejemplares de {titulo} con éxito")
                  else:
                     print("Préstamo cancelado")
             else:
                print("Cantidad inválida o superior al stock disponible")
         except ValueError:
                print("Por favor, ingresa un número entero.")
        else:
           print("Este libro no tiene stock disponible")  
    else:
       print("Libro no se encuentra en la base de datos")

       
def devolver_libro(usuario_nombre):
#Funcion que gestiona la devolución de ejemplares actualizando los registros de stock como del usuario.
    print("----Devolver libros----")

    mis_prestamos = usuarios[usuario_nombre]["prestamos"]
    
    if not mis_prestamos:
        print("No tienes libros en préstamo para devolver")
        return
    
    print(f"Tus préstamos actuales: {mis_prestamos}")
    # Se normaliza la entrada del usuario, para que sin importar como el usuario escriba 
    busqueda = input("Ingresa el nombre del libro a devolver: ").strip().lower()

    # Se busca la clave que tiene mayúsculas
    libro_real = None
    for titulo in mis_prestamos.keys():
        if titulo.lower() == busqueda:
            libro_real = titulo
            break

    # Se valida usando 'libro_real' que es la clave que está en diccionario
    if libro_real:
        try:
            cantidad_poseida = mis_prestamos[libro_real]
            print(f"Tienes {cantidad_poseida} ejemplares de '{libro_real}'")
            cantidad_devolver = int(input("¿Cuántos desea devolver?: "))

            if 0 < cantidad_devolver <= cantidad_poseida: # Se resta de los préstamos del usuario
                
                mis_prestamos[libro_real] -= cantidad_devolver # Si llega a 0, se elimina el libro de sus préstamos
                
                
                if mis_prestamos[libro_real] == 0:
                    del mis_prestamos[libro_real]
                
               
                for codigo, datos in libros.items():   # Se devuelve el stock al catálogo global
                    if libro_real.lower() == datos["titulo"].lower():
                        datos['stock'] += cantidad_devolver
                        break
                
                print(f"Has devuelto {cantidad_devolver} ejemplares de '{libro_real}' con éxito.")
            else:
                print(f"Cantidad no válida, sólo tienes {cantidad_poseida} ejemplares.")
        except ValueError:
            print("Error: Ingresa un número entero válido.")
    else:
        #Se usa "busqueda" para mostrarle al usuario lo que él escribió no coincide con los libros que tiene en préstamo
        print(f"Error: '{busqueda}' no coincide con tus libros en préstamo.")


def calcular_stock_total(lista_stocks): #Función recursiva para calcular el total de libros en stock. Si la lista está vacía, la suma es cero. En el caso contrario suma el primero y llama a la función con el resto de la lista.

    if not lista_stocks:
        return 0
    return lista_stocks[0] + calcular_stock_total(lista_stocks[1:])   
