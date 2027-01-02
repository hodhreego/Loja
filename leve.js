/* "Leve mais atividades": marcar kits extras por R$ 2 cada na página de qualquer produto */
(function(){
  var EXTRA = 2, MAX = 2, WA = "5545999699444";
  /* Kit novo: copie um bloco e troque. A foto fica em /img/. */
  var KITS = [
    {cod:"Av190", g:"j", nome:"Férias sem Tela: 101 atividades", desc:"colorir, labirintos e recorte · 4 a 10 anos", img:"../img/ferias-av190-1.jpg"},
    {cod:"Av200", g:"j", nome:"101 Jogos para Imprimir e Jogar", desc:"cada jogo com instruções · férias", img:"../img/jogos-av200-1.jpg"},
    {cod:"Av191", g:"f", nome:"Pinte e Pontilhe por Número", desc:"48 folhas para canetinhas · 3 a 10 anos", img:"../img/kit-av191-1.jpg"},
    {cod:"Av192", g:"c", nome:"Tabuada para Pintar", desc:"24 desenhos com contas · 3º ao 6º ano", img:"../img/kit-av192-1.jpg"},
    {cod:"Av193", g:"c", nome:"Adição para Pintar", desc:"24 desenhos com contas · 1º ao 3º ano", img:"../img/kit-av193-1.jpg"},
    {cod:"Av194", g:"c", nome:"Subtração para Pintar", desc:"24 desenhos com contas · 1º ao 3º ano", img:"../img/kit-av194-1.jpg"},
    {cod:"Av195", g:"c", nome:"Divisão para Pintar", desc:"24 desenhos com contas · 4º ao 6º ano", img:"../img/kit-av195-1.jpg"},
    {cod:"Av196", g:"c", nome:"Potências para Pintar", desc:"24 desenhos com contas · 6º ano", img:"../img/kit-av196-1.jpg"},
    {cod:"Av197", g:"e", nome:"Expressões e Potências para Pintar", desc:"12 desenhos elaborados · 6º ano", img:"../img/kit-av197-1.jpg"},
    {cod:"Av198", g:"e", nome:"Inteiros: somar e subtrair", desc:"12 desenhos elaborados · 7º ano", img:"../img/kit-av198-1.jpg"},
    {cod:"Av199", g:"e", nome:"Inteiros: multiplicar e dividir", desc:"12 desenhos elaborados · 7º ano", img:"../img/kit-av199-1.jpg"}
  ];
  var VISIVEIS = 3;                    /* os outros aparecem em "Ver mais" */

  var q = function(s){ return document.querySelector(s) };
  var info = q(".info"), preco = q(".info .preco"), acoes = q(".info .acoes");
  if(!info || !preco || !acoes) return;
  var m = preco.textContent.match(/R\$\s*(\d+(?:,\d\d)?)\s*$/);
  if(!m) return;                       /* produto "em breve": sem extras */
  var base = parseFloat(m[1].replace(",", "."));
  var codEl = q(".info .cod"), cod = codEl ? codEl.textContent.trim() : "";
  var nome = q(".info h1").textContent.trim();
  function rs(v){ return "R$ " + v.toFixed(2).replace(".", ",") }
  if(cod === "Av190"){ MAX = 1; KITS = [   /* Av190: um só extra, a Caixa de Jogos */
    {cod:"Av190J", g:"j", nome:"Caixa de Jogos em Família", desc:"11 jogos para imprimir e recortar", img:"../img/ferias-av190-8.jpg"},
  ] }

  if(cod === "Av200" || cod === "Av202" || cod === "Av203"){ MAX = 1; KITS = KITS.filter(function(k){ return k.cod === "Av191" }) }   /* Av200: um só extra, o Pinte e Pontilhe */
  if(cod !== "Av190" && cod !== "Av200" && cod !== "Av202" && cod !== "Av203"){ MAX = 1; KITS = [   /* demais páginas: um só brinde (27/12/2026) */
    {cod:"Extra", g:"j", nome:"Quebra-cabeças, memória e bingo", desc:"12 quebra-cabeças, 24 pares e 8 cartelas para pintar", img:"../img/livro/jogos-0.jpg"}
  ] }
  if(document.querySelector(".extra1")) return;
  var css = document.createElement("style");
  css.textContent =
    ".leve{border:2px solid #ffbc00;border-radius:14px;padding:12px;margin:0 0 14px;background:rgba(255,188,0,.08)}" +
    ".leve h2{font-size:1.02rem;margin-bottom:2px}.leve>p{font-size:.84rem;color:var(--dim);margin-bottom:8px}" +
    ".leve label{display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.07);border:2px solid transparent;border-radius:12px;padding:8px;margin-bottom:8px;cursor:pointer}" +
    ".leve label.on{border-color:#22c55e;background:rgba(34,197,94,.16)}.leve label.off{opacity:.45;cursor:default}" +
    ".leve input[type=checkbox]{width:24px;height:24px;flex:none;accent-color:#00a650}" +
    ".leve img{width:52px;height:52px;object-fit:cover;border-radius:8px;background:#fff;flex:none}" +
    ".leve span{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.3}.leve span b{font-size:.92rem}.leve span small{font-size:.78rem;color:var(--dim)}" +
    ".leve em{font-style:normal;font-weight:900;color:#ffbc00;white-space:nowrap}" +
    ".leve-tot{font-size:1.25rem;font-weight:900;margin:4px 0 8px}" +
    ".leve input[type=email]{width:100%;font-size:16px;padding:11px;border-radius:10px;border:2px solid #cfd8ea;margin-bottom:8px}" +
    ".leve-pedir{display:block;width:100%;border:0;cursor:pointer;font-family:inherit}" +
    ".leve-mais{display:block;width:100%;background:none;border:0;color:#ffbc00;font-weight:800;font-family:inherit;font-size:.9rem;padding:4px 0 8px;cursor:pointer;text-decoration:underline}" +
    ".leve [hidden],.acoes[hidden]{display:none!important}" +
    ".leve .leve-det{background:#fff;color:#111b21;border-radius:12px;padding:10px;margin-bottom:8px;text-align:center}" +
    ".leve .leve-det img{width:100%;max-width:240px;height:auto}.leve .leve-det p{font-size:.86rem;margin-top:6px;color:#111b21}";
  document.head.appendChild(css);

  var box = document.createElement("div"); box.className = "leve";
  box.innerHTML = MAX === 1 ? "<h2>Leve também por " + rs(EXTRA) + "</h2><p>Marque para juntar ao pedido.</p>" : "<h2>Leve mais atividades por " + rs(EXTRA) + " cada</h2><p>Marque o que quiser juntar, até " + MAX + " kits.</p>";
  var sel = [], rows = [];
  /* na página de um kit com contas, os kits do mesmo tipo aparecem primeiro */
  var eu = KITS.filter(function(k){ return k.cod === cod })[0];
  var lista = KITS.filter(function(k){ return k.cod !== cod });
  if(eu && eu.g !== "f") lista.sort(function(a, b){ return (a.g === eu.g ? 0 : 1) - (b.g === eu.g ? 0 : 1) });
  lista.forEach(function(k, i){
    var l = document.createElement("label");
    var c = document.createElement("input"); c.type = "checkbox"; c.autocomplete = "off";
    var im = document.createElement("img"); im.src = k.img; im.alt = "";
    var t = document.createElement("span"), b = document.createElement("b"), s = document.createElement("small");
    b.textContent = k.nome; s.textContent = k.desc; t.appendChild(b); t.appendChild(s);
    var e = document.createElement("em"); e.textContent = "+ " + rs(EXTRA);
    [c, im, t, e].forEach(function(x){ l.appendChild(x) });
    c.addEventListener("change", function(){
      if(c.checked){ if(sel.length < MAX) sel.push(k); else c.checked = false }
      else sel.splice(sel.indexOf(k), 1);
      pinta();
    });
    if(i >= VISIVEIS) l.hidden = true;
    box.appendChild(l); rows.push({k:k, l:l, c:c});
  });
  /* Av190: caixinha na própria página com o que vem na Caixa de Jogos; fecha sozinha em 3 s (02/01/2027) */
  if(cod === "Av190" && rows[0]){
    var vb = document.createElement("button"); vb.type = "button"; vb.className = "leve-mais";
    vb.textContent = "Ver o que vem na caixa"; vb.setAttribute("aria-expanded", "false");
    var det = document.createElement("div"); det.className = "leve-det"; det.hidden = true;
    det.innerHTML = '<img src="../img/caixa-jogos-capa.jpg" alt="Capa da Caixa de Jogos em Família"><p><b>11 jogos para recortar e jogar juntos:</b> memória, dominó das figuras, trilha das férias, bingo das figuras, mímica, batalha naval, adedanha, jogo da velha e pontinhos, caça ao tesouro, desafios que mexem o corpo e cartões de conversa.</p>';
    var tm;
    var mostra = function(abrir){ det.hidden = !abrir; vb.setAttribute("aria-expanded", String(abrir)) };
    vb.addEventListener("click", function(){
      clearTimeout(tm);
      var abrir = det.hidden; mostra(abrir);
      if(abrir) tm = setTimeout(function(){ mostra(false) }, 3000);
    });
    box.insertBefore(vb, rows[0].l.nextSibling);
    box.insertBefore(det, vb.nextSibling);
  }
  if(rows.length > VISIVEIS){
    var mais = document.createElement("button"); mais.type = "button"; mais.className = "leve-mais";
    mais.textContent = "Ver mais " + (rows.length - VISIVEIS) + " atividades";
    mais.addEventListener("click", function(){ rows.forEach(function(r){ r.l.hidden = false }); mais.hidden = true });
    box.appendChild(mais);
  }
  var tot = document.createElement("div"); tot.className = "leve-tot";
  var mail = document.createElement("input"); mail.type = "email"; mail.autocomplete = "email"; mail.placeholder = "Seu e-mail do Google (Gmail) para a entrega";
  var btn = document.createElement("button"); btn.type = "button"; btn.className = "btn comprar leve-pedir"; btn.textContent = "Pedir tudo pelo WhatsApp";
  [tot, mail, btn].forEach(function(x){ box.appendChild(x) });
  var LINKS = {"Av190+Av190J": "https://chk.eduzz.com/8WPNZ1DN0P"};   /* par já cadastrado na Eduzz */
  var ez = document.createElement("a"); ez.className = "btn comprar leve-pedir"; ez.target = "_blank"; ez.rel = "noopener";
  ez.textContent = "Comprar os dois na Eduzz"; ez.hidden = true; ez.style.marginBottom = "8px"; box.insertBefore(ez, mail);
  acoes.parentNode.insertBefore(box, acoes);

  var barB = q(".barra b"), barA = q(".barra a");
  var barOrig = barA ? {t:barA.textContent, h:barA.getAttribute("href"), b:barB.textContent} : null;
  function total(){ return base + EXTRA * sel.length }
  function pinta(){
    var n = sel.length;
    rows.forEach(function(r){
      var on = sel.indexOf(r.k) >= 0;
      r.c.disabled = !on && n >= MAX;
      r.l.className = on ? "on" : (n >= MAX ? "off" : "");
    });
    tot.hidden = mail.hidden = btn.hidden = !n;
    var par = n === 1 ? LINKS[cod + "+" + sel[0].cod] : ""; ez.hidden = !par; if(par) ez.href = par;
    var seg = q(".info .seguro"); if(seg) seg.style.display = n ? "none" : "";
    acoes.hidden = !!n;
    tot.textContent = "Total: " + rs(total());
    if(barA){
      barB.textContent = n ? rs(total()) : barOrig.b;
      barA.textContent = n ? "Pedir tudo" : barOrig.t;
      barA.setAttribute("href", n ? "#" : barOrig.h);
    }
  }
  function pedir(){
    var e = mail.value.trim();
    if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)){
      mail.scrollIntoView({block:"center"}); mail.focus();
      mail.placeholder = "Escreva seu e-mail para receber os arquivos"; return;
    }
    var t = "Olá! Quero este pedido:\n\n• " + nome + " (" + cod + "): " + rs(base) + "\n" +
      sel.map(function(k){ return "• " + k.nome + " (" + k.cod + "): + " + rs(EXTRA) }).join("\n") +
      "\n\nTotal: " + rs(total()) + "\nMeu e-mail: " + e;
    window.open("https://wa.me/" + WA + "?text=" + encodeURIComponent(t), "_blank");
  }
  btn.addEventListener("click", pedir);
  /* kits para pintar: o brinde marcado vai junto para o carrinho da loja (27/12/2026) */
  if(/^Av19[1-9]$/.test(cod)){
    var slug = "kit-" + cod.toLowerCase(), CK = "loja.carrinho.v1";
    var ler = function(){ try{ return JSON.parse(localStorage.getItem(CK) || "[]") || [] }catch(err){ return [] } };
    var bc = document.createElement("button"); bc.type = "button"; bc.textContent = "Adicionar ao carrinho";
    bc.style.cssText = "display:block;width:100%;margin:8px 0 10px;padding:13px;border-radius:12px;border:2px solid #ffbc00;background:transparent;color:#ffbc00;font:inherit;font-weight:800;cursor:pointer";
    var ver = document.createElement("a"); ver.href = "../index.html"; ver.textContent = "Ver o carrinho na loja →"; ver.hidden = true;
    ver.style.cssText = "display:block;text-align:center;color:#ffbc00;font-weight:800;margin-bottom:10px";
    var grava = function(cria){
      var c = ler(), x = c.filter(function(y){ return y.slug === slug })[0];
      if(!x){ if(!cria) return; x = {slug:slug, q:1}; c.push(x) }
      if(sel.length) x.e = 1; else delete x.e;
      try{ localStorage.setItem(CK, JSON.stringify(c)) }catch(err){}
      var n = document.getElementById("cartn"); if(n) n.textContent = c.length;
      bc.textContent = "No carrinho ✓" + (x.e ? " (com o brinde)" : ""); ver.hidden = false;
    };
    bc.addEventListener("click", function(){ grava(true) });
    box.addEventListener("change", function(){ grava(false) });
    acoes.parentNode.insertBefore(bc, acoes.nextSibling);
    acoes.parentNode.insertBefore(ver, bc.nextSibling);
    if(ler().some(function(y){ return y.slug === slug && y.e })){ var c0 = box.querySelector("input[type=checkbox]"); if(c0){ c0.checked = true; c0.dispatchEvent(new Event("change")) } }
  }
  if(barA) barA.addEventListener("click", function(ev){ if(sel.length){ ev.preventDefault(); pedir() } });
  pinta();
})();
