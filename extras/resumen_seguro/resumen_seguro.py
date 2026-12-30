"""Pide un resumen de una tabla sin enviar filas y comprueba las cifras que devuelve el modelo.

    uv run python -m extras.resumen_seguro.resumen_seguro estado

`resumir` recibe la función que pregunta al modelo. Puede ser OpenAI, un modelo local con
Ollama o, en las pruebas, una respuesta escrita a mano.
"""

import re
import sys
from pathlib import Path


def recuentos(tabla, columna, permitidas, minimo=10):
    """Cuenta los valores de una columna permitida. Un grupo pequeño señalaría a personas."""
    if columna not in permitidas:
        raise ValueError(f"Columna no permitida: {columna}")
    cuenta = tabla[columna].value_counts()
    if cuenta.empty or cuenta.min() < minimo:
        raise ValueError(f"Hay grupos de menos de {minimo} filas en {columna}")
    return {str(valor): int(filas) for valor, filas in cuenta.items()}


def cifras_ajenas(texto, cuenta):
    """Las cifras del texto que no son un recuento ni la suma de todos."""
    escritas = re.findall(r"\d{1,3}(?:\.\d{3})+|\d+", texto)
    cifras = {int(cifra.replace(".", "")) for cifra in escritas}
    return cifras - set(cuenta.values()) - {sum(cuenta.values())}


def resumir(tabla, columna, permitidas, preguntar, minimo=10):
    """Devuelve la frase del modelo, o se detiene si trae una cifra que no salió de la tabla."""
    cuenta = recuentos(tabla, columna, permitidas, minimo)
    texto = preguntar(
        f"Resume en una frase estos recuentos de pedidos por {columna}, sin calcular nada más: "
        + ", ".join(f"{valor}: {filas}" for valor, filas in cuenta.items())
    )
    ajenas = cifras_ajenas(texto, cuenta)
    if ajenas:
        raise ValueError(f"El modelo ha escrito cifras que no están en los datos: {sorted(ajenas)}")
    return texto


if __name__ == "__main__":
    import pandas as pd
    from dotenv import load_dotenv
    from openai import OpenAI

    load_dotenv()
    pedidos = pd.read_csv(Path(__file__).resolve().parents[2] / "datos/pedidos.csv")

    def preguntar(peticion):
        respuesta = OpenAI().responses.create(model="gpt-6-luna", input=peticion, store=False)
        return respuesta.output_text

    print(resumir(pedidos, sys.argv[1] if len(sys.argv) > 1 else "estado", ["estado", "canal"], preguntar))
