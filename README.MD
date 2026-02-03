Sistema de Gestión de Biblioteca - Python

Descripción del proyecto
Este es un sistema modular desarrollado en Python para gestionar el prestamo y devolución de libros de una biblioteca virtual. En este se permite a alos usurios registrarse, inicir sesión, buscar libros, realizar préstamos y devoluciones considerando los stocks disponibles. 

Funcionalidades
-Autenticación: Se incorpora el registro de nuevos usuarios y un sistema de inicio de sesión para cada usuario registrado.
-Gestión de préstamos: Cada usuarios registrado puede buscar libros por nombre o código actualizando los stock con cada pedido.
-Gestión de devoluciones: Se implementa sistema que permite devolver los ejemplares de forma individual o según la cantidad que el usuario desee devolver en el caso de pedir más de uno.
-Catálogo actualizad: El usuario puede acceder al catalogo actualizado de los libros con stock disponible.

Estructuras de datos
- Diccionarios: Se utilizan para almacenar datos de libros, de perfiles y préstamos de usuarios. Con ello se facilita su acceso a través de claves.
-Listas: Se usan para datos dinámicos como por ejemplo el cálculo del stock total el cual va cambiando en la medida que se realizan préstamos o devoluciones.
-Tuplas: Se usan para poder buscar datos inmutables como los géneros.

Estructura de código
El código esta organizado de forma modular:
main.py: Es el punto e entrada del programa que permite gestionar el menú principal
Módulos: Dentro de la carpera módulos/:
-Autenticación: Lógica para registro y validación de usuarios para iniciar sesión.
-Gestion_datos.py: Base de datos, aquí se encuentran los diccionarios de libros y usuarios. Estos son dinámicos ya que van cambiando en la medida que se registran usuarios o se piden y devuelven libros.
-Biblioteca.py: Se desarrollan las funciones de búsqueda, préstamo y devolución de libros con el respectivo stock.
-Menu.py: Se desarrollan funciones para visualizar el menú principal. 