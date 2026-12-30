"""Práctica 2: valida una respuesta estructurada sin llamar a un modelo.

Enunciado: valida diccionarios con las claves `canal` y `pedidos`. El canal debe
ser texto y los pedidos un entero no negativo. Devuelve el modelo validado y
lanza `ValidationError` si falta una clave o el valor no cumple la regla.
"""

from pydantic import BaseModel, Field, ValidationError


class RespuestaCanal(BaseModel):
    canal: str
    pedidos: int = Field(ge=0)


def validar_respuesta(datos):
    """Convierte un diccionario en una respuesta validada."""
    raise NotImplementedError("Completa la validación del modelo Pydantic.")


if __name__ == "__main__":
    valida = validar_respuesta({"canal": "Web", "pedidos": 3})
    assert valida.canal == "Web"
    assert valida.pedidos == 3
    for datos in ({"canal": "Web", "pedidos": -1}, {"pedidos": 2}):
        try:
            validar_respuesta(datos)
        except ValidationError:
            pass
        else:
            raise AssertionError(f"Debía rechazar: {datos}")
    print("Práctica 2 resuelta.")
