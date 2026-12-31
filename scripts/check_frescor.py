#!/usr/bin/env python3
"""Falha alto quando o recorte passa da validade declarada."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_que_arrasta_dados.validate import frescor_vencido, validar_manifesto

if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    manifesto = validar_manifesto(raiz / "data" / "raw" / "manifest.json")
    if frescor_vencido(manifesto["validade_ate"]):
        raise SystemExit(
            f"recorte vencido em {manifesto['validade_ate']}: coletar o INPC "
            "e os valores finais antes de republicar")
    print("frescor ok, valido ate", manifesto["validade_ate"])
