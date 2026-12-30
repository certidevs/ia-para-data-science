#!/usr/bin/env bash
# Comprobar que el cuaderno se repite desde cero: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en esta carpeta.
# No están `uv init` ni `uv add`: el entorno ya lo has preparado con `uv sync`.

# === Prepara el proyecto antes de arrancar el kernel ===

uv sync --locked

# === Ejecuta todas las celdas con un kernel nuevo ===

uv run jupyter nbconvert --to notebook --execute reproducir-cuaderno.ipynb
