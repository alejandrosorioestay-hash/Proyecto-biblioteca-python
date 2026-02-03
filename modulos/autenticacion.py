from modulos.gestion_datos import usuarios
#verificar si el nombre de usuario está vacío o ya existe. Se utiliza bucle while true para que el programa no continúe si el usuario ya existe.
def verificacion_registro():
  while True:
    nombre = input("Ingrese su nombre de usuario: ").strip().lower()
    if not nombre:
        print("Por favor ingrese un nombre")
        continue
    if nombre in usuarios:
        print(f"El nombre de usuario {nombre} ya extiste")
        continue
    return nombre

#ingresar nuevo usuario con rol y estructura de préstamos.
def registro_usuario():
    print("--- Iniciando registro de nuevo usuario")
    nuevo_nombre = verificacion_registro()
    #Se utiliza el bluce while true para que en caso de que la contraseña sea muy corta se vuelva a ejecutar y pida la contraseña nuevamente
    while True:
      password = input("Ingrese un password de mínimo 4 caracteres: ")
      if len(password) >= 4:
        break
      print("La contraseña es muy corta")
#Se gestiona la creación del nuevo usuario a través de diccionarios lo que facilita el acceso clave-valor. 
#En préstamos se utiliza un diccionario vacío para gestionar la cantidad de libros pedidos.
    usuarios [nuevo_nombre] = {
      "password": password,
      "rol": "lector",
      "prestamos": {}    
      }
    print(f"Usuario {nuevo_nombre} ha sido creado con éxito")

def login():
#Se verifican las credenciales de usuario y activa sesión. Se verifica que el nombre y password ingresado coincida con la del usuario registrado.
    print("----Inicio de sesión----")
    nombre_usuario = input("Ingrese nombre de usuario: ")
    password_usuario = input("Ingrese su password: ")
    if nombre_usuario in usuarios and usuarios[nombre_usuario]["password"] == password_usuario:
        print(f"Bienvenido {nombre_usuario}, haz iniciado sesión correctamente")
        return nombre_usuario, usuarios[nombre_usuario]["rol"]
    else:
        print("Nombre o contraseña incorrectos")
        return None,None
    