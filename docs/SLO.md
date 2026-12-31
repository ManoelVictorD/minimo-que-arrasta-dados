# Objetivos de nível de serviço: Mínimo que Arrasta em Dados


## Contexto

O salário mínimo de R$ 1.743 a partir de 01/01/2027 arrasta INSS, BPC, MEI e seguro-desemprego, mas o INPC acima do piso só sai em 12/01/2027. A cascata mistura número certo com número pendente e quem paga ou recebe erra a conta. Este dashboard completo separa certo, derivado com fórmula, cenário hipotético e pendente sem valor inventado.

Fonte e data: Decreto 13.219, 23/12/2026; INPC previsto para 12/01/2027; recorte válido até 28/02/2027. Recorte declarado: o produto trabalha só com o que a fonte publica; o que a fonte não publica entra como não publicado, nunca como zero inventado. Frescor com validade declarada e gate que falha ao vencer, para ninguém usar regra vencida sem perceber.

## Regras do produto

- Certo: só o piso publicado no decreto.
- Derivado: conta direta sobre o piso com fórmula ao lado.
- Cenário: hipótese declarada de divisor ou percentual, nunca fato.
- Pendente: INPC e valores finais dos benefícios, valor null exibido como não publicado.
- Filtros de estado, grupo e busca cruzam KPIs, gráficos, ranking e tabela exportável.

## Stack e operação

Python 3.12 reproduzível, dados CSV e JSON versionados, dashboard estático em holerite pautado com sete visões, sem coleta de dado pessoal. Custo zero, código aberto MIT, português do Brasil, sem coleta de dado pessoal, sem segredo em código e sem rede desnecessária. Estados de carregamento, vazio e erro são tratados na interface; entrada extrema não quebra o fluxo e erro aparece em linguagem comum.

## Verificação

Testes automatizados, cobertura com piso medido, mutação dirigida quando o modelo a traz, fuzz de entradas, lint, typecheck, gate visual com console silencioso e acessibilidade, orçamento de performance e CI completo no GitHub. Detalhe executável em docs/MATRIZ-TESTES.md e vereditos em docs/ESPECIALISTAS.md.
