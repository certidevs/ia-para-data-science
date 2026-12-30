import subprocess
import sys

salidas = []
for numero in (1, 2):
    ejecucion = subprocess.run(
        [sys.executable, *sys.argv[1:]], capture_output=True, text=True, check=True
    )
    salidas.append(ejecucion.stdout)
    print(f"Ejecución {numero}: {ejecucion.stdout.splitlines()[-1]}")
print(f"{' '.join(sys.argv[1:])}: mismo resultado {salidas[0] == salidas[1]}")
