"""Práctica 2: elimina las salidas de un cuaderno para repetirlo.

Enunciado: devuelve una copia del cuaderno sin salidas ni números de ejecución.
Conserva el código, las celdas de texto y los metadatos. No modifiques el cuaderno
original y no ejecutes ninguna celda.
"""

from copy import deepcopy


cuaderno = {
    "cells": [
        {
            "cell_type": "code",
            "source": ["print(\"Hola\")"],
            "outputs": [{"output_type": "stream", "text": ["Hola\n"]}],
            "execution_count": 4,
        },
        {"cell_type": "markdown", "source": ["Una celda de texto."]},
    ],
    "metadata": {"nombre": "ejemplo"},
}


def sin_salidas(nb):
    """Devuelve una copia limpia de un cuaderno en formato JSON."""
    raise NotImplementedError("Completa la copia y la limpieza de salidas.")


if __name__ == "__main__":
    limpio = sin_salidas(cuaderno)
    assert limpio["cells"][0]["outputs"] == []
    assert limpio["cells"][0]["execution_count"] is None
    assert limpio["cells"][0]["source"] == ["print(\"Hola\")"]
    assert limpio["cells"][1] == cuaderno["cells"][1]
    assert limpio["metadata"] == cuaderno["metadata"]
    assert cuaderno["cells"][0]["outputs"]
    assert cuaderno["cells"][0]["execution_count"] == 4
    print("Práctica 2 resuelta.")
