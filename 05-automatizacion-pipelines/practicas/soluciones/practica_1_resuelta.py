"""Solución de la práctica 1: lote CSV validado."""

from pathlib import Path
import tempfile

import pandas as pd


def procesar_lote(entrada, salida):
    """Valida un CSV y escribe su resultado solo cuando es correcto."""
    datos = pd.read_csv(entrada)
    if datos["pedido_id"].duplicated().any():
        raise ValueError("Hay pedido_id duplicados.")
    if datos["importe"].lt(0).any():
        raise ValueError("Hay importes negativos.")
    resultado = datos.copy()
    resultado["importe"] = resultado["importe"].round(2)
    resultado.to_csv(salida, index=False)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        entrada = Path(temporal) / "entrada.csv"
        salida = Path(temporal) / "salida.csv"
        pd.DataFrame({
            "pedido_id": [1, 2],
            "importe": [10.126, 20.0],
        }).to_csv(entrada, index=False)
        procesar_lote(entrada, salida)
        resultado = pd.read_csv(salida)
        assert resultado["importe"].tolist() == [10.13, 20.0]
        salida.unlink()
        pd.DataFrame({
            "pedido_id": [1, 1],
            "importe": [10.0, 20.0],
        }).to_csv(entrada, index=False)
        try:
            procesar_lote(entrada, salida)
        except ValueError as error:
            assert "duplicado" in str(error)
        else:
            raise AssertionError("El lote duplicado debía rechazarse.")
        assert not salida.exists()
    print("Práctica 1 resuelta.")
