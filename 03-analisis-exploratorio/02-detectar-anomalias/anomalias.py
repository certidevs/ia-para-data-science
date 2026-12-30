from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

import pandas as pd
import requests
from dotenv import load_dotenv
from openai import OpenAI
from scipy.stats import zscore
from sklearn.ensemble import IsolationForest
load_dotenv()
PROVEEDOR, MODELO = ("openai", "gpt-6-luna")
cliente = OpenAI() if PROVEEDOR == "openai" else None
ventas = pd.read_csv(RAIZ / "datos/ventas.csv")


retrasos = pd.DataFrame({
    "registro": ["S-01", "S-02", "S-03", "S-04"],
    "canal": [" Web ", "Tienda", "Web", "Web"],
    "dias_retraso": [2, 4, 8, 2],
    "limite_dias": [3, 3, 3, 3],
})


retrasos["canal"] = retrasos["canal"].str.strip()
retrasos["sobre_limite"] = retrasos["dias_retraso"].gt(
    retrasos["limite_dias"]
)
resumen_retrasos = retrasos.groupby(
    "canal", dropna=False
).agg(
    registros=("registro", "size"),
    sobre_limite=("sobre_limite", "sum"),
)


print("Filas de venta:", len(ventas))
print("Retrasos inventados para practicar:")
print(retrasos.to_string(index=False))
print(resumen_retrasos.to_string())
print("Sobre el límite:", int(retrasos["sobre_limite"].sum()), "de", len(retrasos))


import matplotlib.pyplot as plt
print(ventas[["unidades", "importe"]].describe().round(2).to_string())
ventas["importe"].plot.hist(bins=30, title="Importe por línea de venta")
plt.xlabel("Euros")
plt.ylabel("Líneas")
plt.tight_layout()
plt.show()


importe = ventas["importe"]
q1, q3 = importe.quantile([0.25, 0.75])
iqr = q3 - q1
limite_bajo = q1 - 1.5 * iqr
limite_alto = q3 + 1.5 * iqr
alerta_iqr = importe.lt(limite_bajo) | importe.gt(limite_alto)


z_importe = pd.Series(
    zscore(importe, nan_policy="omit"), index=importe.index
)
alerta_z = z_importe.abs().gt(3)
print("Q1:", round(q1, 2), "€; Q3:", round(q3, 2), "€")
print("Límite IQR alto:", round(limite_alto, 2), "€")
print("Alertas IQR:", int(alerta_iqr.sum()), "de", len(importe))
print("Alertas z-score con |z| > 3:", int(alerta_z.sum()), "de", len(importe))


caracteristicas = ventas[["unidades", "importe"]].dropna()
bosque = IsolationForest(contamination="auto", random_state=7)
etiquetas = bosque.fit_predict(caracteristicas)
alerta_bosque = pd.Series(etiquetas == -1, index=caracteristicas.index)
filas_alerta = caracteristicas.loc[alerta_bosque]
print("Alertas del bosque:", int(alerta_bosque.sum()), "de", len(alerta_bosque))
print(filas_alerta.nlargest(3, "importe").to_string(index=False))


resumen_ia = pd.DataFrame([{
    "lineas": len(importe),
    "limite_iqr_eur": round(limite_alto, 2),
    "alertas_iqr": int(alerta_iqr.sum()),
    "alertas_z": int(alerta_z.sum()),
    "alertas_bosque": int(alerta_bosque.sum()),
    "importe_max_eur": round(float(importe.max()), 2),
}])


prompt = (
    "¿El importe máximo supera el límite IQR? Contesta solo \"Revisar: sí\" "
    "o \"Revisar: no\", sin explicar ni atribuir causas."
)
entrada = prompt + "\n\n" + resumen_ia.to_string(index=False)
mensaje = {"role": "user", "content": entrada}


if PROVEEDOR == "ollama":
    respuesta = requests.post(
        "http://localhost:11434/api/chat",
        json={"model": MODELO, "messages": [mensaje], "stream": False},
        timeout=120,
    )
    respuesta.raise_for_status()
    borrador = respuesta.json()["message"]["content"]


if PROVEEDOR == "openai":
    respuesta = cliente.responses.create(
        model=MODELO, input=entrada, store=False, max_output_tokens=160,
    )
    borrador = respuesta.output_text.strip()


if not borrador:
    raise ValueError("El modelo devolvió una respuesta vacía.")
print("Agregados enviados al modelo:")
print(resumen_ia.to_string(index=False))
print("Respuesta del modelo:", borrador)


maximo = importe.max()
fila_maxima = ventas.loc[importe.idxmax()]
producto = fila_maxima["producto"]
catalogo = pd.read_csv(RAIZ / "datos/productos.csv")
precio_catalogo = catalogo.loc[
    catalogo["producto"].eq(producto), "precio"
].iloc[0]
lineas_maximo = int(importe.eq(maximo).sum())


extra = pd.DataFrame({
    "registro": ["S-05", "S-06"],
    "canal": ["App", "Tienda"],
    "dias_retraso": [30, None],
    "limite_dias": [3, 3],
})
retrasos_revision = pd.concat([retrasos, extra], ignore_index=True)


valores = retrasos_revision["dias_retraso"].dropna()
q1_retraso, q3_retraso = valores.quantile([0.25, 0.75])
limite_retraso = q3_retraso + 1.5 * (q3_retraso - q1_retraso)
z_retraso = pd.Series(
    zscore(retrasos_revision["dias_retraso"], nan_policy="omit"),
    index=retrasos_revision.index,
)


print("Máximo y producto:", round(maximo, 2), "€", producto)
print("Precio de catálogo:", precio_catalogo, "€")
print("Líneas con ese importe:", lineas_maximo)
print("Límite IQR de retrasos:", round(limite_retraso, 2), "días")
print("z-score de S-05:", round(float(z_retraso.loc[4]), 2))
print("Valores distintos del límite:", retrasos_revision["limite_dias"].nunique())
print("Días ausentes:", int(retrasos_revision["dias_retraso"].isna().sum()))

