from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

import pandas as pd
import requests
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
PROVEEDOR, MODELO = ("openai", "gpt-6-luna")
pedidos = pd.read_csv(RAIZ / "datos/pedidos.csv")


pedidos["cancelado"] = pedidos["estado"].eq("Cancelado")
por_canal = pedidos.groupby("canal", dropna=False).agg(
    pedidos=("pedido_id", "size"),
    cancelados=("cancelado", "sum"),
)
por_canal["tasa_cancelacion_pct"] = (
    100 * por_canal["cancelados"] / por_canal["pedidos"]
)
por_canal = por_canal.reindex(["App", "Tienda", "Web"])


print("Pedidos analizados:", len(pedidos))
print("Identificadores distintos:", pedidos["pedido_id"].nunique())
print(por_canal.round(2).to_string())


tasa_web = por_canal.loc["Web", "tasa_cancelacion_pct"]
por_canal["diferencia_pp_vs_web"] = (
    por_canal["tasa_cancelacion_pct"] - tasa_web
)
print(
    por_canal[["tasa_cancelacion_pct", "diferencia_pp_vs_web"]]
    .round(2)
    .to_string()
)


datos_modelo = por_canal.reset_index()[
    ["canal", "pedidos", "cancelados", "tasa_cancelacion_pct",
     "diferencia_pp_vs_web"]
].round(2)
tabla_modelo = datos_modelo.to_string(index=False)


prompt = (
    "Escribe tres líneas con Dirección:, Operaciones: y Análisis:. "
    "Usa solo la tabla e incluye numerador y denominador con cada tasa. "
    "Expresa diferencias en puntos porcentuales. No atribuyas causas "
    "ni inventes cifras."
)
entrada = prompt + "\n\n" + tabla_modelo
mensaje = {"role": "user", "content": entrada}


if PROVEEDOR == "ollama":
    respuesta = requests.post(
        "http://localhost:11434/api/chat",
        json={"model": MODELO, "messages": [mensaje],
              "stream": False, "think": False},
        timeout=120,
    )
    respuesta.raise_for_status()
    borrador = respuesta.json()["message"]["content"]


if PROVEEDOR == "openai":
    respuesta = OpenAI().responses.create(
        model=MODELO, input=entrada, store=False, max_output_tokens=800,
    )
    borrador = respuesta.output_text.strip()
print("Agregados enviados al modelo:")
print(tabla_modelo)
print("Borrador del modelo:")
print(borrador)


cancelados_app = int(por_canal.loc["App", "cancelados"])
pedidos_app = int(por_canal.loc["App", "pedidos"])
cancelados_web = int(por_canal.loc["Web", "cancelados"])
pedidos_web = int(por_canal.loc["Web", "pedidos"])


tasa_app = 100 * cancelados_app / pedidos_app
tasa_web_comprobada = 100 * cancelados_web / pedidos_web
brecha_app_web = tasa_app - tasa_web_comprobada
print(f"App: {cancelados_app}/{pedidos_app} = {tasa_app:.2f} %")
print(f"Web: {cancelados_web}/{pedidos_web} = {tasa_web_comprobada:.2f} %")
print(f"App - Web: {brecha_app_web:.2f} puntos porcentuales")


tasa_tienda = por_canal.loc["Tienda", "tasa_cancelacion_pct"]
tasa_app = por_canal.loc["App", "tasa_cancelacion_pct"]
brecha_tienda_app = tasa_tienda - tasa_app
print("Tienda - App:", round(brecha_tienda_app, 2), "puntos porcentuales")

