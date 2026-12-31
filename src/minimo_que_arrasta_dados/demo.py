"""Dados da demonstracao: mesma cascata do painel."""

from __future__ import annotations

from .calculo import linhas_cascata, resumo


def dados_demo() -> dict[str, object]:
    return {"resumo": resumo(), "linhas": linhas_cascata()}
