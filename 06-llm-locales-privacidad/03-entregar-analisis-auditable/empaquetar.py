from zipfile import ZipFile

FICHEROS = [
    "analisis.py",
    "repetir.py",
    "pyproject.toml",
    "uv.lock",
    ".python-version",
    "decisiones.jsonl",
    "datos/ventas.csv",
]
with ZipFile("entrega.zip", "w") as paquete:
    for fichero in FICHEROS:
        paquete.write(fichero)
        print("+", fichero)
