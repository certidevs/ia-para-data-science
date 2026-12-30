"""Solución de la práctica 1: seudónimos con clave."""

import hashlib
import hmac

import pandas as pd


ventas = pd.DataFrame({
    "cliente_id": ["C-1", "C-1", "C-2"],
    "canal": ["Web", "App", "Tienda"],
    "importe": [10.0, 15.0, 20.0],
})


def con_seudonimos(df, clave):
    """Devuelve la tabla sin `cliente_id` y sin cambiar la original."""
    seudonimos = df["cliente_id"].map(
        lambda cliente: hmac.new(clave, cliente.encode("utf-8"), "sha256").hexdigest()[:12]
    )
    return df.assign(seudonimo=seudonimos)[["seudonimo", "canal", "importe"]]


if __name__ == "__main__":
    tabla = con_seudonimos(ventas, b"clave de ejemplo")
    assert list(tabla.columns) == ["seudonimo", "canal", "importe"], "Sobra o falta una columna."
    assert tabla["seudonimo"].str.len().eq(12).all(), "Cada seudónimo lleva 12 caracteres."
    assert tabla["seudonimo"].nunique() == 2, "Dos ventas del mismo cliente llevan el mismo seudónimo."
    sin_clave = hashlib.sha256(b"C-1").hexdigest()[:12]
    assert tabla.loc[0, "seudonimo"] != sin_clave, "Eso es un hash sin clave: se adivina probando."
    con_clave = hmac.new(b"clave de ejemplo", b"C-1", "sha256").hexdigest()[:12]
    assert tabla.loc[0, "seudonimo"] == con_clave, "El seudónimo no sale de la clave y el cliente_id."
    otra = con_seudonimos(ventas, b"otra clave")
    assert otra.loc[0, "seudonimo"] != con_clave, "Con otra clave salen otros seudónimos."
    assert "cliente_id" in ventas.columns, "Has cambiado la tabla original."
    print("Práctica 1 resuelta.")
