# Evaluador de respuestas

[`evaluador.py`](evaluador.py) compara lo que contesta un modelo con las respuestas correctas que has escrito tú y guarda el informe en JSON y en Markdown.

```python
from extras.evaluador_salidas.evaluador import escribir_informe, evaluar

informe = evaluar(["Web", " tienda"], ["Web", "Tienda"], vale=lambda a, b: a.strip().lower() == b.lower())
escribir_informe(informe, "salida/informe.json", "salida/informe.md")
```

Con `vale` decides qué cuenta como acierto. Las [pruebas](../../tests/test_evaluador.py) no llaman a ningún modelo.
