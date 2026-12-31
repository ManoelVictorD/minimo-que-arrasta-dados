#!/usr/bin/env python3
"""Mutacao dirigida da cascata: mutante precisa mudar o resultado."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_que_arrasta_dados.calculo import PISO_CENTAVOS, linhas_cascata  # noqa: E402

if __name__ == "__main__":
    linhas = {l["id"]: l for l in linhas_cascata()}
    mutantes = {
        "piso alterado": PISO_CENTAVOS != 174300,
        "inpc inventado": linhas["inpc"]["valor_centavos"] is not None,
        "cenario sem hipotese": "hipótese" not in linhas["cenario-inpc-2"]["formula"],
        "referencia como beneficio": linhas["inss"]["valor_centavos"] is not None,
    }
    # Mutante morto = a afirmacao errada e falsa no codigo real.
    mortos = sum(1 for errado in mutantes.values() if not errado)
    print(f"mutacao dirigida: {mortos}/{len(mutantes)} mortos")
    if mortos != len(mutantes):
        raise SystemExit("mutante sobrevivente: cascata adulterada")
