"""Solución de la práctica 1: corte temporal con hueco."""

import pandas as pd


pedidos = pd.DataFrame({
    "fecha_pedido": pd.date_range("2024-01-01", periods=8, freq="D"),
    "unidades": [1, 2, 3, 4, 5, 6, 7, 8],
})


def separar_temporal(df, inicio_reserva, dias_hueco):
    """Devuelve las tuplas `(ajuste, reserva)` ordenadas por fecha."""
    inicio_hueco = pd.Timestamp(inicio_reserva) - pd.Timedelta(days=dias_hueco)
    ajuste = df[df["fecha_pedido"] < inicio_hueco].copy()
    reserva = df[df["fecha_pedido"] >= pd.Timestamp(inicio_reserva)].copy()
    return ajuste, reserva


if __name__ == "__main__":
    ajuste, reserva = separar_temporal(pedidos, "2024-01-06", 2)
    assert len(ajuste) == 3
    assert len(reserva) == 3
    assert ajuste["fecha_pedido"].max() == pd.Timestamp("2024-01-03")
    assert reserva["fecha_pedido"].min() == pd.Timestamp("2024-01-06")
    assert not ajuste["fecha_pedido"].isin(pd.to_datetime(["2024-01-04", "2024-01-05"])).any()
    assert not reserva["fecha_pedido"].isin(pd.to_datetime(["2024-01-04", "2024-01-05"])).any()
    print("Práctica 1 resuelta.")
