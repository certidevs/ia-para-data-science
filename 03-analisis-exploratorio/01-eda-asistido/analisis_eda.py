from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

import pandas as pd
import requests
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
PROVEEDOR, MODELO = ("openai", "gpt-6-luna")
cliente = OpenAI() if PROVEEDOR == "openai" else None
ventas = pd.read_csv(RAIZ / "datos/ventas.csv")
print("Forma:", ventas.shape)


print(ventas.describe().round(1).to_string())
print(ventas[["canal", "categoria"]]
      .describe(include="all").to_string())


control = pd.DataFrame({
    "tipo": ventas.dtypes.astype(str),
    "nulos": ventas.isna().sum(),
})
print(control.to_string())


tabla = ventas.groupby("canal", dropna=False).size()
tabla = tabla.rename("pedidos").reset_index()
pregunta = "Resume en una frase qué canal tiene más pedidos, según esta tabla:\n"
prompt = pregunta + tabla.to_string(index=False)


if PROVEEDOR == "ollama":
    datos = {"model": MODELO, "messages": [{"role": "user", "content": prompt}]}
    datos["stream"] = False
    llamada = requests.post("http://localhost:11434/api/chat", json=datos, timeout=120)
    llamada.raise_for_status()
    salida = llamada.json()["message"]["content"]
else:
    salida = cliente.responses.create(
        model=MODELO, input=prompt, store=False, max_output_tokens=400
    ).output_text.strip()


salida = salida.strip()
if not salida:
    raise ValueError("El modelo devolvió una respuesta vacía.")
print(salida)


pedidos = pd.read_csv(RAIZ / "datos/pedidos.csv")
resumen = pedidos.groupby("canal", dropna=False).size().rename("pedidos").to_frame()
resumen["lineas"] = ventas.groupby("canal", dropna=False).size()
resumen["importe"] = ventas.groupby("canal", dropna=False)["importe"].sum()
print(resumen.round(2).to_string())


import matplotlib.pyplot as plt
importe = ventas.groupby("canal", dropna=False)["importe"].sum()
importe.plot(kind="bar", title="Importe vendido por canal")
plt.ylabel("Euros")
plt.tight_layout()
plt.show()

