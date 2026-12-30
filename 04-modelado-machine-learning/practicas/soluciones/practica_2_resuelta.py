"""Solución de la práctica 2: métricas según el umbral."""

import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix


etiquetas = [0, 0, 1, 1]
probabilidades = [0.1, 0.6, 0.4, 0.8]


def metricas_umbral(y_real, probabilidades, umbral):
    """Devuelve las métricas para un umbral indicado."""
    predicciones = (np.asarray(probabilidades) >= umbral).astype(int)
    _, fp, fn, _ = confusion_matrix(y_real, predicciones, labels=[0, 1]).ravel()
    return {
        "accuracy": accuracy_score(y_real, predicciones),
        "falsos_positivos": int(fp),
        "falsos_negativos": int(fn),
    }


if __name__ == "__main__":
    medio = metricas_umbral(etiquetas, probabilidades, 0.5)
    assert medio == {"accuracy": 0.5, "falsos_positivos": 1, "falsos_negativos": 1}
    alto = metricas_umbral(etiquetas, probabilidades, 0.7)
    assert alto == {"accuracy": 0.75, "falsos_positivos": 0, "falsos_negativos": 1}
    assert probabilidades == [0.1, 0.6, 0.4, 0.8]
    print("Práctica 2 resuelta.")
