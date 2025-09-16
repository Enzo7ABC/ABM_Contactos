import sqlite3   #Importa el módulo sqlite3, es una biblioteca   de Python para trabajar con bases de datos SQLite.

# crearmos la clase que representa un contacto individual. Definimos los atributos de un contacto, lo hacemos de esta manera
#para luego guardar los datos de una forma ordenada.  Es como el molde para crear contactos.  
class Contacto:
    def __init__(self, nombre, apellido, telefono, email):
        self.nombre = nombre
        self.apellido = apellido
        self.telefono = telefono
        self.email = email

""" Se define esta clase que será la encargada de gestionar la conexión con la base de datos y ejecutar todas 
    las operaciones SQL. Usamos asi para encapsula toda la lógica de la base de datos en un solo lugar y luego desde
    la interfaz gráfica podemos llamar a estos métodos para interactuar con la base de datos sin preocuparnos por los detalles
    de SQL. """
class GestorContactos:
    def __init__(self, ruta_bd):    # Conectamos con la base de datos SQLite
        self.conexion = sqlite3.connect(ruta_bd) # Genera una conexión con la base de datos SQLite ubicada en la ruta : parámetro (ruta_bd).
        self.cursor = self.conexion.cursor() # Crea un cursor para ejecutar comandos   SQL.

        # Creamos la tabla PERSONAS si no existe
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS PERSONAS (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                NOMBRE TEXT,
                APELLIDO TEXT,
                TELEFONO INTEGER,
                EMAIL TEXT UNIQUE
            )
        """)

        # Cargamos datos de ejemplo si la tabla está vacía
        self.cursor.execute("SELECT COUNT(*) FROM PERSONAS")  #Ejecuta una consulta SQL que cuenta cuántos registros hay en la tabla PERSONAS
        cantidad = self.cursor.fetchone()[0]  # fetchone() obtiene el primer resultado de la consulta, que en este caso es una tupla con un solo elemento (cantidad). [0] accede a ese elemento.
         # Si la tabla está vacía (cantidad es 0), se insertan datos iniciales
        if cantidad == 0:
            datos_iniciales = [
                ("Juan", "Perez", 123456789, "juanperez@gmail.com"),
                ("Ana", "Torres", 987654321, "anatorres@gmail.com"),
                ("Pedro", "Sanchez", 456123789, "pedrosanchez@gmail.com"),
                ("Lucia", "Gomez", 789456123, "luciagomez@gmail.com"),
                ("Marta", "Ruiz", 321654987, "martaruiz@gmail.com")
            ]
            self.cursor.executemany("INSERT INTO PERSONAS (NOMBRE, APELLIDO, TELEFONO, EMAIL) VALUES (?, ?, ?, ?)", datos_iniciales)
            self.conexion.commit()

    # Método para insertar un nuevo contacto
    def insertar_contacto(self, contacto):
        self.cursor.execute("INSERT INTO PERSONAS (NOMBRE, APELLIDO, TELEFONO, EMAIL) VALUES (?, ?, ?, ?)",
            (contacto.nombre, contacto.apellido, contacto.telefono, contacto.email))

    # Método para consultar todos los contactos
    def obtener_todos(self):
        self.cursor.execute("SELECT * FROM PERSONAS")
        return self.cursor.fetchall()

    # Método para modificar un contacto según el email
    def actualizar_contacto(self, nombre, apellido, telefono, email):
        self.cursor.execute("""
            UPDATE PERSONAS SET NOMBRE=?, APELLIDO=?, TELEFONO=?
            WHERE EMAIL=?
        """, (nombre, apellido, telefono, email))

    # Método para eliminar un contacto por email
    def eliminar_contacto(self, email):
        self.cursor.execute("DELETE FROM PERSONAS WHERE EMAIL=?", (email,))

    # Método para buscar un contacto por email
    def buscar_contacto(self, email):
        self.cursor.execute("SELECT NOMBRE, APELLIDO, TELEFONO FROM PERSONAS WHERE EMAIL=?", (email,))
        return self.cursor.fetchone()

    # Método para guardar los cambios en la base
    def guardar(self):
        self.conexion.commit()
