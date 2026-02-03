def menu_principal():
    #Funcion que gestiona las opciones iniciales de ingreso a la plataforma para que usuario se registre e inicie sesión
    print("---- Bienvenido al sistema de Bibliotecas -----")
    print("1.- Registrarse")
    print("2.- Iniciar sesión")
    print("3.- Salir")

def leer_int(texto):
#Funcion que se encarga de que usuario ingrese un número entero como opción. Utiliza try-except para manejar las excepciones en caso de que el usuario ingrese otros carácteres.
    while True:
        try:
            return int(input(texto))
        except ValueError:
            print("Error: Ingrese un entero")