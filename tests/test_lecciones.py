"""Las lecciones que no llaman a ningún modelo, ejecutadas de verdad con los datos de Brújula."""

import os
import shutil
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import nbformat
import pytest
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parents[1]
MODULO_6 = RAIZ / "06-llm-locales-privacidad"


def ejecutar(carpeta, *orden):
    """Lo que imprime un programa ejecutado desde su carpeta, como en la lección."""
    entorno = {**os.environ, "PYTHONUTF8": "1"}
    return subprocess.run([sys.executable, *orden], cwd=carpeta, env=entorno, capture_output=True, text=True, encoding="utf-8")


@pytest.mark.parametrize("cuaderno", [
    "01-introduccion-instalacion/01-introduccion/introduccion.ipynb",
    "01-introduccion-instalacion/03-minimizar-contexto/minimizar_contexto.ipynb",
    "02-asistente-en-notebooks/04-reproducir-cuaderno/reproducir-cuaderno.ipynb",
    "05-automatizacion-pipelines/03-ejecutar-pipeline-local/pipeline.ipynb",
])
def test_el_cuaderno_se_ejecuta_entero(cuaderno):
    ruta = RAIZ / cuaderno
    libro = nbformat.read(ruta, as_version=4)
    NotebookClient(libro, timeout=120, resources={"metadata": {"path": str(ruta.parent)}}).execute()


def test_solo_salen_recuentos_de_columnas_permitidas():
    bien = ejecutar(MODULO_6 / "02-privacidad-datos", "agregados.py")
    assert bien.returncode == 0 and "Entregado" in bien.stdout, bien.stderr
    mal = ejecutar(MODULO_6 / "02-privacidad-datos", "agregados.py", "cliente_id")
    assert mal.returncode == 1 and "Columna no permitida" in mal.stderr


def test_otra_persona_repite_el_analisis_con_el_paquete(tmp_path):
    aqui = tmp_path / "analisis"
    shutil.copytree(MODULO_6 / "03-entregar-analisis-auditable", aqui, ignore=shutil.ignore_patterns(".venv", "*.jsonl", "*.zip"))
    for programa in ("registrar.py", "empaquetar.py"):
        hecho = ejecutar(aqui, programa)
        assert hecho.returncode == 0, hecho.stderr
    with ZipFile(aqui / "entrega.zip") as paquete:
        paquete.extractall(tmp_path / "entrega")
    salida = ejecutar(tmp_path / "entrega", "repetir.py").stdout
    assert salida.count("coincide: True") == 2, salida
