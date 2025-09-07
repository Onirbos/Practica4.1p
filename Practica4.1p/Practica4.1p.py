import tkinter as tk
from tkinter import messagebox

### Funciones
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()

    genero = ""
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"

    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anios\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
    )

    with open("3O2024Datos.txt", "a") as archivo:
        archivo.write(datos + "\n\n")

    messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)
    limpiar_campos()


# Ventana principal
ventana = tk.Tk()
ventana.geometry("540x580")
ventana.title("Formulario Vr.03")
ventana.configure(bg="#e6f2ff")  # Fondo general suave

# Frame principal
frame = tk.Frame(ventana, bg="#ffffff", bd=3, relief=tk.RIDGE, padx=25, pady=25)
frame.pack(padx=20, pady=20, fill="both", expand=True)

# Variable RadioButton
var_genero = tk.IntVar()

# Funcion para crear campos con etiqueta y entrada
def crear_campo(texto):
    label = tk.Label(frame, text=texto, anchor="w", bg="#ffffff", font=("Arial", 11, "bold"))
    label.pack(fill="x", pady=(8,0))
    entry = tk.Entry(frame, width=45, bd=2, relief=tk.GROOVE, font=("Arial", 11))
    entry.pack(pady=(0,5))
    return entry

# Campos
tbNombre = crear_campo("Nombres:")
tbApellidos = crear_campo("Apellidos:")
tbTelefono = crear_campo("Telefono:")
tbEdad = crear_campo("Edad:")
tbEstatura = crear_campo("Estatura:")



# Género
lbGenero = tk.Label(frame, text="Genero:", anchor="w", bg="#ffffff", font=("Arial", 11, "bold"))
lbGenero.pack(fill="x")

rbHombre = tk.Radiobutton(frame, text="Hombre", variable=var_genero, value=1, bg="#ffffff", font=("Arial", 10))
rbHombre.pack(anchor="w", pady=(2,2))
rbMujer = tk.Radiobutton(frame, text="Mujer", variable=var_genero, value=2, bg="#ffffff", font=("Arial", 10))
rbMujer.pack(anchor="w", pady=(0,10))

# Frame para botones centrados
btn_frame = tk.Frame(frame, bg="#ffffff")
btn_frame.pack(pady=15)

btnBorrar = tk.Button(btn_frame, text="Borrar valores", width=20, command=borrar_fun, bg="#f2f2f2", font=("Arial", 11))
btnBorrar.pack(side="left", padx=10)

btnGuardar = tk.Button(btn_frame, text="Guardar", width=20, command=guardar_valores, bg="#c0ffc0", font=("Arial", 11))
btnGuardar.pack(side="right", padx=10)

ventana.mainloop()
