#!/usr/bin/env python3
"""Regenera os dados do dashboard hard."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_que_arrasta_dados.build import construir  # noqa: E402

if __name__ == "__main__":
    construir()
    print("dashboard regenerado: docs/data.js")
