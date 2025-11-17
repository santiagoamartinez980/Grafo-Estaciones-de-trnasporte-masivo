import pandas as pd
from datetime import date
from openpyxl import Workbook
from openpyxl.utils import get_column_letter

# Crear nuevo libro de Excel
wb = Workbook()

# --- Hoja 1: Datos de autor/entrega ---
ws1 = wb.active
ws1.title = "Autor_entrega"

datos_autor = [
    ("Nombre del estudiante", "Sergio Alejandro Nieto Castellanos"),
    ("Número de matrícula / ID", "N/A"),
    ("Curso / Asignatura", "Estructuras de información"),
    ("Profesor/a", "Daniel Alejandro Moncada Beltrán"),
    ("Fecha de entrega", date.today().isoformat()),
    ("Título de la actividad", "Exploración de listas dobles y su implementación en distintos lenguajes"),
    ("Declaración de originalidad", "Declaro que el trabajo presentado es de mi autoría y cumple con las normas del curso.")
]

for i, (campo, valor) in enumerate(datos_autor, start=2):
    ws1[f"A{i}"] = campo
    ws1[f"B{i}"] = valor

# --- Hoja 2: Tabla de lenguajes y listas dobles ---
ws2 = wb.create_sheet("Listas Dobles")

# Encabezados
encabezados = [
    "Lenguaje",
    "Año de lanzamiento",
    "Soporte para listas dobles",
    "Características relevantes",
    "Ejemplo de implementación"
]
ws2.append(encabezados)

# Información ejemplo de lenguajes
lenguajes_info = [
    ("Ensamblador", 1949, "No nativo", "Se requiere manejo manual de memoria y punteros", "Manipulación con registros y direcciones"),
    ("C", 1972, "Sí (struct + punteros)", "Listas doblemente enlazadas mediante structs y malloc/free", "struct Nodo { int dato; Nodo* sig; Nodo* ant; };"),
    ("C++", 1985, "Sí (STL: list)", "Incluye std::list en la STL con soporte para iteradores", "std::list<int> lista;"),
    ("Java", 1995, "Sí (LinkedList)", "Clase LinkedList implementa lista doblemente enlazada", "LinkedList<Integer> lista = new LinkedList<>();"),
    ("Python", 1991, "No directa, pero collections.deque", "Deque implementa doble cola eficiente", "from collections import deque; d = deque();"),
    ("C#", 2000, "Sí (LinkedList<T>)", "Proporciona clase genérica LinkedList<T>", "LinkedList<int> lista = new LinkedList<int>();"),
    ("JavaScript", 1995, "No nativo", "Requiere implementación manual con objetos", "function Nodo(val){ this.val=val; this.prev=null; this.next=null;}"),
    ("Go", 2009, "Sí (container/list)", "Incluye paquete container/list con soporte para listas dobles", "l := list.New()"),
]

for fila in lenguajes_info:
    ws2.append(fila)

# --- Ajustar ancho de columnas automáticamente ---
def autofit_columns(ws):
    for col in ws.columns:
        max_length = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            try:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            except:
                pass
        ws.column_dimensions[col_letter].width = max_length + 2

autofit_columns(ws1)
autofit_columns(ws2)

# Guardar archivo
output_path = "/mnt/data/listas_dobles_completo.xlsx"
wb.save(output_path)
output_path
