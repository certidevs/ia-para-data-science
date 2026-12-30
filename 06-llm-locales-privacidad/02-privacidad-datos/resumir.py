import hashlib
import json
import re
from datetime import datetime, timezone

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

MODELO = "gpt-6-luna"
load_dotenv()
cliente = OpenAI()

pedidos = pd.read_csv("datos/pedidos.csv")
recuentos = pedidos["estado"].value_counts()
prompt = (
    "Resume en una frase estos recuentos de pedidos de Brújula: "
    + ", ".join(f"{estado}: {n}" for estado, n in recuentos.items())
    + "."
)
respuesta = cliente.responses.create(model=MODELO, input=prompt, store=False)
resumen = respuesta.output_text

cifras = {int(c.replace(".", "")) for c in re.findall(r"\d{1,3}(?:\.\d{3})+|\d+", resumen)}
ajenas = cifras - set(recuentos) - {recuentos.sum()}
print("Modelo:", MODELO)
print("Resumen:", resumen)
print("Cifras que no salen de tus datos:", ajenas or "ninguna")

registro = {
    "fecha": datetime.now(timezone.utc).isoformat(),
    "modelo": MODELO,
    "huella_entrada": hashlib.sha256(prompt.encode()).hexdigest(),
}
with open("registro.jsonl", "a") as fichero:
    fichero.write(json.dumps(registro) + "\n")
