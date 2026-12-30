import os

import pandas as pd
import requests

URL = os.getenv("OLLAMA_URL", "http://localhost:11434")

pedidos = pd.read_csv("datos/pedidos.csv")
entregados = int((pedidos["estado"] == "Entregado").sum())
total = len(pedidos)
propio = entregados / total * 100
print(f"Propio: {entregados} de {total} = {propio:.2f} %")

preg = (
    f"Hay {total} pedidos: {entregados} entregados, "
    f"{int((pedidos['estado'] == 'Devuelto').sum())} devueltos y "
    f"{int((pedidos['estado'] == 'Cancelado').sum())} cancelados. "
    "Calcula el porcentaje de entregados con dos decimales "
    "y responde solo con el número."
)
cuerpo = {
    "model": "qwen3:0.6b",
    "messages": [{"role": "user", "content": preg}],
    "stream": False,
    "think": False,
    "options": {"num_predict": 60, "temperature": 0},
}
respuesta = requests.post(f"{URL}/api/chat", json=cuerpo, timeout=120)
respuesta.raise_for_status()
print("Modelo:", respuesta.json()["message"]["content"])
