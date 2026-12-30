"""Práctica 1: normaliza canales y calcula la tasa de pedidos puntuales.

Enunciado: limpia las etiquetas de canal sin cambiar el DataFrame original,
agrupa por canal y calcula los pedidos, los puntuales y su tasa redondeada
a dos decimales. Un pedido es puntual cuando tarda como máximo tres días.
"""

import pandas as pd


pedidos = pd.DataFrame({
    "pedido_id": [1, 2, 3, 4, 5, 6],
    "canal": [" web ", "Web", "WEB", "Tienda", "tienda", "App"],
    "dias": [2, 5, 3, 1, 4, 8],
})


def resumen_pedidos(df):
    """Devuelve el resumen por canal sin modificar el DataFrame recibido."""
    raise NotImplementedError("Completa la limpieza y el resumen por canal.")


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
