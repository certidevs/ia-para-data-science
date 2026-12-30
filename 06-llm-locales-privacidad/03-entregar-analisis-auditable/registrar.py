import json
from datetime import date

import pandas as pd

from analisis import COLUMNA, FICHERO, analizar

pedidos = pd.read_csv("datos/pedidos.csv", usecols=["pedido_id", "estado"])
devueltos = pedidos.loc[pedidos["estado"] == "Devuelto", "pedido_id"]
ventas = pd.read_csv(FICHERO)
devuelto = ventas.loc[ventas["pedido_id"].isin(devueltos), COLUMNA].sum()

registro = {
    "fecha": date.today().isoformat(),
    **analizar(FICHERO),
    "columna": COLUMNA,
    "decision": "El total incluye los pedidos devueltos",
    "importe_devuelto": round(float(devuelto), 2),
    "modelo_de_ia": "ninguno",
}
with open("decisiones.jsonl", "a") as salida:
    salida.write(json.dumps(registro, ensure_ascii=False) + "\n")
for clave, valor in registro.items():
    print(f"{clave}: {valor}")
