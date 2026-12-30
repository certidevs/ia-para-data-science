# Chuleta: pipelines y calidad

| Necesitas | Se escribe |
|---|---|
| Leer la ruta que se da en la orden | `sys.argv[1] if len(sys.argv) > 1 else "datos/ventas.csv"` |
| Buscar vacíos | `ventas.isna().any().any()` |
| Buscar líneas repetidas | `ventas.duplicated(["pedido_id", "producto"]).any()` |
| Buscar valores que no están en la lista | `set(ventas["canal"]).issubset(CANALES)` |
| Exigir valores únicos en un lote | `gx.expectations.ExpectColumnValuesToBeUnique(column="pedido_id")` |
| Exigir valores de una lista | `gx.expectations.ExpectColumnValuesToBeInSet(column="estado", value_set=ESTADOS)` |
| Terminar con error para que se note | `sys.exit(1)` |
| Guardar también lo que imprime | `uv run python pipeline.py \| tee -a registro.txt` |
| Comparar dos salidas | `diff salida/primera.csv salida/resumen.csv` |
| Comparar dos salidas en PowerShell | `fc.exe salida\primera.csv salida\resumen.csv` |
