#!/usr/bin/env python3
"""Constroi metricas, CSV e dados do painel."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_que_arrasta_dados.build import construir  # noqa: E402

if __name__ == "__main__":
    dados = construir()
    print(f"dataset OK: {dados['resumo']['total_linhas']} linhas")
