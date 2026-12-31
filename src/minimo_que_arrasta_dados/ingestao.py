"""Ingestao futura de CSV com cabecalho fechado, sem executar nada."""

from __future__ import annotations

import csv
import io

CABECALHO = ["id", "item", "grupo", "estado", "valor_centavos",
             "formula", "fonte", "vigencia"]


def ingerir_csv(texto: str) -> list[dict[str, object]]:
    leitor = csv.DictReader(io.StringIO(texto), delimiter=";")
    if leitor.fieldnames != CABECALHO:
        raise ValueError(f"cabecalho esperado: {';'.join(CABECALHO)}")
    linhas = []
    for registro in leitor:
        bruto = (registro["valor_centavos"] or "").strip()
        linhas.append({
            "id": registro["id"], "item": registro["item"],
            "grupo": registro["grupo"], "estado": registro["estado"],
            "valor_centavos": int(bruto) if bruto else None,
            "formula": registro["formula"], "fonte": registro["fonte"],
            "vigencia": registro["vigencia"],
        })
    return linhas
