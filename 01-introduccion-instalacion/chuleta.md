# Chuleta: la primera petición

| Necesitas | Se escribe |
|---|---|
| Leer las claves del `.env` | `load_dotenv()` |
| Saber si hay clave sin imprimirla | `bool(os.getenv("OPENAI_API_KEY"))` |
| Pedir una respuesta | `cliente.responses.create(model=modelo, input=peticion, store=False)` |
| Leer el texto | `respuesta.output_text` |
| Ver los tokens gastados | `respuesta.usage.total_tokens` |
| Poner un tope a la respuesta | `max_output_tokens=100` |
| Enviar solo las columnas necesarias | `ventas[["canal", "importe"]]` |
| Enviar un resumen en lugar de filas | `ventas.groupby("canal", as_index=False)["importe"].sum()` |
| Pasar una tabla pequeña a la petición | `resumen.to_dict("records")` |
