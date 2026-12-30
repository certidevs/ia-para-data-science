#!/usr/bin/env bash
# Repetir el análisis con una sola orden: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en esta carpeta.
# No están `uv init` ni `uv add`: el entorno ya lo has preparado con `uv sync`.

# === Una orden para todo ===

uv run python pipeline.py
cat salida/informe.txt

# === Repetir y comprobar ===

cp salida/resumen.csv salida/primera.csv
uv run python pipeline.py
# En PowerShell: fc.exe salida\primera.csv salida\resumen.csv
diff salida/primera.csv salida/resumen.csv

# === Una fila repetida detiene el programa ===

uv run python pipeline.py salida/duplicada.csv
