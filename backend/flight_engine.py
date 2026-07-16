import json
from pathlib import Path
from backend.ia_engine import preguntar_ia
import re

BASE_DIR = Path(__file__).resolve().parent.parent

with open(
    BASE_DIR / "backend" / "routes.json",
    "r",
    encoding="utf-8"
) as archivo:
    rutas = json.load(archivo)


def parse_ruta(respuesta_ia):

    origen = "DESCONOCIDO"
    destino = "DESCONOCIDO"

    for linea in respuesta_ia.split("\n"):
        if "ORIGEN" in linea:
            origen = linea.split(":")[1].strip()

        if "DESTINO" in linea:
            destino = linea.split(":")[1].strip()

    return origen, destino


def buscar_vuelo(pregunta_usuario):

    # ==========================
    # 1. INTENTO SIN IA (RÁPIDO)
    # ==========================
    origen, destino = normalizar_mensaje(pregunta_usuario)

    # ==========================
    # 2. SI FALLA → USAR IA
    # ==========================
    if origen == None or destino == None:

        prompt = f"""
        Extrae:

        ORIGEN: ...
        DESTINO: ...

        Texto:
        {pregunta_usuario}
        """

        respuesta = preguntar_ia(prompt)

        origen, destino = parse_ruta(respuesta)

    # ==========================
    # 3. BUSCAR EN JSON
    # ==========================
    resultados = []

    for ruta in rutas:
        if (
            ruta["origen"].lower() == origen.lower()
            and ruta["destino"].lower() == destino.lower()
        ):
            resultados.append(ruta)

    return resultados if resultados else None

def normalizar_mensaje(mensaje: str):

    mensaje = mensaje.lower()

    # limpiar palabras basura
    mensaje = mensaje.replace("quiero", "")
    mensaje = mensaje.replace("viajar", "")
    mensaje = mensaje.replace("un vuelo", "")
    mensaje = mensaje.replace("vuelos", "")

    # detectar patrón: "de X a Y"
    match = re.search(r"de (.*?) a (.*)", mensaje)
    if match:
        origen = match.group(1).strip()
        destino = match.group(2).strip()
        return origen, destino

    # patrón alternativo: "X a Y"
    match = re.search(r"(.*?) a (.*)", mensaje)
    if match:
        origen = match.group(1).strip()
        destino = match.group(2).strip()
        return origen, destino

    return None, None