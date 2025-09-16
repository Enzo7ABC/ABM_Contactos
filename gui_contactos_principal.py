from tkinter import *
from tkinter import messagebox
from Contactos import Contacto, GestorContactos  # Importamos nuestras clases

# Creamos la ventana principal
root = Tk()
root.title("Gestión de Contactos")
root.geometry("520x420")
root.resizable(False, False)

# Creamos el marco principal
miFrame = Frame(root)
miFrame.pack(padx=20, pady=20)

# Variables de entrada para los campos
nombre = StringVar()
apellido = StringVar()
telefono = StringVar()
email = StringVar()

# Etiquetas y campos de entrada
Label(miFrame, text="Nombre:").grid(row=0, column=0, sticky="e")
Entry(miFrame, textvariable=nombre, width=30).grid(row=0, column=1)

Label(miFrame, text="Apellido:").grid(row=1, column=0, sticky="e")
Entry(miFrame, textvariable=apellido, width=30).grid(row=1, column=1)

Label(miFrame, text="Teléfono:").grid(row=2, column=0, sticky="e")
Entry(miFrame, textvariable=telefono, width=30).grid(row=2, column=1)

Label(miFrame, text="Email:").grid(row=3, column=0, sticky="e")
Entry(miFrame, textvariable=email, width=30).grid(row=3, column=1)

# Botón para buscar contacto por email
Button(miFrame, text="Buscar", width=15, command=lambda: buscar_contacto()).grid(row=3, column=2, padx=5)

# Creamos el objeto gestor para manejar la base de datos
gestor = GestorContactos(r"C:\programando\ABM_Contactos\contactos.db")


# Función para limpiar los campos de entrada
def limpiar():
    nombre.set("")
    apellido.set("")
    telefono.set("")
    email.set("")

# Función para crear un nuevo contacto
def crear():
    if nombre.get() and apellido.get() and telefono.get() and email.get():
        contacto = Contacto(nombre.get(), apellido.get(), int(telefono.get()), email.get())
        gestor.insertar_contacto(contacto)
        gestor.guardar()
        messagebox.showinfo("Guardado", "Contacto creado correctamente.")
        limpiar()
    else:
        messagebox.showwarning("Campos vacíos", "Completá todos los campos.")

# Función para consultar todos los contactos
def consultar():
    registros = gestor.obtener_todos()
    texto = ""
    for r in registros:
        texto += f"ID: {r[0]} | {r[1]} {r[2]} | Tel: {r[3]} | Email: {r[4]}\n"
    messagebox.showinfo("Contactos registrados", texto if texto else "No hay contactos registrados.")

# Función para modificar un contacto
def modificar():
    if nombre.get() and apellido.get() and telefono.get() and email.get():
        gestor.actualizar_contacto(nombre.get(), apellido.get(), int(telefono.get()), email.get())
        gestor.guardar()
        messagebox.showinfo("Modificado", "Contacto actualizado.")
        limpiar()
    else:
        messagebox.showwarning("Campos vacíos", "Completá el mail para luego buscar y modificar.")

# Función para eliminar un contacto
def eliminar():
    if email.get():
        gestor.eliminar_contacto(email.get())
        gestor.guardar()
        messagebox.showinfo("Eliminado", "Contacto eliminado.")
        limpiar()
    else:
        messagebox.showwarning("Email vacío", "Ingresá el email del contacto a eliminar.")

# Función para buscar un contacto y cargar sus datos
def buscar_contacto():
    if email.get():
        resultado = gestor.buscar_contacto(email.get())
        if resultado:
            nombre.set(resultado[0])
            apellido.set(resultado[1])
            telefono.set(str(resultado[2]))
            messagebox.showinfo("Contacto encontrado", "Los datos fueron cargados en los campos.")
        else:
            messagebox.showwarning("No encontrado", "No se encontró ningún contacto con ese email.")
    else:
        messagebox.showwarning("Email vacío", "Ingresá un email para buscar el contacto.")
# Función para cerrar la conexión y salir del programa
def cerrar_y_salir():
    gestor.cerrar()
    root.quit()
    
# Botones para ejecutar cada función
Button(miFrame, text="Crear", width=15, command=crear).grid(row=4, column=0, pady=10)
Button(miFrame, text="Consultar", width=15, command=consultar).grid(row=4, column=1)
Button(miFrame, text="Modificar", width=15, command=modificar).grid(row=5, column=0)
Button(miFrame, text="Eliminar", width=15, command=eliminar).grid(row=5, column=1)
Button(miFrame, text="Salir", width=32, command=root.quit).grid(row=6, column=0, columnspan=2, pady=10)

# Ejecutamos la ventana principal
root.mainloop()
