import hashlib
import json

import pandas as pd

pedidos = pd.read_csv("datos/pedidos.csv")
recuentos = pedidos["estado"].value_counts()
prompt = (
    "Resume en una frase estos recuentos de pedidos de Brújula: "
    + ", ".join(f"{estado}: {n}" for estado, n in recuentos.items())
    + "."
)
with open("registro.jsonl") as fichero:
    ultimo = json.loads(fichero.readlines()[-1])


def huella(texto):
    return hashlib.sha256(texto.encode()).hexdigest()


print("Modelo registrado:", ultimo["modelo"])
print("Petición de hoy:", huella(prompt) == ultimo["huella_entrada"])
cambiada = prompt.replace("278", "279")
print("Con un recuento cambiado:", huella(cambiada) == ultimo["huella_entrada"])
