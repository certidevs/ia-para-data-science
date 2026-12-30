"""Práctica 2: resume la calidad de un lote de ventas.

Enunciado: devuelve un diccionario con `filas`, `duplicados`, `nulos` e
`importes_negativos`. Los duplicados se cuentan por `pedido_id`, los nulos en
todas las columnas y los negativos solo en `importe`. No modifiques el DataFrame.
"""

import pandas as pd


ventas = pd.DataFrame({
    "pedido_id": [1, 1, 2, 3],
    "canal": ["Web", None, "App", "Web"],
    "importe": [10.0, -2.0, None, 30.0],
})


def informe_calidad(df):
    """Devuelve las cuatro comprobaciones solicitadas."""
    raise NotImplementedError("Completa el informe de calidad.")


if __name__ == "__main__":
    informe = informe_calidad(ventas)
    assert informe == {
        "filas": 4,
        "duplicados": 1,
        "nulos": 2,
        "importes_negativos": 1,
    }
    assert ventas.isna().sum().sum() == 2
    print("Práctica 2 resuelta.")
