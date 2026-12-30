"""Práctica 2: calcula métricas al cambiar el umbral de decisión.

Enunciado: convierte las probabilidades en clases con `>= umbral` y devuelve
la exactitud, los falsos positivos y los falsos negativos. Usa las etiquetas
0 y 1 y no cambies las listas recibidas.
"""

import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix


etiquetas = [0, 0, 1, 1]
probabilidades = [0.1, 0.6, 0.4, 0.8]


def metricas_umbral(y_real, probabilidades, umbral):
    """Devuelve las métricas para un umbral indicado."""
    raise NotImplementedError("Completa las predicciones y las métricas.")


if __name__ == "__main__":
    medio = metricas_umbral(etiquetas, probabilidades, 0.5)
    assert medio == {"accuracy": 0.5, "falsos_positivos": 1, "falsos_negativos": 1}
    alto = metricas_umbral(etiquetas, probabilidades, 0.7)
    assert alto == {"accuracy": 0.75, "falsos_positivos": 0, "falsos_negativos": 1}
    assert probabilidades == [0.1, 0.6, 0.4, 0.8]
    print("Práctica 2 resuelta.")
