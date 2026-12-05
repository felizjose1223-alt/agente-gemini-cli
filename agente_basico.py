import os
import sys
import subprocess
import urllib.request
import urllib.parse
import ipaddress
import socket
from pathlib import Path
from datetime import datetime
from html.parser import HTMLParser

from dotenv import load_dotenv
from google import genai
from google.genai import types


# ============================================================
# CONFIGURACION GENERAL
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

MODEL = "gemini-3.5-flash-lite"
API_KEY = os.getenv("GEMINI_API_KEY")

MAX_FILE_SIZE = 1_000_000       # 1 MB
MAX_WEB_SIZE = 1_000_000        # 1 MB
SCRIPT_TIMEOUT = 30             # segundos

if not API_KEY:
    print("ERROR: No se encontro GEMINI_API_KEY en el archivo .env.")
    raise SystemExit(1)

try:
    client = genai.Client(api_key=API_KEY)
except Exception as error:
    print("No se pudo iniciar el cliente de Gemini:", error)
    raise SystemExit(1)


# ============================================================
# UTILIDADES DE SEGURIDAD
# ============================================================

def ruta_segura(ruta: str) -> Path:
    """Devuelve una ruta limitada a la carpeta del proyecto."""
    destino = (BASE_DIR / ruta).resolve()

    if not destino.is_relative_to(BASE_DIR):
        raise ValueError("Por seguridad, solo puedes acceder a archivos dentro del proyecto.")

    return destino


def validar_url_publica(url: str) -> str:
    """Acepta URLs HTTP/HTTPS publicas y bloquea destinos locales."""
    datos = urllib.parse.urlparse(url.strip())

    if datos.scheme not in ("http", "https") or not datos.hostname:
        raise ValueError("La URL debe comenzar con http:// o https://")

    host = datos.hostname.lower()

    if host in ("localhost", "localhost.localdomain"):
        raise ValueError("No se permiten direcciones locales.")

    try:
        direccion = ipaddress.ip_address(host)
        if not direccion.is_global:
            raise ValueError("No se permiten direcciones IP privadas o locales.")
    except ValueError as error:
        # Si el texto era una IP, conserva el rechazo anterior.
        if "No se permiten" in str(error):
            raise

    try:
        direcciones = socket.getaddrinfo(host, None)
        for resultado in direcciones:
            ip = ipaddress.ip_address(resultado[4][0])
            if not ip.is_global:
                raise ValueError("El dominio resuelve a una direccion privada o local.")
    except socket.gaierror:
        raise ValueError("No se pudo resolver el dominio de la URL.")

    return url.strip()


# ============================================================
# HERRAMIENTA: LEER ARCHIVOS
# ============================================================

def leer_archivo(ruta: str) -> str:
    """Lee el contenido de un archivo de texto dentro de la carpeta del proyecto."""
    try:
        archivo = ruta_segura(ruta)

        if not archivo.is_file():
            return "ERROR: El archivo no existe."

        if archivo.stat().st_size > MAX_FILE_SIZE:
            return "ERROR: El archivo supera el limite de 1 MB."

        return archivo.read_text(encoding="utf-8")

    except UnicodeDecodeError:
        return "ERROR: El archivo no parece ser un archivo de texto UTF-8."
    except Exception as error:
        return f"ERROR al leer el archivo: {error}"


# ============================================================
# HERRAMIENTA: CREAR Y GUARDAR ARCHIVOS
# ============================================================

def guardar_archivo(ruta: str, contenido: str) -> str:
    """Crea o reemplaza un archivo de texto dentro de la carpeta del proyecto."""
    try:
        archivo = ruta_segura(ruta)

        if len(contenido.encode("utf-8")) > MAX_FILE_SIZE:
            return "ERROR: El contenido supera el limite de 1 MB."

        archivo.parent.mkdir(parents=True, exist_ok=True)
        archivo.write_text(contenido, encoding="utf-8")

        return f"Archivo guardado correctamente: {archivo.relative_to(BASE_DIR)}"

    except Exception as error:
        return f"ERROR al guardar el archivo: {error}"


# ============================================================
# HERRAMIENTA: BUSCAR INFORMACION EN INTERNET
# ============================================================

def buscar_web(consulta: str) -> str:
    """Busca informacion actual en Internet usando Google Search de Gemini."""
    try:
        resultado = client.models.generate_content(
            model=MODEL,
            contents=(
                "Busca informacion actual en Internet sobre esta consulta: "
                f"{consulta}. Resume los hallazgos e incluye las fuentes o enlaces "
                "que aparezcan en los resultados."
            ),
            config=types.GenerateContentConfig(
                tools=[types.Tool(google_search=types.GoogleSearch())]
            ),
        )

        return resultado.text or "La busqueda no devolvio texto."

    except Exception as error:
        return f"ERROR durante la busqueda web: {error}"


# ============================================================
# HERRAMIENTA: LEER UNA PAGINA WEB MEDIANTE URL
# ============================================================

class ExtractorHTML(HTMLParser):
    """Extrae texto legible de una pagina HTML."""

    def __init__(self):
        super().__init__()
        self.partes = []
        self.omitir = 0

    def handle_starttag(self, tag, attrs):
        if tag.lower() in ("script", "style", "noscript", "svg"):
            self.omitir += 1

    def handle_endtag(self, tag):
        if tag.lower() in ("script", "style", "noscript", "svg") and self.omitir:
            self.omitir -= 1

    def handle_data(self, data):
        if not self.omitir:
            texto = data.strip()
            if texto:
                self.partes.append(texto)


def obtener_url(url: str) -> str:
    """Descarga y extrae el texto de una pagina web publica."""
    try:
        url = validar_url_publica(url)

        solicitud = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0 (compatible; AgenteGeminiCLI/1.0)"}
        )

        with urllib.request.urlopen(solicitud, timeout=15) as respuesta:
            tipo = respuesta.headers.get_content_type()

            if tipo not in ("text/html", "text/plain", "application/xhtml+xml"):
                return f"ERROR: El tipo de contenido {tipo} no es compatible."

            contenido = respuesta.read(MAX_WEB_SIZE + 1)

        if len(contenido) > MAX_WEB_SIZE:
            return "ERROR: La pagina supera el limite de descarga de 1 MB."

        texto = contenido.decode("utf-8", errors="replace")

        if tipo == "text/plain":
            return texto[:15000]

        extractor = ExtractorHTML()
        extractor.feed(texto)
        resultado = "\n".join(extractor.partes)

        return resultado[:15000] or "No se encontro texto legible en la pagina."

    except Exception as error:
        return f"ERROR al consultar la URL: {error}"


# ============================================================
# CHAT CON HERRAMIENTAS
# ============================================================

INSTRUCCIONES = """
Eres un asistente de IA que funciona dentro de un proyecto local de Python.
Responde en espanol, con claridad y de forma util.

Tienes herramientas para:
- Leer archivos de texto del proyecto.
- Crear o guardar archivos dentro de la carpeta del proyecto.
- Buscar informacion actual en Internet.
- Consultar el contenido de una URL publica.

Usa las herramientas cuando el usuario lo solicite o cuando sean necesarias.
Antes de guardar o reemplazar un archivo, asegúrate de que el usuario haya
pedido esa accion y de que la ruta sea clara.
No afirmes que has leido, buscado o guardado algo si la herramienta fallo.
No solicites ni reveles la API Key.
"""


def crear_chat():
    """Crea una conversacion nueva con las herramientas habilitadas."""
    return client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            system_instruction=INSTRUCCIONES,
            tools=[
                leer_archivo,
                guardar_archivo,
                buscar_web,
                obtener_url,
            ],
        ),
    )





# ============================================================
# COMANDO: GUARDAR HISTORIAL
# ============================================================

def guardar_historial():
    if not historial:
        print("No hay conversaciones para guardar.")
        return

    carpeta = BASE_DIR / "historial_chats"
    carpeta.mkdir(exist_ok=True)

    nombre = datetime.now().strftime("chat_%Y%m%d_%H%M%S.txt")
    archivo = carpeta / nombre

    archivo.write_text("\n\n".join(historial), encoding="utf-8")
    print(f"Conversacion guardada en: {archivo}")


# ============================================================
# COMANDO: EJECUTAR UN SCRIPT PYTHON
# ============================================================

def ejecutar_script(nombre: str):
    try:
        archivo = ruta_segura(nombre)

        if archivo.suffix.lower() != ".py":
            print("Solo puedes ejecutar archivos con extension .py.")
            return

        if not archivo.is_file():
            print("No se encontro ese archivo.")
            return

        confirmacion = input(
            f"Vas a ejecutar {archivo.name}. "
            "Ejecutar codigo puede modificar archivos del equipo. "
            "¿Deseas continuar? (s/n): "
        ).strip().lower()

        if confirmacion != "s":
            print("Ejecucion cancelada.")
            return

        resultado = subprocess.run(
            [sys.executable, str(archivo)],
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=SCRIPT_TIMEOUT,
        )

        if resultado.stdout:
            print("\n--- SALIDA DEL SCRIPT ---")
            print(resultado.stdout[:12000])

        if resultado.stderr:
            print("\n--- ERRORES DEL SCRIPT ---")
            print(resultado.stderr[:12000])

        print(f"\nCodigo de salida: {resultado.returncode}")

    except subprocess.TimeoutExpired:
        print(f"El script supero el limite de {SCRIPT_TIMEOUT} segundos.")
    except Exception as error:
        print(f"ERROR al ejecutar el script: {error}")


# ============================================================
# MENU DE AYUDA
# ============================================================

def mostrar_ayuda():
    print("""
COMANDOS DISPONIBLES

/ayuda       - Mostrar esta ayuda
/modelos     - Mostrar el modelo activo
/limpiar     - Reiniciar la conversacion
/guardar     - Guardar el historial del chat
/notepad     - Abrir el Bloc de notas
script <file> - Ejecutar un archivo Python del proyecto
/salir       - Cerrar el agente

Tambien puedes pedirle a Gemini que lea o cree archivos,
busque informacion en Internet o consulte una URL.
""")


# ============================================================
# BUCLE PRINCIPAL
# ============================================================

def iniciar_agente():
    global chat

    print("\n===================================")
    print("          AGENTE GEMINI CLI")
    print("===================================")
    print(f"Modelo activo: {MODEL}")
    print("Escribe /ayuda para ver los comandos.")
    print("")

    while True:
        try:
            pregunta = input("Tu: ").strip()

            if not pregunta:
                continue

            comando = pregunta.lower()

            if comando == "/salir":
                print("Cerrando agente. ¡Hasta luego!")
                break

            elif comando == "/ayuda":
                mostrar_ayuda()
                continue

            elif comando == "/modelos":
                print(f"Modelo activo: {MODEL}")
                continue

            elif comando == "/limpiar":
                chat = crear_chat()
                historial.clear()
                print("Conversacion reiniciada.")
                continue

            elif comando == "/guardar":
                guardar_historial()
                continue

            elif comando == "/notepad":
                if os.name == "nt":
                    subprocess.Popen(["notepad.exe"])
                    print("Bloc de notas abierto.")
                else:
                    print("Este comando esta disponible en Windows.")
                continue

            elif comando.startswith("script "):
                nombre_script = pregunta[7:].strip()
                if nombre_script:
                    ejecutar_script(nombre_script)
                else:
                    print("Uso: script nombre_del_archivo.py")
                continue

            try:
                respuesta = chat.send_message(pregunta)
                texto = respuesta.text or "Gemini no devolvio texto."

                print(f"\nGemini: {texto}\n")

                historial.append(f"Tu: {pregunta}")
                historial.append(f"Gemini: {texto}")

            except Exception as error:
                print(f"\nERROR al consultar Gemini: {error}\n")

        except KeyboardInterrupt:
            print("\nAgente interrumpido.")
            break

        except EOFError:
            print("\nEntrada finalizada. Cerrando agente.")
            break


if __name__ == "__main__":
    iniciar_agente()
chat = crear_chat()
historial = []