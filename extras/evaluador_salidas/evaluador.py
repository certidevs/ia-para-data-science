"""Evalúa respuestas escritas a mano y genera un informe reutilizable."""

import json
from pathlib import Path


def evaluar(respuestas, esperadas, vale=None):
    """Compara dos listas del mismo tamaño y devuelve un informe.

    `vale(obtenido, esperado)` decide si una respuesta es correcta. Sin ella, las dos
    tienen que ser idénticas. Para no contar como error una mayúscula o un espacio:
    `vale=lambda a, b: a.strip().lower() == b.lower()`.
    """
    vale = vale or (lambda obtenido, esperado: obtenido == esperado)
    if len(respuestas) != len(esperadas):
        raise ValueError("Debes dar el mismo número de respuestas y esperadas.")
    resultados = []
    for caso, (obtenido, esperado) in enumerate(zip(respuestas, esperadas), 1):
        resultados.append({
            "caso": caso,
            "correcta": bool(vale(obtenido, esperado)),
            "obtenido": obtenido,
            "esperado": esperado,
        })
    return {
        "total": len(resultados),
        "correctas": sum(r["correcta"] for r in resultados),
        "resultados": resultados,
    }


def texto_tabla(valor):
    """Evita que el texto rompa las columnas de una tabla Markdown."""
    return str(valor).replace("|", "\\|").replace("\n", " ")


def escribir_informe(informe, ruta_json, ruta_markdown):
    """Guarda el informe en JSON y en Markdown."""
    ruta_json = Path(ruta_json)
    ruta_markdown = Path(ruta_markdown)
    ruta_json.write_text(
        json.dumps(informe, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    lineas = [
        "# Informe de evaluación",
        "",
        f"Correctas: {informe['correctas']} de {informe['total']}.",
        "",
        "| Caso | Correcta | Obtenido | Esperado |",
        "|---:|---|---|---|",
    ]
    for resultado in informe["resultados"]:
        correcta = "sí" if resultado["correcta"] else "no"
        lineas.append(
            f"| {resultado['caso']} | {correcta} | "
            f"{texto_tabla(resultado['obtenido'])} | "
            f"{texto_tabla(resultado['esperado'])} |"
        )
    ruta_markdown.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return ruta_json, ruta_markdown
