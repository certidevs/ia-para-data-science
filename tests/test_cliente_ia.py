"""El cliente con registro contra un servidor simulado: no gasta saldo."""

import json

import httpx
import pytest
from openai import InternalServerError, OpenAI

from extras.cliente_ia.cliente import ClienteConRegistro

RESPUESTA = {
    "id": "r", "object": "response", "created_at": 0, "status": "completed", "model": "gpt-6-luna",
    "output": [{"id": "m", "type": "message", "status": "completed", "role": "assistant",
                "content": [{"type": "output_text", "text": "Web vende más.", "annotations": []}]}],
    "usage": {"input_tokens": 12, "output_tokens": 5, "total_tokens": 17},
}


def cliente(fallos, reintentos, registro):
    """Un cliente real de OpenAI cuyo servidor falla las primeras veces."""
    llamadas = []

    def servidor(peticion):
        llamadas.append(peticion)
        if len(llamadas) <= fallos:
            return httpx.Response(500, json={"error": {"message": "fallo simulado"}}, headers={"retry-after-ms": "1"})
        return httpx.Response(200, json=RESPUESTA)

    http = httpx.Client(transport=httpx.MockTransport(servidor))
    openai = OpenAI(api_key="simulada", http_client=http, max_retries=reintentos)
    return ClienteConRegistro(openai, "gpt-6-luna", registro), llamadas


def test_reintenta_y_apunta_la_llamada_sin_su_texto(tmp_path):
    ia, llamadas = cliente(fallos=2, reintentos=2, registro=tmp_path / "registro.jsonl")
    assert ia.responder("Web 120, App 80") == "Web vende más."
    assert len(llamadas) == 3
    texto = (tmp_path / "registro.jsonl").read_text(encoding="utf-8")
    linea = json.loads(texto)
    assert (linea["estado"], linea["tokens_entrada"], linea["tokens_salida"]) == ("completed", 12, 5)
    assert "Web 120" not in texto


def test_si_falla_siempre_queda_apuntado_y_se_ve_el_error(tmp_path):
    ia, llamadas = cliente(fallos=9, reintentos=1, registro=tmp_path / "registro.jsonl")
    with pytest.raises(InternalServerError):
        ia.responder("Web 120, App 80")
    assert len(llamadas) == 2
    assert json.loads((tmp_path / "registro.jsonl").read_text(encoding="utf-8"))["estado"] == "InternalServerError"
