# ADR 0001: decisões do Mínimo que Arrasta em Dados

Decisão: núcleo de regras puro e testável, interface separada, fonte e data em cada fato, frescor com gate, custo zero e identidade própria. Contexto: O salário mínimo de R$ 1.743 a partir de 01/01/2027 arrasta INSS, BPC, MEI e seguro-desemprego, mas o INPC acima do piso só sai em 12/01/2027. A cascata mistura número certo com número pendente e quem paga ou recebe erra a conta. Este dashboard completo separa certo, derivado com fórmula, cenário hipotético e pendente sem valor inventado.

Fonte e data: Decreto 13.219, 23/12/2026; INPC previsto para 12/01/2027; recorte válido até 28/02/2027.
