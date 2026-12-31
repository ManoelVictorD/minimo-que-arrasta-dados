"""Relatorio textual reproduzivel da cascata."""

from __future__ import annotations

from .calculo import formatar_reais, linhas_cascata, resumo


def relatorio() -> str:
    r = resumo()
    linhas = [
        f"Salário mínimo: {r['piso_formatado']} a partir de {r['vigencia']}",
        f"Fonte: {r['fonte']}. INPC acima do piso só em {r['inpc_data']}.",
        f"Itens arrastados: {', '.join(r['itens_arrastados'])}.",
        "",
    ]
    for linha in linhas_cascata():
        linhas.append(
            f"- {linha['item']} [{linha['estado']}]: "
            f"{formatar_reais(linha['valor_centavos'])} ({linha['formula']})")
    return "\n".join(linhas) + "\n"


if __name__ == "__main__":
    print(relatorio(), end="")
