#Modulo para realizar la gestión de datos
#Diccionario de libros.
#Se trata de diccionarios anidados. Se utiliza como clave el ISBN que es el código numérico y cada valor es otro diccionario que guarda los datos de cada libro.
libros = {
    "978-01": {"titulo": "Cien años de soledad", "autor": "Gabriel García Márquez", "genero": "Ficción", "stock": 5},
    "978-02": {"titulo": "Breve historia del tiempo", "autor": "Stephen Hawking", "genero": "Ciencia", "stock": 2},
    "978-03": {"titulo": "El código Da Vinci", "autor": "Dan Brown", "genero": "Misterio", "stock": 3},
    "978-04": {"titulo": "1984", "autor": "George Orwell", "genero": "Distopía", "stock": 4},
    "978-05": {"titulo": "El Principito", "autor": "Antoine de Saint-Exupéry", "genero": "Infantil", "stock": 10},
    "978-06": {"titulo": "Rayuela", "autor": "Julio Cortázar", "genero": "Ficción", "stock": 3},
    "978-07": {"titulo": "Cosmos", "autor": "Carl Sagan", "genero": "Ciencia", "stock": 2},
    "978-08": {"titulo": "Orgullo y Prejuicio", "autor": "Jane Austen", "genero": "Romance", "stock": 6},
    "978-09": {"titulo": "El Hobbit", "autor": "J.R.R. Tolkien", "genero": "Fantasía", "stock": 8},
    "978-10": {"titulo": "Crónica de una muerte anunciada", "autor": "Gabriel García Márquez", "genero": "Ficción", "stock": 4},
    "978-11": {"titulo": "Fahrenheit 451", "autor": "Ray Bradbury", "genero": "Distopía", "stock": 3},
    "978-12": {"titulo": "Sapiens", "autor": "Yuval Noah Harari", "genero": "Historia", "stock": 5},
    "978-13": {"titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes", "genero": "Clásico", "stock": 2},
    "978-14": {"titulo": "Drácula", "autor": "Bram Stoker", "genero": "Terror", "stock": 4},
    "978-15": {"titulo": "El resplandor", "autor": "Stephen King", "genero": "Terror", "stock": 3},
    "978-16": {"titulo": "La ciudad y los perros", "autor": "Mario Vargas Llosa", "genero": "Ficción", "stock": 5},
    "978-17": {"titulo": "Guns, Germs, and Steel", "autor": "Jared Diamond", "genero": "Historia", "stock": 2},
    "978-18": {"titulo": "El Aleph", "autor": "Jorge Luis Borges", "genero": "Ficción", "stock": 6},
    "978-19": {"titulo": "Harry Potter y la piedra filosofal", "autor": "J.K. Rowling", "genero": "Fantasía", "stock": 12},
    "978-20": {"titulo": "Dune", "autor": "Frank Herbert", "genero": "Ciencia Ficción", "stock": 7}
}
#Diccionario de usuarios.
#Cada usuario es una clave única, y como valores hay un nuevos diccionarios que gestionan el password, rol y préstamos dentro del que hay un nuevo diccionario que se encarga de libro y cantidad pedida. 
usuarios = {
    "admin" : {"password": "1234", "rol":"administrador", "prestamos":{}},
    "estudiante01" : {"password": "a1b2", "rol":"lector", "prestamos":{}}
}

