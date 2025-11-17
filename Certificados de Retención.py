# generar_certificados.py
import pandas as pd
from docx import Document
import re
from num2words import num2words
import os
import subprocess
import sys

try:
    from docx2pdf import convert as docx2pdf_convert
    DOCX2PDF_AVAILABLE = True
except Exception:
    DOCX2PDF_AVAILABLE = False

# ---------- Config ----------
EXCEL_PATH = r"D:\LISS\+APLICATIVOS\Certificados de Retención.xlsx"         # tu archivo Excel
SHEET_NAME = None                 # None para primer sheet o "Sheet1"
TEMPLATE_DOCX = r"D:\LISS\+APLICATIVOS\CERTIFICADO DE RETENCIÓN EN LA FUENTE_(2025).docx"  # tu plantilla con placeholders {{NOMBRE}}, etc.
OUT_DIR = "certificados_generados"
CONVERT_TO_PDF = True             # intentar convertir a PDF si es posible
# ---------------------------

os.makedirs(OUT_DIR, exist_ok=True)

def parse_valores_cell(cell):
    """
    Permite varios formatos:
    - número (int/float)
    - string con separadores ; , | o espacios: "1000;2000" -> suma 3000
    - string con formato moneda "$1.000.000" -> limpia símbolos y suma
    """
    if pd.isna(cell):
        return 0.0
    if isinstance(cell, (int, float)):
        return float(cell)
    s = str(cell).strip()
    if s == "":
        return 0.0
    # reemplazar separadores comunes y limpiar símbolos
    parts = re.split(r'[;,|/]', s)
    total = 0.0
    for p in parts:
        p = p.strip()
        if p == "":
            continue
        # eliminar símbolos monetarios y puntos de miles
        p = re.sub(r'[^\d\-\.,]', '', p)
        # normalizar coma decimal a punto si aplica (ej "1.234,56")
        if p.count(',') == 1 and p.count('.') >= 1:
            # posible formato europeo "1.234,56" -> remove dots, comma->dot
            p = p.replace('.', '').replace(',', '.')
        else:
            p = p.replace(',', '')
        try:
            total += float(p)
        except:
            # si no se puede parsear, ignora
            pass
    return total

def format_currency(n):
    # formato simple con separador de miles
    return "${:,.0f}".format(n).replace(",", ".")

def num_to_spanish_words(n):
    # num2words en español, agregar "PESOS MONEDA CORRIENTE" tal como en tu ejemplo
    entero = int(round(n))
    words = num2words(entero, lang='es')
    words = words.upper()
    return f"{words} PESOS MONEDA CORRIENTE"

def replace_placeholder_in_paragraph(paragraph, placeholder, new_text):
    """Reemplaza placeholders en paragraph manejando runs divididos."""
    if placeholder not in paragraph.text:
        return
    # reconstruir runs: sencillo y robusto -> reemplazar en text completo y luego reconstruir
    full = paragraph.text
    new_full = full.replace(placeholder, new_text)
    # eliminar runs actuales y escribir nuevo texto en un solo run
    for run in paragraph.runs:
        run.text = ""
    paragraph.runs[0].text = new_full

def replace_in_table(table, placeholder, new_text):
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                replace_placeholder_in_paragraph(paragraph, placeholder, new_text)

def replace_all(doc, placeholder, new_text):
    # párrafos
    for p in doc.paragraphs:
        replace_placeholder_in_paragraph(p, placeholder, new_text)
    # tablas
    for table in doc.tables:
        replace_in_table(table, placeholder, new_text)
    # headers & footers
    try:
        for section in doc.sections:
            header = section.header
            for p in header.paragraphs:
                replace_placeholder_in_paragraph(p, placeholder, new_text)
            footer = section.footer
            for p in footer.paragraphs:
                replace_placeholder_in_paragraph(p, placeholder, new_text)
    except Exception:
        pass

def convert_docx_to_pdf(input_path, output_path):
    # intenta docx2pdf (requiere Word/Windows/Mac), si no disponible intenta libreoffice
    if DOCX2PDF_AVAILABLE:
        try:
            # docx2pdf can accept (input, output) if output is dir or file
            docx2pdf_convert(input_path, output_path)
            return True
        except Exception as e:
            print("docx2pdf falló:", e)
    # intentar libreoffice (soffice) -- funciona en Linux headless si está instalado
    try:
        subprocess.run([
            "soffice", "--headless", "--convert-to", "pdf", "--outdir",
            os.path.dirname(output_path), input_path
        ], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # soffice guarda con mismo nombre pero .pdf en la carpeta
        return True
    except Exception as e:
        print("Conversión con libreoffice falló (o no instalado):", e)
    return False

# ---------- lectura Excel ----------
df = pd.read_excel(EXCEL_PATH, sheet_name=0)

# normalizar nombres de columnas a mayúsculas y sin espacios alrededor
df.columns = [c.strip() for c in df.columns]

# columnas usadas (suponemos que están; si no, el script intenta seguir con valores vacíos)
# Recomendadas: NOMBRE_DEL_CONTRIBUYENTE (o NOMBRE), NIT, BASE, VALOR, FECHA_EXPEDICION, etc.
# Buscamos columnas por nombres comunes:
def find_col(df, names):
    for n in names:
        for c in df.columns:
            if c.strip().upper() == n.strip().upper():
                return c
    return None

col_nombreC = find_col(df, ["NOMBRE DEL CONTRIBUYENTE", "NOMBRE", "NOMBRE_CONTRIBUYENTE"])
col_nombre = find_col(df, ["RAZON SOCIAL", "RAZÓN SOCIAL DEL RETENEDOR", "NOMBRE_RETENEDOR"])
col_nit = find_col(df, ["NIT", "NIT RETENEDOR"])
col_nitc = find_col(df, ["NITC", "NIT CONTRIBUYENTE"])
col_base = find_col(df, ["BASE"])
col_valor = find_col(df, ["VALOR"])
col_fecha_exped = find_col(df, ["FECHA DE EXPEDICIÓN", "FECHA_EXPEDICION", "FECHA"])
col_direccion = find_col(df, ["DIRECCIÓN", "DIRECCION"])
col_concepto = find_col(df, ["CONCEPTO"])


if col_valor is None:
    print("Advertencia: no se encontró columna 'VALOR' — totalizaré como 0 para cada fila.")

# ---------- generar por fila ----------
for idx, row in df.iterrows():
    doc = Document(TEMPLATE_DOCX)
    # obtener valores (si no existe columna, dejar vacío o 0)
    nombreC = str(row[col_nombreC]) if col_nombreC else ""
    nombre = str(row[col_nombre]) if col_nombre else ""
    nit = str(row[col_nit]) if col_nit else ""
    nitc = str(row[col_nitc]) if col_nitc else ""
    base = row[col_base] if col_base in row.index else ""
    fecha_exped = str(row[col_fecha_exped]) if col_fecha_exped else ""
    direccion = str(row[col_direccion]) if col_direccion else ""
    concepto = str(row[col_concepto]) if col_concepto else ""

    # calcular total de VALOR según lo explicado
    total_val = parse_valores_cell(row[col_valor]) if col_valor else 0.0

    total_fmt = format_currency(total_val)
    total_letras = num_to_spanish_words(total_val)

    # Diccionario de reemplazos: añade/ajusta según tu plantilla
    replacements = {
        "{{NOMBREC}}": nombreC,
        "{{NOMBRE}}": nombre,
        "{{NIT}}": nit,
        "{{NITC}}": nitc,
        "{{DIRECCION}}": direccion,
        "{{CONCEPTO}}": concepto,
        "{{BASE}}": format_currency(base) if (not pd.isna(base) and isinstance(base, (int,float))) else str(base),
        "{{VALOR}}": format_currency(row[col_valor]) if (col_valor and isinstance(row[col_valor], (int,float))) else str(row[col_valor]) if col_valor else "",
        "{{TOTAL_RETENCION}}": total_fmt,
        "{{TOTAL_EN_LETRAS}}": total_letras,
        "{{FECHA DE EXPEDICION}}": fecha_exped,

    }

    for ph, val in replacements.items():
        replace_all(doc, ph, val)

    # nombre de archivo seguro
    safe_name = re.sub(r'[^A-Za-z0-9_\-]', ' ', nombreC)[:40] if nombreC else f"fila_{idx}"
    out_docx = os.path.join(OUT_DIR, f"CERTIFICADO DE RETENCIÓN EN LA FUENTE_{safe_name}(2025).docx")
    doc.save(out_docx)
    print("Guardado:", out_docx)

    if CONVERT_TO_PDF:
        out_pdf = os.path.join(OUT_DIR, f"CERTIFICADO DE RETENCIÓN EN LA FUENTE_{safe_name}(2025).pdf")
        ok = convert_docx_to_pdf(out_docx, out_pdf)
        if ok:
            print("PDF creado:", out_pdf)
        else:
            print("No se pudo convertir a PDF automáticamente. Se generó el .docx; convierte a PDF manualmente si lo necesitas.")
