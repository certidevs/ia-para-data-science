# Privacidad y AI Act: trabajar con LLMs sobre datos sensibles

Qué enviar a un modelo de lenguaje y qué no: limpiar textos con Presidio, enviar solo agregados y dejar un registro de cada petición.

- `agregados.py`
- `anonimizar.py`
- `anonimizar_ref.py`
- `auditar.py`
- `idiomas.yml`: qué modelo de spaCy usa Presidio para leer español
- `registro.jsonl`
- `resumir.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Abre la terminal en esta carpeta: los programas leen `datos/` desde aquí.

`resumir.py` llama a la API de OpenAI: pon tu clave en el fichero `.env` de la raíz.
