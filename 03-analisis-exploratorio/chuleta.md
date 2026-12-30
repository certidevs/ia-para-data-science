# Chuleta: exploración y respuestas con forma fija

| Necesitas | Se escribe |
|---|---|
| Calcular los cuartiles | `q1, q3 = serie.quantile([0.25, 0.75])` |
| Límites IQR | `q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)` |
| Cuántas desviaciones se aleja de la media | `zscore(serie)` |
| Marcar filas raras con varias columnas | `IsolationForest(random_state=42).fit_predict(tabla) == -1` |
| Pedir campos con tipo | `cliente.responses.parse(model=modelo, input=peticion, text_format=Hallazgo, store=False)` |
| Leer la respuesta validada | `respuesta.output_parsed` |
| Saber si llegó entera | `respuesta.status == "completed"` |
| Ver por qué se cortó | `respuesta.incomplete_details.reason` |
