"use strict";
if (window.top !== window.self) { document.documentElement.textContent = ""; }
function el(id) { return document.getElementById(id); }
var DADOS = window.DADOS_MINIMO || { resumo: {}, linhas: [] };
var ordem = { chave: "valor_centavos", reverso: true };
function reais(centavos) {
  if (centavos === null || centavos === undefined) return "não publicado";
  return (centavos / 100).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}
function filtradas() {
  var estado = el("filtro-estado").value;
  var grupo = el("filtro-grupo").value;
  var busca = el("busca").value.trim().toLowerCase();
  return DADOS.linhas.filter(function (l) {
    if (estado !== "todos" && l.estado !== estado) return false;
    if (grupo !== "todos" && l.grupo !== grupo) return false;
    if (busca && (l.item + " " + l.formula).toLowerCase().indexOf(busca) === -1) return false;
    return true;
  });
}
function detalhar(linha) {
  var caixa = el("detalhe");
  caixa.textContent = "";
  var titulo = document.createElement("h3");
  titulo.textContent = linha.item + " · " + linha.estado;
  var texto = document.createElement("p");
  texto.textContent = "Valor: " + reais(linha.valor_centavos) + ". Fórmula: " +
    linha.formula + ". Fonte: " + linha.fonte + ". Vigência: " + linha.vigencia + ".";
  caixa.appendChild(titulo); caixa.appendChild(texto);
  mostrarAba("detalhe");
}
function cartao(linha) {
  var botao = document.createElement("button");
  botao.type = "button"; botao.className = "kpi estado-" + linha.estado;
  var rotulo = document.createElement("span"); rotulo.className = "kpi-rotulo";
  rotulo.textContent = linha.item;
  var valor = document.createElement("strong"); valor.textContent = reais(linha.valor_centavos);
  var nota = document.createElement("span"); nota.className = "kpi-nota";
  nota.textContent = linha.estado + " · " + linha.formula;
  botao.appendChild(rotulo); botao.appendChild(valor); botao.appendChild(nota);
  botao.addEventListener("click", function () { detalhar(linha); });
  return botao;
}
function barras(linhas, destino) {
  destino.textContent = "";
  var comValor = linhas.filter(function (l) { return l.valor_centavos !== null; })
    .sort(function (a, b) { return b.valor_centavos - a.valor_centavos; }).slice(0, 8);
  var maior = comValor.length ? comValor[0].valor_centavos : 1;
  comValor.forEach(function (linha) {
    var botao = document.createElement("button");
    botao.type = "button"; botao.className = "barra-linha";
    var rotulo = document.createElement("span");
    rotulo.textContent = linha.item + " · " + reais(linha.valor_centavos);
    var trilho = document.createElement("span"); trilho.className = "trilho";
    var preenchimento = document.createElement("span");
    preenchimento.className = "preenchimento estado-" + linha.estado;
    preenchimento.style.width = Math.max(4, linha.valor_centavos / maior * 100) + "%";
    trilho.appendChild(preenchimento);
    botao.appendChild(rotulo); botao.appendChild(trilho);
    botao.addEventListener("click", function () { detalhar(linha); });
    destino.appendChild(botao);
  });
  if (!comValor.length) destino.textContent = "Nenhum valor publicado neste filtro.";
}
function renderizar() {
  var linhas = filtradas();
  el("status-filtro").textContent = "Painel atualizado: " + linhas.length +
    " linha(s) com os filtros atuais.";
  var kpis = el("kpis"); kpis.textContent = "";
  ["piso", "inpc"].forEach(function (id) {
    var linha = DADOS.linhas.filter(function (l) { return l.id === id; })[0];
    if (linha) kpis.appendChild(cartao(linha));
  });
  var pendentes = DADOS.linhas.filter(function (l) { return l.estado === "pendente"; }).length;
  var resumoCartao = document.createElement("div"); resumoCartao.className = "kpi";
  resumoCartao.textContent = "";
  var r1 = document.createElement("span"); r1.className = "kpi-rotulo";
  r1.textContent = "Itens pendentes no recorte";
  var r2 = document.createElement("strong"); r2.textContent = String(pendentes);
  var r3 = document.createElement("span"); r3.className = "kpi-nota";
  r3.textContent = "INPC e valores finais dos benefícios";
  resumoCartao.appendChild(r1); resumoCartao.appendChild(r2); resumoCartao.appendChild(r3);
  kpis.appendChild(resumoCartao);
  barras(linhas, el("grafico-barras"));
  var cascata = el("cascata"); cascata.textContent = "";
  linhas.forEach(function (linha) {
    var item = document.createElement("li");
    item.textContent = linha.item + " [" + linha.estado + "]: " + reais(linha.valor_centavos);
    cascata.appendChild(item);
  });
  var beneficios = el("beneficios"); beneficios.textContent = "";
  linhas.filter(function (l) { return l.grupo === "beneficio"; })
    .forEach(function (l) { beneficios.appendChild(cartao(l)); });
  barras(linhas.filter(function (l) { return l.grupo === "cenario"; }), el("cenarios"));
  var distribuicao = el("distribuicao"); distribuicao.textContent = "";
  ["certo", "derivado", "cenario", "pendente"].forEach(function (estado) {
    var total = linhas.filter(function (l) { return l.estado === estado; }).length;
    var p = document.createElement("p");
    p.textContent = estado + ": " + total + " linha(s)" +
      (linhas.length ? " (" + Math.round(total / linhas.length * 100) + "%)" : "");
    distribuicao.appendChild(p);
  });
  var ranking = el("ranking"); ranking.textContent = "";
  linhas.filter(function (l) { return l.valor_centavos !== null; })
    .sort(function (a, b) { return b.valor_centavos - a.valor_centavos; })
    .slice(0, 8).forEach(function (linha) {
      var item = document.createElement("li");
      item.textContent = linha.item + ": " + reais(linha.valor_centavos);
      ranking.appendChild(item);
    });
  var ordenadas = linhas.slice().sort(function (a, b) {
    var va = a[ordem.chave], vb = b[ordem.chave];
    if (va === null) return 1; if (vb === null) return -1;
    var cmp = va < vb ? -1 : va > vb ? 1 : 0;
    return ordem.reverso ? -cmp : cmp;
  });
  var corpo = document.querySelector("#tabela-dados tbody");
  corpo.textContent = "";
  ordenadas.forEach(function (linha) {
    var tr = document.createElement("tr");
    [linha.item, linha.grupo, linha.estado, reais(linha.valor_centavos),
     linha.formula, linha.fonte, linha.vigencia].forEach(function (valor) {
      var td = document.createElement("td"); td.textContent = valor; tr.appendChild(td);
    });
    tr.tabIndex = 0;
    tr.addEventListener("click", function () { detalhar(linha); });
    corpo.appendChild(tr);
  });
  el("vazio-tabela").hidden = linhas.length > 0;
  el("estado-dados").textContent = "Dados carregados: " + DADOS.linhas.length +
    " linhas, fonte " + (DADOS.resumo.fonte || "") + ", válido até " +
    (DADOS.resumo.validade_ate || "") + ".";
}
function mostrarAba(nome) {
  document.querySelectorAll("[data-aba]").forEach(function (botao) {
    botao.setAttribute("aria-pressed", botao.dataset.aba === nome ? "true" : "false");
  });
  document.querySelectorAll(".visao").forEach(function (secao) {
    secao.hidden = secao.id !== "visao-" + nome;
  });
}
function baixar(nome, conteudo, tipo) {
  var url = URL.createObjectURL(new Blob([conteudo], { type: tipo }));
  var a = document.createElement("a"); a.href = url; a.download = nome; a.click();
  URL.revokeObjectURL(url);
}
function csv(linhas) {
  function celula(v) {
    var t = v === null || v === undefined ? "" : String(v);
    if ("=+-@".indexOf(t.charAt(0)) !== -1) t = "'" + t;
    return '"' + t.replace(/"/g, '""') + '"';
  }
  var saida = ["id;item;grupo;estado;valor_centavos;formula;fonte;vigencia"];
  linhas.forEach(function (l) {
    saida.push([l.id, l.item, l.grupo, l.estado, l.valor_centavos, l.formula,
      l.fonte, l.vigencia].map(celula).join(";"));
  });
  return saida.join("\n") + "\n";
}
["filtro-estado", "filtro-grupo", "busca"].forEach(function (id) {
  el(id).addEventListener("input", renderizar);
  el(id).addEventListener("change", renderizar);
});
document.querySelectorAll("[data-aba]").forEach(function (botao) {
  botao.addEventListener("click", function () { mostrarAba(botao.dataset.aba); });
});
document.querySelectorAll("[data-ordenar]").forEach(function (botao) {
  botao.addEventListener("click", function () {
    if (ordem.chave === botao.dataset.ordenar) ordem.reverso = !ordem.reverso;
    else { ordem.chave = botao.dataset.ordenar; ordem.reverso = false; }
    renderizar();
  });
});
el("exportar-csv").addEventListener("click", function () {
  baixar("minimo-cascata.csv", csv(filtradas()), "text/csv;charset=utf-8");
});
el("exportar-json").addEventListener("click", function () {
  baixar("minimo-cascata.json", JSON.stringify(filtradas(), null, 2), "application/json");
});
el("copiar-resumo").addEventListener("click", function () {
  var texto = "Salário mínimo de R$ 1.743 a partir de 01/01/2027 (Decreto 13.219, " +
    "23/12/2026). INPC acima do piso pendente até 12/01/2027. INSS, BPC, MEI e " +
    "seguro-desemprego arrastados, valores finais pendentes neste recorte.";
  if (navigator.clipboard) navigator.clipboard.writeText(texto);
  el("status-filtro").textContent = "Resumo copiado.";
});
el("botao-recarregar").addEventListener("click", renderizar);
renderizar();
