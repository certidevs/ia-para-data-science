#!/usr/bin/env bash
# Privacidad y AI Act: trabajar con LLMs sobre datos sensibles: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en esta carpeta.
# No están `uv init` ni `uv add`: el entorno ya lo has preparado con `uv sync`.

# === Presidio en español ===

uv run python -m spacy download es_core_news_sm

uv run python anonimizar.py

# === Lo que Presidio no ve ===

uv run python anonimizar_ref.py

# === Enviar recuentos en lugar de filas ===

uv run python agregados.py
uv run python agregados.py cliente_id

# === Pedir el resumen y comprobarlo ===

uv run python resumir.py

uv run python auditar.py
