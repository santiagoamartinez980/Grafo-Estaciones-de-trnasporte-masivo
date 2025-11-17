from PIL import Image
import os

def redimensionar_y_convertir_imagen(ruta_imagen, ancho, alto, carpeta_destino, formato):
    os.makedirs(carpeta_destino, exist_ok=True)

    try:
        # Abrir imagen con PIL (soporta GIF, AVIF, PNG, etc.)
        img = Image.open(ruta_imagen)

        # Convertir a RGB si es necesario (por ejemplo, para PNGs con transparencia o GIFs)
        if img.mode in ("P", "RGBA", "LA"):
            img = img.convert("RGB")

        # Redimensionar
        img_redimensionada = img.resize((ancho, alto))

        # Guardar como PNG
        nombre_base = os.path.splitext(os.path.basename(ruta_imagen))[0]
        ruta_salida = os.path.join(carpeta_destino, f"{nombre_base}_resized.png")
        img_redimensionada.save(ruta_salida, format=formato)
        print("")
        print(ruta_salida)
        print("")

        print(f"✅ Imagen guardada como: {ruta_salida}")
        
    except Exception as e:
        print(f"❌ Error al procesar la imagen: {e}")



# Ruta de la imagen original (puede ser GIF, AVIF, etc.)
ruta_imagen = "C:/Users/Alejandro/Pictures/Saved Pictures/Imagen de WhatsApp 2025-05-19 a las 11.18.50_848f6c55.jpg"

# Dimensiones deseadas
nuevo_ancho = 100
nuevo_alto = 100

# Carpeta donde guardar la nueva imagen
carpeta_salida = "C:/Users/Alejandro/Documents/NetBeansProjects/Gestor_Campos_Deportivos/src/img/"

formato = "PNG"  # Formato de salida (puede ser PNG, JPEG, etc.)
# Llamar a la función
redimensionar_y_convertir_imagen(ruta_imagen, nuevo_ancho, nuevo_alto, carpeta_salida, formato)


