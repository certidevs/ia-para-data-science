"""El resumen sin filas, con respuestas escritas a mano."""

import pandas as pd
import pytest

from extras.resumen_seguro.resumen_seguro import cifras_ajenas, resumir

PEDIDOS = pd.DataFrame({
    "cliente_id": range(1230),
    "estado": ["Entregado"] * 1200 + ["Devuelto"] * 30,
})


def test_el_modelo_recibe_recuentos_y_ninguna_columna_mas():
    recibido = []

    def modelo(peticion):
        recibido.append(peticion)
        return "De 1.230 pedidos, 1.200 se entregaron y 30 se devolvieron."

    assert resumir(PEDIDOS, "estado", ["estado"], modelo).startswith("De 1.230")
    assert "Entregado: 1200, Devuelto: 30" in recibido[0] and "cliente_id" not in recibido[0]


def test_se_detiene_con_una_cifra_que_no_sale_de_los_datos():
    with pytest.raises(ValueError, match="97"):
        resumir(PEDIDOS, "estado", ["estado"], lambda peticion: "Se entregó el 97 % de los pedidos.")
    assert cifras_ajenas("30 devueltos", {"Devuelto": 30, "Entregado": 1200}) == set()


def test_no_deja_salir_una_columna_prohibida_ni_un_grupo_pequeno():
    with pytest.raises(ValueError, match="no permitida"):
        resumir(PEDIDOS, "cliente_id", ["estado"], str)
    with pytest.raises(ValueError, match="menos de 50"):
        resumir(PEDIDOS, "estado", ["estado"], str, minimo=50)
