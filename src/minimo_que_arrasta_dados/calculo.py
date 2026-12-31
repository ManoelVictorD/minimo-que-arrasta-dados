"""Cascata do salario minimo: certo, derivado, cenario e pendente.

Fato publicado: salario minimo de R$ 1.743 a partir de 01/01/2027
(Decreto 13.219, 23/12/2026). O INPC acima do piso so sai em
12/01/2027: ate la, qualquer numero que dependa dele e pendente,
nunca estimado como fato. Derivado e cenario carregam formula.
"""

from __future__ import annotations

from typing import TypedDict


class Linha(TypedDict):
    id: str
    item: str
    grupo: str
    estado: str
    valor_centavos: int | None
    formula: str
    fonte: str
    vigencia: str


class Resumo(TypedDict):
    piso_centavos: int
    piso_formatado: str
    vigencia: str
    inpc_data: str
    fonte: str
    validade_ate: str
    itens_arrastados: list[str]
    total_linhas: int
    por_estado: dict[str, int]

PISO_CENTAVOS = 174_300
VIGENCIA = "2027-01-01"
INPC_DATA = "2027-01-12"
FONTE = "Decreto 13.219, 23/12/2026"
VALIDADE_ATE = "2027-02-28"

BENEFICIOS = [
    ("inss", "INSS", "contribuicoes e beneficios atrelados ao piso"),
    ("bpc", "BPC", "beneficio de prestacao continuada atrelado ao piso"),
    ("mei", "MEI", "contribuicao do microempreendedor individual"),
    ("seguro-desemprego", "Seguro-desemprego", "faixas do seguro-desemprego"),
]


def formatar_reais(centavos: int | None) -> str:
    if centavos is None:
        return "não publicado"
    sinal = "-" if centavos < 0 else ""
    valor = abs(centavos)
    inteiro = f"{valor // 100:,}".replace(",", ".")
    return f"{sinal}R$ {inteiro},{valor % 100:02d}"


def linhas_cascata() -> list[Linha]:
    linhas: list[Linha] = [
        {"id": "piso", "item": "Salário mínimo mensal", "grupo": "piso",
         "estado": "certo", "valor_centavos": PISO_CENTAVOS,
         "formula": "valor publicado no decreto", "fonte": FONTE,
         "vigencia": VIGENCIA},
        {"id": "piso-dia", "item": "Piso por dia (cenário de 30 dias)",
         "grupo": "piso", "estado": "derivado",
         "valor_centavos": round(PISO_CENTAVOS / 30),
         "formula": "174300 centavos / 30 dias", "fonte": FONTE,
         "vigencia": VIGENCIA},
        {"id": "piso-hora", "item": "Piso por hora (cenário de 220 horas)",
         "grupo": "piso", "estado": "cenario",
         "valor_centavos": round(PISO_CENTAVOS / 220),
         "formula": "174300 centavos / 220 horas, divisor de cenário declarado",
         "fonte": FONTE, "vigencia": VIGENCIA},
        {"id": "piso-ano-12", "item": "Piso em 12 meses", "grupo": "piso",
         "estado": "derivado", "valor_centavos": PISO_CENTAVOS * 12,
         "formula": "174300 centavos x 12", "fonte": FONTE,
         "vigencia": VIGENCIA},
        {"id": "piso-ano-13", "item": "Piso em 13 salários (cenário)",
         "grupo": "piso", "estado": "cenario",
         "valor_centavos": PISO_CENTAVOS * 13,
         "formula": "174300 centavos x 13, cenário com décimo terceiro",
         "fonte": FONTE, "vigencia": VIGENCIA},
        {"id": "inpc", "item": "INPC acima do piso", "grupo": "pendente",
         "estado": "pendente", "valor_centavos": None,
         "formula": "índice só sai em 12/01/2027, valor não publicado",
         "fonte": "divulgação prevista para 12/01/2027",
         "vigencia": INPC_DATA},
    ]
    for bid, nome, descricao in BENEFICIOS:
        linhas.append({
            "id": bid, "item": nome, "grupo": "beneficio",
            "estado": "pendente", "valor_centavos": None,
            "formula": f"{descricao}: valor final depende de regra e índice, "
                       "não publicado neste recorte",
            "fonte": FONTE, "vigencia": VIGENCIA,
        })
        linhas.append({
            "id": f"{bid}-referencia", "item": f"{nome}: referência de 1 piso",
            "grupo": "beneficio", "estado": "derivado",
            "valor_centavos": PISO_CENTAVOS,
            "formula": "1 x piso publicado, referência de escala, não é o valor do benefício",
            "fonte": FONTE, "vigencia": VIGENCIA,
        })
    for percentual in (0, 2, 4):
        linhas.append({
            "id": f"cenario-inpc-{percentual}",
            "item": f"Cenário hipotético de reajuste de {percentual}%",
            "grupo": "cenario", "estado": "cenario",
            "valor_centavos": round(PISO_CENTAVOS * (100 + percentual) / 100),
            "formula": f"174300 centavos x {100 + percentual} / 100, hipótese, não é o INPC",
            "fonte": "cenário declarado do painel", "vigencia": INPC_DATA,
        })
    return linhas


def resumo() -> Resumo:
    linhas = linhas_cascata()
    por_estado: dict[str, int] = {}
    for linha in linhas:
        estado = str(linha["estado"])
        por_estado[estado] = por_estado.get(estado, 0) + 1
    return {
        "piso_centavos": PISO_CENTAVOS,
        "piso_formatado": formatar_reais(PISO_CENTAVOS),
        "vigencia": VIGENCIA,
        "inpc_data": INPC_DATA,
        "fonte": FONTE,
        "validade_ate": VALIDADE_ATE,
        "itens_arrastados": [nome for _, nome, _ in BENEFICIOS],
        "total_linhas": len(linhas),
        "por_estado": por_estado,
    }


def filtrar(linhas, estado="todos", grupo="todos", busca=""):
    termo = busca.strip().lower()
    saida = []
    for linha in linhas:
        if estado != "todos" and linha["estado"] != estado:
            continue
        if grupo != "todos" and linha["grupo"] != grupo:
            continue
        if termo and termo not in f"{linha['item']} {linha['formula']}".lower():
            continue
        saida.append(linha)
    return saida


def ordenar(linhas, chave="valor_centavos", reverso=True):
    com_valor = [l for l in linhas if l.get(chave) is not None]
    sem_valor = [l for l in linhas if l.get(chave) is None]
    return sorted(com_valor, key=lambda l: l[chave], reverse=reverso) + sem_valor


def csv_seguro(linhas) -> str:
    def celula(valor):
        texto = "" if valor is None else str(valor)
        if texto[:1] in ("=", "+", "-", "@"):
            texto = "'" + texto
        return '"' + texto.replace('"', '""') + '"'
    cabecalho = ["id", "item", "grupo", "estado", "valor_centavos",
                 "valor_formatado", "formula", "fonte", "vigencia"]
    saida = [";".join(cabecalho)]
    for linha in linhas:
        valores = [linha["id"], linha["item"], linha["grupo"], linha["estado"],
                   linha["valor_centavos"],
                   formatar_reais(linha["valor_centavos"]),
                   linha["formula"], linha["fonte"], linha["vigencia"]]
        saida.append(";".join(celula(v) for v in valores))
    return "\n".join(saida) + "\n"
