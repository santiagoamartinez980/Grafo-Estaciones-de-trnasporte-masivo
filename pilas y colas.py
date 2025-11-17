#pilas y colas

from collections import deque 
from tkinter import messagebox
import tkinter as tk

cola = deque()
contador = 1

def generarTurno():
    global contador
    turno = f"A{contador}"
    contador += 1
    return turno

def turnoEntrante(elemento):
    cola.append(elemento)
    print(f"Elemento {elemento} agregado a la cola.")

def turnoAtendido():
    if cola:
        elemento = cola.popleft()
        print(f"Elemento {elemento} eliminado de la cola.")
        return elemento
    else:
        print("La cola está vacía.")
        return None

def turnoCancelado(elemento):
    if elemento in cola:
        cola.remove(elemento)
        print(f"Turno {elemento} cancelado")
    else:
        print(f"Turno {elemento} no encontrado.")

def mostrarCola():
    print("Cola actual:", list(cola))

# ----- INTERFAZ TKINTER (SIN CAMBIAR LOS MÉTODOS DE ARRIBA) -----
def actualizarLista():
    listbox_turnos.delete(0, tk.END)
    for t in cola:
        listbox_turnos.insert(tk.END, t)

def generarTurnoGUI():
    turno = generarTurno()
    turnoEntrante(turno)
    lbl_turno_actual.config(text=f"Turno generado: {turno}")
    actualizarLista()

def atenderTurnoGUI():
    turno = turnoAtendido()
    if turno:
        lbl_turno_actual.config(text=f"Turno atendido: {turno}")
    else:
        lbl_turno_actual.config(text="No hay turnos por atender.")
    actualizarLista()

def cancelarTurnoGUI():
    turno = entry_cancelar.get().strip()
    if not turno:
        messagebox.showwarning("Advertencia", "Ingresa un turno para cancelar.")
        return
    turnoCancelado(turno)
    lbl_turno_actual.config(text=f"Turno {turno} cancelado (si existía).")
    entry_cancelar.delete(0, tk.END)
    actualizarLista()


# ----- CONFIGURACIÓN DE VENTANA -----
root = tk.Tk()
root.title("Gestión de Turnos (Cola)")
root.geometry("400x450")
root.config(bg="#f0f0f0")

# Etiquetas
lbl_titulo = tk.Label(root, text="Sistema de Turnos", font=("Arial", 16, "bold"), bg="#f0f0f0")
lbl_titulo.pack(pady=10)

lbl_turno_actual = tk.Label(root, text="Ningún turno generado", font=("Arial", 12), fg="blue", bg="#f0f0f0")
lbl_turno_actual.pack(pady=10)

# Botones principales
frame_botones = tk.Frame(root, bg="#f0f0f0")
frame_botones.pack(pady=10)

btn_generar = tk.Button(frame_botones, text="Generar Turno", command=generarTurnoGUI, width=15)
btn_generar.grid(row=0, column=0, padx=5, pady=5)

btn_atender = tk.Button(frame_botones, text="Atender Turno", command=atenderTurnoGUI, width=15)
btn_atender.grid(row=0, column=1, padx=5, pady=5)

# Cancelar turno
frame_cancelar = tk.Frame(root, bg="#f0f0f0")
frame_cancelar.pack(pady=10)
tk.Label(frame_cancelar, text="Cancelar turno:", bg="#f0f0f0").grid(row=0, column=0, padx=5)
entry_cancelar = tk.Entry(frame_cancelar)
entry_cancelar.grid(row=0, column=1, padx=5)
btn_cancelar = tk.Button(frame_cancelar, text="Cancelar", command=cancelarTurnoGUI)
btn_cancelar.grid(row=0, column=2, padx=5)

# Lista de turnos
tk.Label(root, text="Turnos en espera:", bg="#f0f0f0").pack(pady=5)
listbox_turnos = tk.Listbox(root, width=30, height=10)
listbox_turnos.pack()

root.mainloop()