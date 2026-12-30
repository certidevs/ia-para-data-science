"""Solución de la práctica 2: validación de respuesta estructurada."""

from pydantic import BaseModel, Field, ValidationError


class RespuestaCanal(BaseModel):
    canal: str
    pedidos: int = Field(ge=0)


def validar_respuesta(datos):
    """Convierte un diccionario en una respuesta validada."""
    return RespuestaCanal.model_validate(datos)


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
