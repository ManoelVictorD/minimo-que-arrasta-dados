"""Validacao da cascata: estado fechado e pendente sem valor."""

from __future__ import annotations

ESTADOS = {"certo", "derivado", "cenario", "pendente"}
GRUPOS = {"piso", "beneficio", "cenario", "pendente"}


def validar_linhas(linhas) -> list[str]:
    problemas: list[str] = []
    ids = set()
    for linha in linhas:
        if linha["id"] in ids:
            problemas.append(f"id repetido: {linha['id']}")
        ids.add(linha["id"])
        if linha["estado"] not in ESTADOS:
            problemas.append(f"estado fora do conjunto: {linha['id']}")
        if linha["grupo"] not in GRUPOS:
            problemas.append(f"grupo fora do conjunto: {linha['id']}")
        if linha["estado"] == "pendente" and linha["valor_centavos"] is not None:
            problemas.append(f"pendente com valor inventado: {linha['id']}")
        if linha["estado"] != "pendente" and not isinstance(linha["valor_centavos"], int):
            problemas.append(f"valor ausente fora de pendente: {linha['id']}")
        if not linha["formula"] or not linha["fonte"]:
            problemas.append(f"formula ou fonte ausente: {linha['id']}")
    return problemas


import json
from datetime import date
from pathlib import Path


def validar_manifesto(caminho) -> dict:
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    if dados.get("validade_ate") != "2027-02-28":
        raise ValueError("validade do manifesto inesperada")
    return dados


def frescor_vencido(validade_ate: str, hoje: date | None = None) -> bool:
    return (hoje or date.today()) > date.fromisoformat(validade_ate)
