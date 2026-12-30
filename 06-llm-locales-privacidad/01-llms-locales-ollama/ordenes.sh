#!/usr/bin/env bash
# LLMs locales con Ollama: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en esta carpeta.
# No están `uv init` ni `uv add`: el entorno ya lo has preparado con `uv sync`.

# === Ollama en tu ordenador ===

curl -fsSL https://ollama.com/install.sh | sh

# === Un modelo pequeño ===

ollama pull qwen3:0.6b
ollama list

ollama run qwen3:0.6b --think=false "Contesta solo con la palabra OK."

# === La primera petición desde Python ===

uv run python saludo.py

# === El modelo no abre tus ficheros ===

uv run python preguntar_sin_datos.py

# === Enviar los recuentos y comprobar ===

uv run python comparar.py

# === Buscar textos parecidos con embeddings ===

ollama pull nomic-embed-text

uv run python vectores.py
