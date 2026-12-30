import math
import os

import requests

URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
textos = [
    "La suela de la bota se despegó",
    "Las botas se han despegado por abajo",
    "El coste de envío es alto",
]
cuerpo = {"model": "nomic-embed-text", "input": textos}
respuesta = requests.post(f"{URL}/api/embed", json=cuerpo, timeout=120)
respuesta.raise_for_status()
vectores = respuesta.json()["embeddings"]


def coseno(a, b):
    producto = sum(x * y for x, y in zip(a, b))
    return producto / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))


print(f"Números de cada vector: {len(vectores[0])}")
print(f"Bota y botas despegadas: {coseno(vectores[0], vectores[1]):.3f}")
print(f"Bota y coste de envío: {coseno(vectores[0], vectores[2]):.3f}")
