"""Solución de la práctica 2: entrada mínima para un modelo."""

import pandas as pd


ventas = pd.DataFrame({
    "pedido_id": [10, 10, 11, 12],
    "producto": ["Bota", "Bota", "Guantes", "Mochila"],
    "canal": ["Web", "Web", "App", "Tienda"],
    "importe": [10.0, 5.0, 20.0, 7.5],
    "cliente_id": ["C-1", "C-1", "C-2", "C-3"],
})


def entrada_minima(df):
    """Devuelve únicamente los agregados permitidos."""
    resumen = df.groupby("canal").agg(
        pedidos=("pedido_id", "nunique"),
        importe=("importe", "sum"),
    )
    filas = resumen.round({"importe": 2}).reset_index().to_dict("records")
    return {"canales": filas}


if __name__ == "__main__":
    resultado = entrada_minima(ventas)
    assert resultado == {
        "canales": [
            {"canal": "App", "importe": 20.0, "pedidos": 1},
            {"canal": "Tienda", "importe": 7.5, "pedidos": 1},
            {"canal": "Web", "importe": 15.0, "pedidos": 1},
        ]
    }
    assert "cliente_id" not in str(resultado)
    assert ventas.loc[0, "cliente_id"] == "C-1"
    print("Práctica 2 resuelta.")
