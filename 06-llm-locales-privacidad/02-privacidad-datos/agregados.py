import sys

import pandas as pd

PERMITIDAS = ["estado", "canal"]
MINIMO = 10

columna = sys.argv[1] if len(sys.argv) > 1 else "estado"
if columna not in PERMITIDAS:
    sys.exit(f"Columna no permitida: {columna}")

pedidos = pd.read_csv("datos/pedidos.csv")
recuentos = pedidos[columna].value_counts()
if recuentos.min() < MINIMO:
    sys.exit(f"Hay grupos de menos de {MINIMO} filas en {columna}")

print(", ".join(f"{clave}: {n}" for clave, n in recuentos.items()))
