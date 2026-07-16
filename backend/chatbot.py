from backend.kb_engine import buscar_kb


def obtener_respuesta(pregunta_usuario):

    print("ENTRO A CHATBOT.PY")
    print("PREGUNTA RECIBIDA:", pregunta_usuario)

    respuesta = buscar_kb(pregunta_usuario)

    print("RESPUESTA KB:", respuesta)

    if respuesta:
        return respuesta

    return None