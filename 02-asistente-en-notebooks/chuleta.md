# Chuleta: cuadernos y código generado

| Necesitas | Se escribe |
|---|---|
| Quitar espacios y unificar mayúsculas | `df["Ciudad"].astype("string").str.strip().str.title()` |
| Comparar sin mirar las mayúsculas | `df["Producto"].str.casefold()` |
| Cambiar valores en la tabla, no en una copia | `df.loc[df["Ciudad"].isna(), "Ciudad"] = "Sin ciudad"` |
| Unir sin duplicar filas | `base.merge(ciudades, on="Ciudad", how="left", validate="m:1", indicator=True)` |
| Contar lo que no encontró pareja | `cruce["_merge"].eq("left_only").sum()` |
| Comprobar que el fichero es el de siempre | `hashlib.sha256(ruta.read_bytes()).hexdigest()` |
| Instalar las mismas versiones | `uv sync --locked` |
| Ejecutar el cuaderno entero desde cero | `uv run jupyter nbconvert --to notebook --execute cuaderno.ipynb` |
