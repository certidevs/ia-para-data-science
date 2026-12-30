"""Práctica 2: registra y comprueba la huella de un análisis.

Enunciado: guarda cada análisis como una línea JSON con su huella SHA-256.
La huella se calcula sobre el JSON del diccionario con las claves ordenadas.
Después, comprueba si el último registro coincide con los datos recibidos y
devuelve `False` si cambian o si el registro está vacío.
"""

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
    raise NotImplementedError("Completa el registro del análisis.")


def comprobar_ultimo(ruta, datos):
    """Comprueba si el último registro corresponde a los datos."""
    raise NotImplementedError("Completa la comprobación del registro.")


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
