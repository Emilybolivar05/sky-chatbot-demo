from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from backend.chatbot import (
    obtener_respuesta
)


app = FastAPI(
    title="SANSA Virtual Assistant"
)


# ==========================
# ARCHIVOS ESTÁTICOS
# ==========================

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)



# ==========================
# MODELO DE DATOS
# ==========================

class Pregunta(BaseModel):

    mensaje: str



# ==========================
# PÁGINA PRINCIPAL
# ==========================

@app.get("/", response_class=HTMLResponse)
def inicio():

    with open(
        "templates/index.html",
        "r",
        encoding="utf-8"
    ) as archivo:

        return archivo.read()



# ==========================
# CHAT
# ==========================

@app.post("/chat")
def chat(pregunta: Pregunta):

    try:

        mensaje = pregunta.mensaje


        # 1. Buscar primero en la base de conocimiento rápida
        respuesta = obtener_respuesta(mensaje)

        if respuesta:

            return {
                "respuesta": respuesta
            }

        # Si no encontró nada
        return {
    "respuesta": [
        """
I couldn't find specific information about that yet ✈️

Would you like to know something else?
""",
        """
No encontré información específica sobre eso todavía ✈️

¿Te gustaría saber algo más?
"""
    ],
    "fallback": True
}

    except Exception as e:

        print("ERROR CHAT:", e)

        return {
            "respuesta": "Hubo un problema interno en SKY.",
            "fallback": True
        }