# Documentar pipelines con asistencia IA

Escribe el README de un pipeline con ayuda de un modelo: cuenta el grano en los datos, saca del código las salidas y el orden de los pasos y anota lo que no consta.

- `documentar.ipynb`
- `pipeline.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Abre la terminal en esta carpeta: los programas leen `datos/` desde aquí.

El cuaderno lee `salida/resumen.csv`. Si no has ejecutado antes `pipeline.py`, lo crea él.

Llama a la API de OpenAI: pon tu clave en el fichero `.env` de la raíz.
