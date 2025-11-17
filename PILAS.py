import tkinter as tk
from tkinter import messagebox

# 1. Definición de la clase Pila para manejar los colores
class PilaColores:
    def __init__(self):
        self.pila = []

    def apilar(self, color):
        """Agrega un color a la parte superior de la pila."""
        self.pila.append(color)

    def desapilar(self):
        """Remueve y retorna el color de la parte superior de la pila."""
        if not self.esta_vacia():
            return self.pila.pop()
        return None

    def ver_tope(self):
        """Retorna el color de la parte superior de la pila sin removerlo."""
        if not self.esta_vacia():
            return self.pila[-1]
        return None

    def esta_vacia(self):
        """Verifica si la pila está vacía."""
        return len(self.pila) == 0
        
    def __str__(self):
        """Representación en cadena de la pila."""
        return str(self.pila)

# 2. Configuración de la interfaz gráfica Tkinter
def obtener_colores_seleccionados():
    """Toma los colores seleccionados del Listbox y los apila."""
    indices_seleccionados = listbox_colores.curselection()
    if not indices_seleccionados:
        messagebox.showwarning("Advertencia", "Por favor, selecciona al menos un color.")
        return

    # Apila los colores seleccionados en el orden en que fueron seleccionados
    for index in indices_seleccionados:
        color = listbox_colores.get(index)
        pila_colores.apilar(color)

    actualizar_visualizacion()

def desapilar_color():
    """Remueve el color de la parte superior de la pila y actualiza la visualización."""
    color_removido = pila_colores.desapilar()
    if color_removido:
        print(f"Color desapilado: {color_removido}")
    else:
        print("La pila está vacía.")
    
    actualizar_visualizacion()

def actualizar_visualizacion():
    """Actualiza los Label con los colores de la pila para mostrarlos de forma apilada."""
    # Limpia los labels anteriores
    for widget in frame_visualizacion.winfo_children():
        widget.destroy()

    # Muestra los colores de la pila de forma apilada, del último al primero
    # para que se visualice correctamente de arriba a abajo.
    if not pila_colores.esta_vacia():
        colores_en_pila = pila_colores.pila[::-1] # Invertir para visualización
        for color in colores_en_pila:
            tk.Label(
                frame_visualizacion,
                text=color,
                bg=color.lower(), # Usar el nombre del color para el fondo
                fg="white" if color in ["Azul", "Morado"] else "black",
                relief=tk.RAISED,
                font=("Arial", 12),
                width=20,
                pady=5
            ).pack(pady=2, padx=10)
    else:
        tk.Label(
            frame_visualizacion,
            text="La pila está vacía",
            font=("Arial", 12, "italic"),
            fg="gray"
        ).pack(pady=10, padx=10)


# 3. Creación de la ventana principal y los widgets
ventana = tk.Tk()
ventana.title("Selección Múltiple y Pila de Colores")
ventana.geometry("600x450")

pila_colores = PilaColores()
opciones_colores = ["Rojo", "Verde", "Azul", "Amarillo", "Morado", "Naranja"]

# Frame para el Listbox y los controles
frame_controles = tk.Frame(ventana)
frame_controles.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.Y)

tk.Label(frame_controles, text="Selecciona varios colores:", font=("Arial", 10, "bold")).pack()

listbox_colores = tk.Listbox(frame_controles, selectmode=tk.MULTIPLE, height=6)
for opcion in opciones_colores:
    listbox_colores.insert(tk.END, opcion)
listbox_colores.pack(pady=5)

boton_apilar = tk.Button(frame_controles, text="Apilar colores", command=obtener_colores_seleccionados)
boton_apilar.pack(pady=5)

boton_desapilar = tk.Button(frame_controles, text="Desapilar color", command=desapilar_color)
boton_desapilar.pack(pady=5)

# Frame para la visualización de la pila
frame_visualizacion = tk.Frame(ventana, bg="lightgray", bd=2, relief=tk.GROOVE)
frame_visualizacion.pack(side=tk.RIGHT, padx=10, pady=10, fill=tk.BOTH, expand=True)

tk.Label(frame_visualizacion, text="Pila de Colores", font=("Arial", 12, "bold"), bg="lightgray").pack(pady=5)

# Inicializar la visualización
actualizar_visualizacion()

ventana.mainloop()