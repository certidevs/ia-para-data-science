import sys

from analisis import FICHERO, analizar

ESPERADO = {"huella": "37d55995f1b3", "total": 866688.47}

fichero = sys.argv[1] if len(sys.argv) > 1 else FICHERO
obtenido = analizar(fichero)
for clave, esperado in ESPERADO.items():
    print(f"{clave}: {obtenido[clave]}, coincide: {obtenido[clave] == esperado}")
