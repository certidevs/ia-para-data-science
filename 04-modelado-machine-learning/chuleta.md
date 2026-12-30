# Chuleta: modelado y evaluación

| Necesitas | Se escribe |
|---|---|
| Separar por fecha | `ajuste = pedidos[pedidos["fecha_pedido"] < corte]` |
| Dejar un hueco entre las dos partes | `corte - pd.Timedelta(days=3)` |
| Validar con el tiempo en orden | `TimeSeriesSplit(n_splits=3, gap=3)` |
| Convertir texto en columnas | `OneHotEncoder(handle_unknown="ignore")` |
| Unir la preparación y el modelo | `make_pipeline(preparar, LogisticRegression())` |
| Probabilidad de que ocurra | `modelo.predict_proba(X)[:, 1]` |
| Avisar a partir de un umbral | `(probabilidades >= umbral).astype(int)` |
| Contar aciertos y fallos | `tn, fp, fn, tp = confusion_matrix(reales, avisos, labels=[0, 1]).ravel()` |
| Lo que cuestan los fallos | `200 * fn + 5 * fp` |
