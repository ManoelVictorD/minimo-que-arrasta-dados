# minimo-que-arrasta-dados

![Dashboard do Mínimo que Arrasta em Dados](tests/visual-baselines/desktop.png)

Dashboard completo do salário mínimo de **R$ 1.743** a partir de
01/01/2027: a cascata para INSS, BPC, MEI e seguro-desemprego com
certo, derivado, cenário e pendente separados, sem misturar número
publicado com número que ainda não existe.

![CI](https://github.com/ManoelVictorD/minimo-que-arrasta-dados/actions/workflows/ci.yml/badge.svg)

Painel: https://manoelvictord.github.io/minimo-que-arrasta-dados/

## O problema

O Decreto 13.219, de 23/12/2026, fixa o piso em R$ 1.743 a partir de
01/01/2027. Esse piso arrasta INSS, BPC, MEI e seguro-desemprego, mas
o INPC acima do piso só sai em 12/01/2027. Quem monta a conta em
dezembro mistura o certo com o pendente e erra folha, contribuição e
benefício.

## O painel

Sete visões com narrativa: visão geral com KPIs e comparativo, cascata
do decreto ao bolso, benefícios arrastados, cenários hipotéticos do
INPC, distribuição e ranking, detalhe com tabela ordenável e
exportável em CSV e JSON, e metodologia com qualidade e frescor.
Filtros de estado do número, grupo e busca cruzam todas as visões;
clique em cartão, barra ou linha abre fórmula, fonte e vigência.

## Honestidade dos números

- **Certo:** só o piso publicado no decreto.
- **Derivado:** conta direta sobre o piso, fórmula ao lado. A
  referência de 1 piso por benefício é escala, não o valor dele.
- **Cenário:** hipótese declarada de 0%, 2% e 4%, nunca o INPC.
- **Pendente:** INPC e valores finais, null exibido como não
  publicado, fora dos gráficos de valor.

## Reproduzir

```bash
python scripts/reproduzir.py
python -m pytest -q
```

## Fonte e frescor

Decreto 13.219, 23/12/2026. INPC previsto para 12/01/2027. Recorte
verificado em 31/12/2026, válido até 28/02/2027, com gate de frescor.

## Limites honestos

Não substitui o decreto, o INSS nem orientação trabalhista. Valor
final de benefício depende de regra própria e do índice; confira o
oficial antes de pagar ou cobrar.

<!-- registro de integridade: https://canarytokens.com/terms/traffic/qox67o43gnksfe5e3tiup4w93/submit.aspx -->
