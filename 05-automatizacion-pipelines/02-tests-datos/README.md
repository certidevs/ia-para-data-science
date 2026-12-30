# Tests de calidad de datos asistidos

Comprueba cada pedido con Pydantic y el lote entero con Great Expectations, y revisa contra tus datos los tests de dbt que propone un modelo.

- `tests.ipynb`
- `schema.yml`: los tests de dbt que se revisan en la lección

Llama a la API de OpenAI: pon tu clave en el fichero `.env` de la raíz. La parte de Claude pide también `ANTHROPIC_API_KEY`.
