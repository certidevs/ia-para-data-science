import os

import requests

URL = os.getenv("OLLAMA_URL", "http://localhost:11434")

cuerpo = {
    "model": "qwen3:0.6b",
    "messages": [{"role": "user", "content": "Contesta solo con la palabra OK."}],
    "stream": False,
    "think": False,
    "options": {"num_predict": 24, "temperature": 0},
}
respuesta = requests.post(f"{URL}/api/chat", json=cuerpo, timeout=120)
respuesta.raise_for_status()
print("Modelo:", cuerpo["model"])
print("Respuesta:", respuesta.json()["message"]["content"])
