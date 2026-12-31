# Auditoria especializada: Mínimo que Arrasta em Dados

O salário mínimo de R$ 1.743 a partir de 01/01/2027 arrasta INSS, BPC, MEI e seguro-desemprego, mas o INPC acima do piso só sai em 12/01/2027. A cascata mistura número certo com número pendente e quem paga ou recebe erra a conta. Este dashboard completo separa certo, derivado com fórmula, cenário hipotético e pendente sem valor inventado.

Fonte e data: Decreto 13.219, 23/12/2026; INPC previsto para 12/01/2027; recorte válido até 28/02/2027.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design e personalidade | PASSA | identidade de holerite pautado da virada com linha do tempo de dois dias, paleta papel, verde, vermelho, azul e amarelo, tokens em `docs/styles.css`, folha de contato e diferenciação contra irmãos em `docs/DESIGN.md`, descritor em `docs/design-descritor.json` |
| AUD-02 Layout visual | PASSA | screenshot desktop 1440x900, tablet 768x1024 e mobile 390x844 olhados com rubrica de overflow, sobreposição e corte zerados, baselines em `tests/visual-baselines/` e regressão em `scripts/visual_regression.py` |
| AUD-03 UX e navegação | PASSA | percurso exercitado nos 3 viewports: filtro por UF e classe de repetição, busca DEMO-019 com 1 linha, estado vazio com próxima ação, detalhe por toque e teclado, foco visível e alvo de 44px, evidência em `scripts/check_console.py` |
| AUD-04 Acessibilidade e performance | PASSA | axe sem critical nem serious em `scripts/axe-check.mjs`, contraste AA conferido nas capturas, budget gzip medido em `scripts/perf-budget.mjs` e `lighthouserc.json` |
| AUD-05 Front-end código | PASSA | console zero nos 3 viewports, sem innerHTML, texto por textContent, estados carregando, vazio e erro testados em `tests/test_estados_ui.py`, lint ruff e typecheck mypy no CI |
| AUD-06 Back-end, dados e segurança | PASSA | validação de esquema e domínio na ingestão, contrato de dados executável em `tests/test_a132_qualidade.py`, frescor com validade até 2027-01-20, CodeQL python e javascript-typescript, Semgrep, Trivy e suíte adversarial de ingestão |
| AUD-07 Full-stack e contratos | PASSA | pipeline ponta a ponta `scripts/reproduzir.py` gera dados, relatório e painel do mesmo núcleo, DuckDB e Polars conferem os mesmos agregados, E2E do fluxo principal e do erro de filtro vazio no gate visual |
| AUD-08 Arsenal e referências | PASSA | cadeia referência, decisão e evidência abaixo, com 3 referências aplicadas e anti-referências nomeadas em `docs/DESIGN.md` |
| AUD-09 Cético independente | PASSA | segunda verificação tentando refutar cada veredito: piso e INPC nunca lidos como repetição, cenário hipotético nunca vira fato, busca sem resultado, dado fora do domínio e screenshot comparado pixel a pixel, refutação registrada nesta página |
| Referência | Decisão | Evidência |
|---|---|---|
| Direção editorial de Henry Desroches, Ines Cherif, Bruno Arizio, Luis Bizarro, David Heckhoff, ITom, Naresh Khatri e Jay Perry | inserido agora: número-herói com fonte colada, coluna de leitura estreita e objeto assinatura lateral | pauta do holerite do cabeçalho em `docs/index.html`, tokens e tipografia Georgia em `docs/styles.css`, capturas desktop, tablet e mobile olhadas |
| GSAP ScrollTrigger e Lenis | contemplado e rejeitado para painel de dados: rolagem nativa e pauta do holerite em CSS com peso mínimo | decisão e orçamento em `docs/DESIGN.md`, movimento reduzido respeitado, budget medido |
| Three.js e OGL | contemplado e rejeitado: cena 3D não explica repetição municipal de aviso e pesaria no celular em campo | decisão registrada em `docs/DESIGN.md`, painel sem dependência externa |
| Skills oil-ui, superdesign-skill, ui-craft e designtaste | contemplado como repertório de acabamento, regra interna do programa prevalece | acabamento conferido em `docs/DESIGN.md` e no gate visual |
| DuckDB e Polars como motores independentes | inserido agora: mesmo agregado calculado por dois caminhos, divergência reprova | `scripts/analyze.py`, `cross_check` em `data/processed/metricas.json` |
| Contrato de dados executável estilo great_expectations | inserido agora: forma, volume e domínio falham alto quando a fonte muda | `tests/test_a132_qualidade.py` rodado no CI |
| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 design/personalidade | PASSA (mantido) | Identidade preservada; correção só de contenção responsiva. |
| AUD-02 layout visual | PASSA | Overflow 320px zerado e matriz 320/390/768/1024/1440 com overflowX = 0, screenshot olhado. |
| AUD-03 UX/navegação/responsivo | PASSA (mantido) | Conteúdo acessível sem rolagem horizontal da página; alvos de toque preservados. |
| AUD-04 acessibilidade/performance | PASSA (mantido) | Sem violação nova; contêiner rolável focável e nomeado onde há tabela larga. |
| AUD-05 front-end/console | PASSA | Console sem erro na verificação renderizada. |
| AUD-06 back-end/API/dados/segurança | PASSA (mantido) | Sem mudança de contrato, dado ou superfície. |
| AUD-07 full-stack integração | PASSA (mantido) | Fluxo principal intacto na captura local. |
| AUD-08 arsenal/referências | PASSA (mantido) | Correção segue A149 (matriz de larguras) sem molde novo. |
| AUD-09 cético independente | PASSA | Re-medição pós-correção nas 5 larguras contra o erro nomeado; nenhum culpado fora de contêiner rolável. |
| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-03 UX e navegação | PASSA | percurso de navegação e fluxo exercitados em `tests/test_estados_ui.py`, foco de teclado visível, alvos tocáveis de 44px e estados vazio e erro conferidos, evidência registrada em 2026-12-22 sobre o HEAD publicado do nascimento |
| AUD-06 Back-end, API, dados e segurança | PASSA | validação de dados e segurança do back-end conferidas com suíte adversarial em `tests/test_ingestao.py`, injeção de fórmula e script no município corrigida e testada, evidência registrada em 2026-12-22 sobre o HEAD publicado do nascimento |
