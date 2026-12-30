"""Solución de la práctica 1: resumen de pedidos puntuales por canal."""

import pandas as pd


pedidos = pd.DataFrame({
    "pedido_id": [1, 2, 3, 4, 5, 6],
    "canal": [" web ", "Web", "WEB", "Tienda", "tienda", "App"],
    "dias": [2, 5, 3, 1, 4, 8],
})


def resumen_pedidos(df):
    """Devuelve el resumen por canal sin modificar el DataFrame recibido."""
    limpio = df.copy()
    limpio["canal"] = limpio["canal"].str.strip().str.title()
    limpio["puntual"] = limpio["dias"].le(3)
    resumen = limpio.groupby("canal").agg(
        pedidos=("pedido_id", "count"),
        puntuales=("puntual", "sum"),
        tasa_puntual=("puntual", "mean"),
    )
    resumen["tasa_puntual"] = resumen["tasa_puntual"].round(2)
    return resumen.sort_index()


if __name__ == "__main__":
    resultado = resumen_pedidos(pedidos)
    assert resultado.index.name == "canal"
    assert resultado.loc["Web", "pedidos"] == 3
    assert resultado.loc["Web", "puntuales"] == 2
    assert resultado.loc["Web", "tasa_puntual"] == 0.67
    assert resultado.loc["Tienda", "pedidos"] == 2
    assert resultado.loc["Tienda", "tasa_puntual"] == 0.50
    assert resultado.loc["App", "tasa_puntual"] == 0.00
    assert pedidos.loc[0, "canal"] == " web "
    print("Práctica 1 resuelta.")
