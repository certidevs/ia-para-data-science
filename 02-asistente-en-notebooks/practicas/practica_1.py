"""Práctica 1: prepara un prompt con esquema y sin datos individuales.

Enunciado: crea un prompt que pida un resumen por canal y estado. Usa solo las
columnas `canal`, `estado` e `importe` para describir el esquema. No incluyas
identificadores, nombres de clientes ni valores de las filas.
"""

import pandas as pd


ventas = pd.DataFrame({
    "pedido_id": [20, 21, 22],
    "cliente_id": ["C-10", "C-11", "C-12"],
    "canal": ["Web", "App", "Tienda"],
    "estado": ["Entregado", "Pendiente", "Entregado"],
    "importe": [30.0, 15.0, 45.0],
})


def prompt_para_resumen(df):
    """Devuelve el prompt con las columnas permitidas."""
    raise NotImplementedError("Completa el prompt con el esquema permitido.")


if __name__ == "__main__":
    prompt = prompt_para_resumen(ventas)
    assert "Resume" in prompt
    assert "canal" in prompt
    assert "estado" in prompt
    assert "importe" in prompt
    assert "cliente_id" not in prompt
    assert "C-10" not in prompt
    assert "30.0" not in prompt
    print("Práctica 1 resuelta.")
