from pathlib import Path


# =========================
# CARGAR KNOWLEDGE BASE BILINGÜE
# =========================

BASE_DIR = Path(__file__).resolve().parent


with open(
    BASE_DIR / "knowledge_base_bilingue.txt",
    "r",
    encoding="utf-8"
) as archivo:

    contenido = archivo.read()



# =========================
# OBTENER RESPUESTAS
# =========================

def obtener_respuestas():

    respuestas = []

    categoria_actual = None

    pregunta_es = None
    pregunta_en = None
    respuesta_es = None
    respuesta_en = None

    tipo_actual = None


    for linea in contenido.splitlines():

        linea = linea.strip()


        if not linea:
            continue


        # Detectar categoría
        if linea.startswith("CATEGORIA:"):

            categoria_actual = linea.replace(
                "CATEGORIA:",
                ""
            ).strip()


        # Detectar campos
        elif linea == "PREGUNTA_ES:":

            tipo_actual = "pregunta_es"


        elif linea == "PREGUNTA_EN:":

            tipo_actual = "pregunta_en"


        elif linea == "RESPUESTA_ES:":

            tipo_actual = "respuesta_es"


        elif linea == "RESPUESTA_EN:":

            tipo_actual = "respuesta_en"


        # Guardar contenido según el campo actual
        elif tipo_actual == "pregunta_es":

            pregunta_es = linea
            tipo_actual = None


        elif tipo_actual == "pregunta_en":

            pregunta_en = linea
            tipo_actual = None


        elif tipo_actual == "respuesta_es":

            respuesta_es = linea
            tipo_actual = None


        elif tipo_actual == "respuesta_en":

            respuesta_en = linea


            # Cuando termina RESPUESTA_EN se guarda la pregunta completa

            if (
                categoria_actual
                and pregunta_es
                and pregunta_en
                and respuesta_es
                and respuesta_en
            ):

                respuestas.append({

                    "categoria": categoria_actual,

                    "pregunta_es": pregunta_es,

                    "pregunta_en": pregunta_en,

                    "respuesta_es": respuesta_es,

                    "respuesta_en": respuesta_en

                })


            # Reiniciar para la siguiente pregunta

            pregunta_es = None
            pregunta_en = None
            respuesta_es = None
            respuesta_en = None

            tipo_actual = None


    return respuestas

def buscar_kb(pregunta_usuario):

    datos = obtener_respuestas()

    import re 

    pregunta_usuario = pregunta_usuario.lower()

    pregunta_usuario = re.sub(
    r'[^\w\s]',
    '',
    pregunta_usuario
    )

    # Detectar idioma
    palabras_ingles = [
    "can",
    "what",
    "where",
    "when",
    "how",
    "do",
    "does",
    "did",
    "is",
    "are",
    "the",
    "my",
    "with",
    "i",
    "you",
    "your",
    "need",
    "documents",
    "document",
    "passport",
    "identity",
    "travel",
    "flight",
    "allowed"
]

    ingles = any(
    palabra in pregunta_usuario.split()
    for palabra in palabras_ingles
    )

    print("PREGUNTA:", pregunta_usuario)
    print("INGLES:", ingles)

    # Palabras clave por categoría

    palabras_mascota = [
        "mascota",
        "perro",
        "gato",
        "pet",
        "dog",
        "pets",
        "animals",
        "cat"
    ]


    palabras_equipaje = [
        "equipaje",
        "maleta",
        "bolso",
        "baggage",
        "luggage",
        "carry",
        "bags",
        "bag",
        "carry-on",
        "checked"
    ]


    palabras_documentos = [
        "documento",
        "documentos",
        "cedula",
        "pasaporte",
        "identificacion",
        "passport",
        "identity",
        "documents"
    ]
    
    palabras_cancelaciones = [
    "cancelar",
    "cancelacion",
    "cancelación",
    "reembolso",
    "refund",
    "cancel",
    "change",
    "cambio",
    "weather",
    "clima",
    "delay",
    "retraso",
    "noshow",
    "no-show"
    ]

    palabras_pasajeros = [
    "bebé",
    "bebe",
    "infante",
    "niño",
    "niños",
    "menor",
    "embarazada",
    "embarazo",
    "pregnant",
    "baby",
    "child",
    "children",
    "infant"
    ]

    palabras_servicios = [
    "deportivo",
    "bicicleta",
    "surf",
    "golf",
    "buceo",
    "pesca",
    "sports",
    "bike",
    "bicycle",
    "surfboard"
    ]

    palabras_checkin = [
    "check",
    "checkin",
    "check-in",
    "aeropuerto",
    "llegar",
    "anticipación",
    "antes",
    "arrival",
    "airport",
    "early"
    ]


    categoria = None


    if any(
        palabra in pregunta_usuario
        for palabra in palabras_mascota
    ):
        categoria = "mascota"


    elif any(
        palabra in pregunta_usuario
        for palabra in palabras_equipaje
    ):
        categoria = "equipaje"


    elif any(
        palabra in pregunta_usuario
        for palabra in palabras_documentos
    ):
        categoria = "documentos"


    elif any(
        palabra in pregunta_usuario
        for palabra in palabras_cancelaciones
    ):
        categoria = "cancelaciones"


    elif any(
        palabra in pregunta_usuario
        for palabra in palabras_pasajeros
    ):
        categoria = "pasajeros"


    elif any(
        palabra in pregunta_usuario
        for palabra in palabras_servicios
    ):
        categoria = "servicios"


    elif any(
        palabra in pregunta_usuario
        for palabra in palabras_checkin
    ):
        categoria = "checkin"



    if categoria:

        resultados_categoria = []

        for item in datos:

            if item["categoria"] == categoria:

                resultados_categoria.append(item)


        mejor_respuesta = None
        mayor_coincidencia = 0


        for item in resultados_categoria:

            pregunta_comparar = (
                item["pregunta_en"]
                if ingles
                else item["pregunta_es"]
            ).lower()


            coincidencias = 0


            for palabra in pregunta_usuario.split():

                if palabra in pregunta_comparar:

                    coincidencias += 1


            if coincidencias > mayor_coincidencia:

                mayor_coincidencia = coincidencias
                mejor_respuesta = item



        if mejor_respuesta:

            if ingles:

                return mejor_respuesta["respuesta_en"]

            else:

                return mejor_respuesta["respuesta_es"]



    return None

if __name__ == "__main__":

    print(buscar_kb("¿Puedo viajar embarazada?"))

    print("----------------")

    print(buscar_kb("Can I travel while pregnant?"))

    print("----------------")

    print(buscar_kb("¿Puedo llevar una bicicleta?"))

    print("----------------")

    print(buscar_kb("Are bicycles allowed?"))

    print("----------------")

    print(buscar_kb("¿Con cuánto tiempo debo llegar al aeropuerto?"))

    print("----------------")

    print(buscar_kb("How early should I arrive for a domestic flight?"))

