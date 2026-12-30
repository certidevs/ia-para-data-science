import hashlib
import sys
from pathlib import Path

import pandas as pd

FICHERO = "datos/ventas.csv"
COLUMNA = "importe"


def analizar(fichero):
    ventas = pd.read_csv(fichero)
    return {
        "fichero": fichero,
        "huella": hashlib.sha256(Path(fichero).read_bytes()).hexdigest()[:12],
        "filas": len(ventas),
        "total": round(float(ventas[COLUMNA].sum()), 2),
    }


if __name__ == "__main__":
    fichero = sys.argv[1] if len(sys.argv) > 1 else FICHERO
    for clave, valor in analizar(fichero).items():
        print(f"{clave}: {valor}")
