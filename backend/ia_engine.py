import requests


def preguntar_ia(prompt):


    respuesta = requests.post(
        "http://localhost:11434/api/generate",
        json={

            "model": "llama3.1",

            "prompt": prompt,

            "stream": False,

            "options": {
                "temperature": 0,
                "num_predict": 50
            }

        }
    )


    data = respuesta.json()


    return data["response"].strip()