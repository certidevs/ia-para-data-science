import os

import requests

URL = os.getenv("OLLAMA_URL", "http://localhost:11434")

cuerpo = {
    "model": "qwen3:0.6b",
    "messages": [
        {
            "role": "user",
            "content": "¿Cuántos pedidos con estado Entregado hay en "
            "pedidos.csv de Brújula? Responde solo con el número.",
        }
    ],
    "stream": False,
    "think": False,
    "options": {"num_predict": 40, "temperature": 0},
}
respuesta = requests.post(f"{URL}/api/chat", json=cuerpo, timeout=120)
respuesta.raise_for_status()
print("Pregunta sin datos:")
print("Respuesta:", respuesta.json()["message"]["content"])
