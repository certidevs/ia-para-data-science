# Chuleta: modelos locales y privacidad

| Necesitas | Se escribe |
|---|---|
| Descargar un modelo | `ollama pull qwen3:0.6b` |
| Ver los que tienes | `ollama list` |
| Usar Ollama con la biblioteca de OpenAI | `OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")` |
| Buscar datos personales | `analizador.analyze(text=texto, language="es")` |
| Cambiarlos por etiquetas | `AnonymizerEngine().anonymize(text=texto, analyzer_results=hallazgos)` |
| Reconocer un formato propio | `Pattern(name="pedido", regex=r"BRJ-\d{4}-\d{4}", score=0.9)` |
| Dar un seudónimo con clave | `hmac.new(clave, dato, "sha256").hexdigest()[:12]` |
| Sacar la huella de un fichero | `hashlib.sha256(Path(fichero).read_bytes()).hexdigest()[:12]` |
| Fijar el azar | `ventas.sample(100, random_state=7)` |
| Ejecutar con las versiones exactas | `uv run --locked python repetir.py` |
