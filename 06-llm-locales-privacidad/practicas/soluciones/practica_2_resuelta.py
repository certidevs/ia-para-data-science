"""Solución de la práctica 2: registro y verificación de análisis."""

import hashlib
import json
from pathlib import Path
import tempfile


def huella(datos):
    """Calcula la huella canónica de un diccionario."""
    texto = json.dumps(datos, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def registrar_analisis(ruta, datos):
    """Añade un registro JSON y lo devuelve."""
    registro = {"huella": huella(datos), **datos}
    with Path(ruta).open("a", encoding="utf-8") as salida:
        salida.write(json.dumps(registro, ensure_ascii=False) + "\n")
    return registro


def comprobar_ultimo(ruta, datos):
    """Comprueba si el último registro corresponde a los datos."""
    ruta = Path(ruta)
    if not ruta.exists() or not ruta.read_text(encoding="utf-8").strip():
        return False
    ultimo = json.loads(ruta.read_text(encoding="utf-8").splitlines()[-1])
    return ultimo.get("huella") == huella(datos)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        ruta = Path(temporal) / "registro.jsonl"
        datos = {"canal": "Web", "pedidos": 2}
        registro = registrar_analisis(ruta, datos)
        assert registro["huella"] == huella(datos)
        assert json.loads(ruta.read_text(encoding="utf-8")) == registro
        assert comprobar_ultimo(ruta, datos)
        assert not comprobar_ultimo(ruta, {"canal": "App", "pedidos": 2})
        assert not comprobar_ultimo(Path(temporal) / "vacio.jsonl", datos)
    print("Práctica 2 resuelta.")
