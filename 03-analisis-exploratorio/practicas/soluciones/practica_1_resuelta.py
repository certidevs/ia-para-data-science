"""Solución de la práctica 1: alertas IQR."""

import pandas as pd


importes = pd.Series([10, 12, 11, 13, 12, 10, 11, 12, 100], name="importe")


def alertas_iqr(serie):
    """Devuelve las alertas IQR sin modificar la serie recibida."""
    q1, q3 = serie.quantile([0.25, 0.75])
    iqr = q3 - q1
    limite_bajo = q1 - 1.5 * iqr
    limite_alto = q3 + 1.5 * iqr
    return serie.lt(limite_bajo) | serie.gt(limite_alto)


if __name__ == "__main__":
    alertas = alertas_iqr(importes)
    assert alertas.index.equals(importes.index)
    assert alertas.dtype == bool
    assert alertas.sum() == 1
    assert alertas.iloc[-1]
    assert not alertas.iloc[:-1].any()
    assert importes.iloc[-1] == 100
    print("Práctica 1 resuelta.")
