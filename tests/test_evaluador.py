"""Pruebas del evaluador y de sus informes."""

import json

import pytest

from extras.evaluador_salidas.evaluador import evaluar, escribir_informe


def test_evalua_y_escribe_informe(tmp_path):
    informe = evaluar(
        ["Web: 2", "App: 1"],
        ["Web: 2", "Tienda: 1"],
    )
    assert informe["total"] == 2
    assert informe["correctas"] == 1
    assert informe["resultados"][1]["correcta"] is False
    json_path = tmp_path / "informe.json"
    markdown_path = tmp_path / "informe.md"
    escribir_informe(informe, json_path, markdown_path)
    assert json.loads(json_path.read_text(encoding="utf-8")) == informe
    markdown = markdown_path.read_text(encoding="utf-8")
    assert "Correctas: 1 de 2." in markdown
    assert "| 2 | no | App: 1 | Tienda: 1 |" in markdown


def test_rechaza_listas_de_distinto_tamano():
    with pytest.raises(ValueError, match="mismo número"):
        evaluar([], ["Web"])


def test_vale_decide_que_cuenta_como_acierto():
    informe = evaluar([" web", "App"], ["Web", "Tienda"], vale=lambda a, b: a.strip().lower() == b.lower())
    assert [r["correcta"] for r in informe["resultados"]] == [True, False]
