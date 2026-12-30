#!/usr/bin/env bash
# Documentar pipelines con asistencia IA: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en esta carpeta.
# No están `uv init` ni `uv add`: el entorno ya lo has preparado con `uv sync`.

# === El registro de la ejecución ===

uv run python pipeline.py | tee -a registro.txt
ls salida
