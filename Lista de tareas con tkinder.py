import tkinter as tk
from tkinter import messagebox

# Lista donde se guardan las tareas
tareas = []

# Función para añadir tarea
def añadir_tarea(event=None):
    tarea = entrada_tarea.get()
    
    if tarea != "":
        tareas.append({"texto": tarea, "completada": False})
        actualizar_lista()
        entrada_tarea.delete(0, tk.END)
    else:
        messagebox.showwarning("Advertencia", "Escribe una tarea")

# Función para actualizar la lista visual
def actualizar_lista():
    lista_tareas.delete(0, tk.END)
    
    for tarea in tareas:
        if tarea["completada"]:
            lista_tareas.insert(tk.END, "✔ " + tarea["texto"])
        else:
            lista_tareas.insert(tk.END, tarea["texto"])

# Función para marcar como completada
def completar_tarea():
    try:
        indice = lista_tareas.curselection()[0]
        tareas[indice]["completada"] = True
        actualizar_lista()
    except:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")

# Función para eliminar tarea
def eliminar_tarea():
    try:
        indice = lista_tareas.curselection()[0]
        tareas.pop(indice)
        actualizar_lista()
    except:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")

# Función opcional: doble clic para completar
def doble_click(event):
    completar_tarea()

# ---------------- INTERFAZ ---------------- #

ventana = tk.Tk()
ventana.title("Lista de Tareas")
ventana.geometry("400x400")

# Campo de entrada
entrada_tarea = tk.Entry(ventana, width=30)
entrada_tarea.pack(pady=10)

# Permitir usar ENTER para añadir tarea
entrada_tarea.bind("<Return>", añadir_tarea)

# Botones
btn_añadir = tk.Button(ventana, text="Añadir Tarea", command=añadir_tarea)
btn_añadir.pack(pady=5)

btn_completar = tk.Button(ventana, text="Marcar como Completada", command=completar_tarea)
btn_completar.pack(pady=5)

btn_eliminar = tk.Button(ventana, text="Eliminar Tarea", command=eliminar_tarea)
btn_eliminar.pack(pady=5)

# Lista de tareas
lista_tareas = tk.Listbox(ventana, width=40, height=10)
lista_tareas.pack(pady=10)

# Evento doble clic
lista_tareas.bind("<Double-Button-1>", doble_click)

# Ejecutar la aplicación
ventana.mainloop()