"""Descarga los datos ficticios de Brújula y los deja donde los lee cada lección.

    uv run python datos/descargar.py

Los CSV quedan en datos/. Los programas de los módulos 5 y 6 leen datos/ desde su propia
carpeta, igual que en el curso, así que esas lecciones reciben también su copia. Nada de
esto se sube a Git.
"""

import io
import shutil
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.certidevs.com/downloads/a839300e4624dff4/brujula.zip"
AQUI = Path(__file__).resolve().parent
CON_COPIA = [
    "05-automatizacion-pipelines/01-documentar-pipelines",
    "05-automatizacion-pipelines/03-ejecutar-pipeline-local",
    "06-llm-locales-privacidad/01-llms-locales-ollama",
    "06-llm-locales-privacidad/02-privacidad-datos",
    "06-llm-locales-privacidad/03-entregar-analisis-auditable",
]


def main():
    with urllib.request.urlopen(URL, timeout=60) as respuesta:
        paquete = zipfile.ZipFile(io.BytesIO(respuesta.read()))
    nombres = [n for n in paquete.namelist() if n.endswith((".csv", ".txt"))]
    for nombre in nombres:
        (AQUI / Path(nombre).name).write_bytes(paquete.read(nombre))
    ficheros = [n for n in nombres if n.endswith(".csv")]
    for leccion in CON_COPIA:
        destino = AQUI.parent / leccion / "datos"
        destino.mkdir(exist_ok=True)
        for nombre in ficheros:
            shutil.copy2(AQUI / Path(nombre).name, destino)
    print(f"Listo: {len(ficheros)} ficheros en datos/ y una copia en {len(CON_COPIA)} lecciones.")


if __name__ == "__main__":
    main()
