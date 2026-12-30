"""Práctica 2: crea una entrada mínima para un modelo.

Enunciado: resume las ventas por canal con pedidos distintos e importe total.
Devuelve un diccionario con la clave `canales`, cuya lista contiene filas con
solo las claves `canal`, `pedidos` e `importe`, sin identificadores de clientes
ni filas individuales. Redondea el importe a dos decimales y conserva el
DataFrame original intacto.
"""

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
    raise NotImplementedError("Completa el agregado y la selección de claves.")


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
