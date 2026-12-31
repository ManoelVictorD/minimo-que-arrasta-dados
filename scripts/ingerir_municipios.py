#!/usr/bin/env python3
"""Ingere CSV futuro da cascata com cabecalho fechado."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_que_arrasta_dados.ingestao import ingerir_csv  # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("uso: ingerir_municipios.py entrada.csv saida.json")
    linhas = ingerir_csv(Path(sys.argv[1]).read_text(encoding="utf-8"))
    Path(sys.argv[2]).write_text(
        json.dumps(linhas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(linhas)} linhas ingeridas")
