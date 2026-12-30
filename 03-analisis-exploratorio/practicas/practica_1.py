"""Práctica 1: señala importes atípicos con el rango intercuartílico.

Enunciado: calcula Q1, Q3 y el IQR de una serie. Marca como alerta los valores
estrictamente fuera de los límites Q1 - 1.5 * IQR y Q3 + 1.5 * IQR. Devuelve una
serie booleana con el mismo índice y no cambies los importes originales.
"""

import pandas as pd


importes = pd.Series([10, 12, 11, 13, 12, 10, 11, 12, 100], name="importe")


def alertas_iqr(serie):
    """Devuelve las alertas IQR sin modificar la serie recibida."""
    raise NotImplementedError("Completa los cuartiles y los límites IQR.")


if __name__ == "__main__":
    alertas = alertas_iqr(importes)
    assert alertas.index.equals(importes.index)
    assert alertas.dtype == bool
    assert alertas.sum() == 1
    assert alertas.iloc[-1]
    assert not alertas.iloc[:-1].any()
    assert importes.iloc[-1] == 100
    print("Práctica 1 resuelta.")
