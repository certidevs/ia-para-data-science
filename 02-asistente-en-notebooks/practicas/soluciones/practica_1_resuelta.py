"""Solución de la práctica 1: prompt con esquema y sin datos individuales."""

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
    permitidas = ["canal", "estado", "importe"]
    esquema = ", ".join(f"{columna} ({df[columna].dtype})" for columna in permitidas)
    return (
        "Resume las ventas por canal y estado. "
        f"Esquema: {esquema}. "
        "Devuelve solo una tabla con canal, estado e importe total. "
        "No inventes columnas ni valores."
    )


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
