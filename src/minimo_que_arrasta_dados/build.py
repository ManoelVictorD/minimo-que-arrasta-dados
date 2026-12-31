"""Constroi os artefatos de dados a partir da cascata declarada."""

from __future__ import annotations

import json
from pathlib import Path

from .calculo import Linha, Resumo, csv_seguro, linhas_cascata, resumo
from .validate import validar_linhas

RAIZ = Path(__file__).resolve().parents[2]


def construir(raiz: Path = RAIZ) -> dict[str, Resumo | list[Linha]]:
    linhas = linhas_cascata()
    problemas = validar_linhas(linhas)
    if problemas:
        raise ValueError("; ".join(problemas))
    dados: dict[str, Resumo | list[Linha]] = {"resumo": resumo(), "linhas": linhas}
    processado = raiz / "data" / "processed"
    processado.mkdir(parents=True, exist_ok=True)
    (processado / "metricas.json").write_text(
        json.dumps(dados, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8")
    (processado / "cascata.csv").write_text(csv_seguro(linhas), encoding="utf-8")
    docs = raiz / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "data.js").write_text(
        "window.DADOS_MINIMO = "
        + json.dumps(dados, ensure_ascii=False, sort_keys=True) + ";\n",
        encoding="utf-8")
    return dados


if __name__ == "__main__":
    resultado = construir()
    resumo_final = resultado["resumo"]
    assert isinstance(resumo_final, dict)
    print(f"build OK: {resumo_final['total_linhas']} linhas da cascata")
