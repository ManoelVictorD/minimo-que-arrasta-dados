#!/usr/bin/env python3
"""Gera o notebook de analise da cascata."""
import json
from pathlib import Path

raiz = Path(__file__).resolve().parents[1]
nb = {
    "cells": [
        {"cell_type": "markdown", "metadata": {}, "source": [
            "# Mínimo que Arrasta em Dados\n",
            "Salário mínimo de R$ 1.743 a partir de 01/01/2027 "
            "(Decreto 13.219, 23/12/2026). INPC pendente até 12/01/2027.\n"]},
        {"cell_type": "code", "execution_count": None, "metadata": {},
         "outputs": [], "source": [
            "from minimo_que_arrasta_dados.build import construir\n",
            "dados = construir()\n", "dados['resumo']"]},
    ],
    "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python",
                                "name": "python3"},
                 "language_info": {"name": "python", "version": "3.12"}},
    "nbformat": 4, "nbformat_minor": 5,
}
destino = raiz / "notebooks" / "minimo-que-arrasta-dados.ipynb"
destino.parent.mkdir(parents=True, exist_ok=True)
destino.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("notebook gerado:", destino.name)
