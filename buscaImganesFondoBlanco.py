import webbrowser
import time
import urllib.parse

# 🔢 Lista de nombres o temas que quieres buscar
nombres = [
    "AMDRyzen33100",
    "AMDRyzen33300X",
    "AMDRyzen53600",
    "AMDRyzen55600",
    "AMDRyzen73700X",
    "AMDRyzen73800XT",
    "AMDRyzen93900X",
    "AMDRyzen93950X",
    "AMDRyzen75700G",
    "AMDRyzen54600G"
]






# 🌐 Motor de búsqueda (Bing imágenes en este caso)
base_url = "https://www.google.com/search?tbm=isch&q="


# 💻 Ruta del navegador Edge (en Windows suele detectarse automáticamente)
# Si no se abre, puedes especificar el ejecutable manualmente, por ejemplo:
# webbrowser.register('edge', None, webbrowser.BackgroundBrowser(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"))
# y luego usar: webbrowser.get('edge').open(url)

print("🖥️ Abriendo búsquedas en Microsoft Edge...\n")

for nombre in nombres:
    query = urllib.parse.quote(nombre)
    url = base_url + query
    webbrowser.get(using='windows-default').open_new_tab(url)
    print(f"🔎 Abriendo búsqueda de: {nombre}")
    time.sleep(2)  # pausa entre pestañas

print("\n✅ Todas las búsquedas fueron abiertas en Edge.")
