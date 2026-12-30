# Resumen sin enviar filas

[`resumen_seguro.py`](resumen_seguro.py) reúne lo que enseña el curso sobre privacidad y comprobación en tres funciones:

- `recuentos` solo cuenta columnas permitidas y se detiene si algún grupo es muy pequeño.
- `cifras_ajenas` encuentra los números de la respuesta que no salen de tus datos.
- `resumir` une las dos y pregunta al modelo que tú le pases.

```bash
uv run python -m extras.resumen_seguro.resumen_seguro estado
```

Esa orden llama a la API de OpenAI. Las [pruebas](../../tests/test_resumen_seguro.py) usan respuestas escritas a mano. La comprobación no ve dos cifras cambiadas de sitio: lee también la frase.
