"""Solución de la práctica 2: informe de calidad de datos."""

import pandas as pd


ventas = pd.DataFrame({
    "pedido_id": [1, 1, 2, 3],
    "canal": ["Web", None, "App", "Web"],
    "importe": [10.0, -2.0, None, 30.0],
})


def informe_calidad(df):
    """Devuelve las cuatro comprobaciones solicitadas."""
    return {
        "filas": len(df),
        "duplicados": int(df["pedido_id"].duplicated().sum()),
        "nulos": int(df.isna().sum().sum()),
        "importes_negativos": int(df["importe"].lt(0).sum()),
    }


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
