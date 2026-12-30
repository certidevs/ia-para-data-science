#!/usr/bin/env bash
# Entregar un análisis que otra persona repita: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en esta carpeta.
# Esta carpeta es un proyecto propio: su pyproject.toml y su uv.lock ya están hechos.

# === Los parámetros a la vista ===

uv run python analisis.py

# === El mismo resultado dos veces ===

uv run python doble.py analisis.py
uv run python doble.py muestra.py
uv run python doble.py muestra.py 7

# === Los mismos datos y el total esperado ===

uv run python repetir.py
uv run python repetir.py datos/ventas_semana.csv

# === Las decisiones, por escrito ===

uv run python registrar.py

# === El paquete que entregas ===

uv run python empaquetar.py
uv run python -m zipfile -e entrega.zip ../entrega
uv run --directory ../entrega --locked python repetir.py
