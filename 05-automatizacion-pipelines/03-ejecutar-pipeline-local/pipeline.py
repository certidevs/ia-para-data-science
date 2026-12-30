import sys
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

MODELO = "gpt-6-luna"

COLUMNAS = ["pedido_id", "fecha", "ciudad", "canal", "categoria",
            "producto", "unidades", "precio", "descuento", "importe"]
CANALES = ["Web", "Tienda", "App"]


class Resumen(BaseModel):
    canal_mayor: str
    importe_total: float
    frase: str


def leer_ventas(ruta):
    return pd.read_csv(ruta)


def validar(ventas):
    if list(ventas.columns) != COLUMNAS:
        raise ValueError("las columnas no son las esperadas")
    problemas = []
    if ventas.isna().any().any():
        problemas.append("hay valores vacíos")
    if ventas.duplicated(["pedido_id", "producto"]).any():
        problemas.append("hay un pedido con el mismo producto dos veces")
    if (ventas["unidades"] < 1).any():
        problemas.append("hay unidades menores que 1")
    if (ventas["importe"] <= 0).any():
        problemas.append("hay importes menores o iguales a 0")
    if not set(ventas["canal"]).issubset(CANALES):
        problemas.append("hay un canal que no es Web, Tienda ni App")
    recalculado = ventas["unidades"] * ventas["precio"] * (1 - ventas["descuento"])
    if (recalculado - ventas["importe"]).abs().gt(0.02).any():
        problemas.append("algún importe no es unidades por precio por descuento")
    if problemas:
        raise ValueError("; ".join(problemas))


def resumen_por_canal(ventas):
    return ventas.groupby("canal").agg(
        filas=("pedido_id", "count"),
        pedidos=("pedido_id", "nunique"),
        importe=("importe", "sum"),
    ).round({"importe": 2})


def frase_del_modelo(resumen):
    # Modelo local: OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    # y en MODELO, el nombre de un modelo que tengas descargado en Ollama.
    cliente = OpenAI()
    respuesta = cliente.responses.parse(
        model=MODELO,
        store=False,
        input=(
            "Redacta una frase de resumen con estos totales por canal. "
            "canal_mayor es el canal con mayor importe y importe_total es "
            "la suma de los tres canales. No cambies ninguna cifra y no "
            "añadas datos que no estén aquí.\n"
            + resumen.to_string()
        ),
        text_format=Resumen,
    )
    modelo = respuesta.output_parsed
    if modelo.canal_mayor != resumen["importe"].idxmax():
        raise ValueError("el modelo no acierta el canal mayor")
    if abs(modelo.importe_total - resumen["importe"].sum()) > 0.01:
        raise ValueError("el modelo cambia el importe total")
    return modelo


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else "datos/ventas.csv"
    ventas = leer_ventas(ruta)
    print(f"Lectura: {len(ventas)} filas")
    try:
        validar(ventas)
    except ValueError as error:
        print(f"Pipeline detenido: {error}")
        sys.exit(1)
    print("Validación: correcta")
    resumen = resumen_por_canal(ventas)
    print("Resumen por canal:")
    print(resumen.to_string())
    modelo = frase_del_modelo(resumen)
    Path("salida").mkdir(exist_ok=True)
    resumen.to_csv("salida/resumen.csv")
    Path("salida/informe.txt").write_text(
        f"Total: {resumen['importe'].sum():.2f} €\n"
        f"Canal mayor: {modelo.canal_mayor}\n"
        f"{modelo.frase}\n",
        encoding="utf-8",
    )
    print("Salida escrita en salida/")


if __name__ == "__main__":
    main()
