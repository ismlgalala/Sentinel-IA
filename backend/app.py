from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import webbrowser
from datetime import datetime

app = FastAPI()

# Permitir conexiones desde la página web
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Mensaje(BaseModel):
    pregunta: str


@app.post("/chat")
def chat(datos: Mensaje):

    pregunta = datos.pregunta.lower().strip()

    # ==========================
    # SALIR
    # ==========================

    if any(p in pregunta for p in ["hasta luego", "salir", "adiós", "chau"]):
        return {"respuesta": "Hasta la próxima."}

    # ==========================
    # SALUDOS
    # ==========================

    elif "buen día" in pregunta:
        return {"respuesta": "¡Hola! Buen día, ¿qué tal va tu día?"}

    elif any(p in pregunta for p in ["hola", "que tal", "qué tal"]):
        return {"respuesta": "¡Hola! ¿Qué tal va tu día?"}

    elif any(p in pregunta for p in ["muy bien", "bien", "estoy bien"]):
        return {"respuesta": "¡Qué bien! ¿En qué puedo ayudarte?"}

    # ==========================
    # FUNCIONES
    # ==========================

    elif any(p in pregunta for p in [
        "que puedes hacer",
        "qué puedes hacer",
        "que sabes hacer",
        "qué sabes hacer",
        "dime que puedes hacer",
        "dime que sabes hacer",
        "cuales son tus funciones",
        "cuáles son tus funciones",
        "que haces",
        "qué haces"
    ]):
        return {
            "respuesta": "Puedo conversar contigo, abrir Google, YouTube, Canva, Gemini y ChatGPT, decir la hora y responder preguntas. En el futuro controlaré sistemas de visión artificial para ayudar a prevenir accidentes."
        }

    elif any(p in pregunta for p in [
        "como cuales",
        "cuales",
        "cuáles",
        "dime cuales",
        "qué páginas abres",
        "que paginas abres"
    ]):
        return {
            "respuesta": "Puedo abrir Google, YouTube, Canva, Gemini y ChatGPT."
        }

    elif any(p in pregunta for p in [
        "cual es tu proposito",
        "cuál es tu propósito",
        "para que estas hecho",
        "para qué estás hecho",
        "para que fuiste creado",
        "para qué fuiste creado"
    ]):
        return {
            "respuesta": "Estoy diseñado para ayudar mediante inteligencia artificial y visión artificial con el objetivo de prevenir accidentes de tránsito y asistir a las personas."
        }

    # ==========================
    # HORA
    # ==========================

    elif "hora" in pregunta:
        hora = datetime.now().strftime("%H:%M")
        return {
            "respuesta": f"La hora actual es {hora}"
        }

    # ==========================
    # ABRIR PÁGINAS
    # ==========================

    elif "google" in pregunta:
        webbrowser.open("https://www.google.com")
        return {"respuesta": "Abriendo Google..."}

    elif "youtube" in pregunta:
        webbrowser.open("https://www.youtube.com")
        return {"respuesta": "Abriendo YouTube..."}

    elif "canva" in pregunta:
        webbrowser.open("https://www.canva.com")
        return {"respuesta": "Abriendo Canva..."}

    elif "gemini" in pregunta:
        webbrowser.open("https://gemini.google.com")
        return {"respuesta": "Abriendo Gemini..."}

    elif "chat gpt" in pregunta or "gpt" in pregunta:
        webbrowser.open("https://chatgpt.com")
        return {"respuesta": "Abriendo ChatGPT..."}

    # ==========================
    # RESPUESTA POR DEFECTO
    # ==========================

    else:
        return {
            "respuesta": "Lo siento, todavía soy una versión beta y no conozco ese tema."
        }
        