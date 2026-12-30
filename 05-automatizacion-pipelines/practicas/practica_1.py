"""Práctica 1: procesa un lote CSV solo si pasa las comprobaciones.

Enunciado: lee un CSV con `pedido_id` e `importe`. Rechaza identificadores
duplicados o importes negativos con `ValueError`. Si el lote es válido, escribe
un CSV con los importes redondeados a dos decimales. Si falla, no crees la salida.
"""

from pathlib import Path
import tempfile

import pandas as pd


def procesar_lote(entrada, salida):
    """Valida un CSV y escribe su resultado solo cuando es correcto."""
    raise NotImplementedError("Completa la validación y la escritura del lote.")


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
