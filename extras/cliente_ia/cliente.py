"""Un cliente de OpenAI que apunta cada llamada en un registro sin guardar su texto.

    from openai import OpenAI
    from extras.cliente_ia.cliente import ClienteConRegistro

    ia = ClienteConRegistro(OpenAI(max_retries=4), "gpt-6-luna", "registro.jsonl")
    print(ia.responder("Resume estos recuentos: Web 120, App 80"))

La biblioteca de OpenAI ya reintenta sola los cortes de red, los errores 429 y los del
servidor: cuántas veces, lo decide `max_retries`. Aquí se añade lo que hace falta para
saber después qué pasó: cuándo, con qué modelo, cuánto tardó, cuántos tokens y si falló.
"""

import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from openai import OpenAIError


class ClienteConRegistro:
    """Pide respuestas a un modelo y deja una línea JSON por llamada."""

    def __init__(self, cliente, modelo, registro):
        self.cliente = cliente
        self.modelo = modelo
        self.registro = Path(registro)

    def responder(self, peticion):
        """Devuelve el texto de la respuesta. Si falla, lo apunta y deja pasar el error."""
        linea = {
            "fecha": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "modelo": self.modelo,
            "huella_entrada": hashlib.sha256(peticion.encode("utf-8")).hexdigest(),
        }
        inicio = time.perf_counter()
        try:
            respuesta = self.cliente.responses.create(
                model=self.modelo, input=peticion, store=False
            )
            linea["estado"] = respuesta.status
            linea["tokens_entrada"] = respuesta.usage.input_tokens
            linea["tokens_salida"] = respuesta.usage.output_tokens
            return respuesta.output_text
        except OpenAIError as error:
            linea["estado"] = type(error).__name__
            raise
        finally:
            linea["segundos"] = round(time.perf_counter() - inicio, 2)
            with self.registro.open("a", encoding="utf-8") as salida:
                salida.write(json.dumps(linea, ensure_ascii=False) + "\n")
