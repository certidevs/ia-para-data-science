"""Comprueba el código sin ejecutar ejemplos que llaman a modelos."""

from pathlib import Path
import ast
import json
import subprocess
import sys

from IPython.core.inputtransformer2 import TransformerManager


RAIZ = Path(__file__).resolve().parents[1]
EXCLUIDOS = {".venv", "__pycache__", ".pytest_cache"}


def archivos_permitidos(patron):
    """Devuelve archivos del repositorio sin entornos ni cachés."""
    return sorted(
        p for p in RAIZ.glob(patron)
        if not EXCLUIDOS.intersection(p.parts)
    )


def comprobar_python():
    """Compila todos los scripts Python del repositorio."""
    archivos = archivos_permitidos("**/*.py")
    for ruta in archivos:
        ast.parse(ruta.read_text(encoding="utf-8"), filename=str(ruta))
    return len(archivos)


def comprobar_cuadernos():
    """Compila las celdas y comprueba que no contengan salidas."""
    transforme = TransformerManager()
    archivos = archivos_permitidos("**/*.ipynb")
    for ruta in archivos:
        cuaderno = json.loads(ruta.read_text(encoding="utf-8"))
        for numero, celda in enumerate(cuaderno["cells"], 1):
            if celda.get("cell_type") != "code":
                continue
            if celda.get("outputs") or celda.get("execution_count") is not None:
                raise ValueError(f"{ruta}: la celda {numero} tiene salidas o ejecución.")
            fuente = "".join(celda["source"])
            fuente = transforme.transform_cell(fuente)
            compile(fuente, f"{ruta}:celda {numero}", "exec")
    return len(archivos)


def ejecutar_practicas():
    """Espera que fallen las plantillas y pasen sus soluciones."""
    plantillas = archivos_permitidos("[0-9][0-9]-*/practicas/practica_*.py")
    for plantilla in plantillas:
        resultado = subprocess.run(
            [sys.executable, str(plantilla)],
            cwd=RAIZ,
            capture_output=True,
            text=True,
        )
        if (
            resultado.returncode == 0
            or "NotImplementedError" not in resultado.stderr
            or "Completa" not in resultado.stderr
        ):
            raise RuntimeError(
                f"La plantilla {plantilla} no falla con NotImplementedError.\n"
                + resultado.stdout + resultado.stderr
            )
        solucion = plantilla.parent / "soluciones" / f"{plantilla.stem}_resuelta.py"
        resultado = subprocess.run(
            [sys.executable, str(solucion)],
            cwd=RAIZ,
            capture_output=True,
            text=True,
        )
        if resultado.returncode != 0:
            raise RuntimeError(
                f"La solución {solucion} ha fallado.\n"
                + resultado.stdout + resultado.stderr
            )
    return len(plantillas)


def main():
    """Ejecuta todas las comprobaciones locales."""
    python = comprobar_python()
    cuadernos = comprobar_cuadernos()
    practicas = ejecutar_practicas()
    print(
        f"Correcto: {python} scripts, {cuadernos} cuadernos, "
        f"{practicas} plantillas y sus soluciones."
    )


if __name__ == "__main__":
    main()
