import sys

import pandas as pd

semilla = int(sys.argv[1]) if len(sys.argv) > 1 else None
ventas = pd.read_csv("datos/ventas.csv")
muestra = ventas.sample(100, random_state=semilla)
print(f"Importe medio de 100 ventas: {muestra['importe'].mean():.2f} €")
