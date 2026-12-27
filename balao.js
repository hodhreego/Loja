/* Lista em balão de conversa, com "Ver mais" como no WhatsApp.
   Uso em qualquer página de produto:
     <ol class="balao" data-titulo="O que vem no pacote" data-rotulo="Jogo" data-mostra="4"><li>Nome</li>...</ol>
     <script src="../balao.js?v=1"></script>
   data-rotulo numera os itens: "Jogo 01", "Jogo 02"... */
(function(){
function monta(){
  var css = document.createElement("style");
  css.textContent =
    ".zap{position:relative;background:#d9fdd3;color:#111b21;border-radius:12px 0 12px 12px;padding:10px 12px 6px;margin:4px 10px 16px 0;box-shadow:0 1px 2px rgba(0,0,0,.35);text-align:left;font-size:15px;line-height:1.45}" +
    ".zap:after{content:'';position:absolute;top:0;right:-9px;border-style:solid;border-width:0 0 11px 10px;border-color:transparent transparent transparent #d9fdd3}" +
    ".zap .zt{display:block;font-weight:800;margin-bottom:4px;color:#111b21}" +
    ".zap ol.balao{list-style:none;margin:0;padding:0}.zap ol.balao li{margin:0;padding:1px 0;color:#111b21;font-size:15px}" +
    ".zap ol.balao li b{font-weight:800}.zap ol.balao li.zx{display:none}" +
    ".zap button{background:none;border:0;padding:6px 0 2px;margin:0;color:#027eb5;font:inherit;font-weight:700;cursor:pointer}" +
    ".zap .zh{display:block;text-align:right;font-size:11px;color:#667781;line-height:1.2}.zap .zh i{font-style:normal;color:#34a4e0;letter-spacing:-3px;margin-left:3px;padding-right:3px}";
  document.head.appendChild(css);
  Array.prototype.forEach.call(document.querySelectorAll("ol.balao"), function(ol){
    var itens = ol.querySelectorAll("li"), mostra = +ol.getAttribute("data-mostra") || 4, rot = ol.getAttribute("data-rotulo");
    var casas = Math.max(2, String(itens.length).length);
    Array.prototype.forEach.call(itens, function(li, i){
      if(rot){
        var n = String(i + 1); while(n.length < casas) n = "0" + n;
        var b = document.createElement("b"); b.textContent = rot + " " + n + " · "; li.insertBefore(b, li.firstChild);
      }
      if(i >= mostra) li.className = "zx";
    });
    var z = document.createElement("div"); z.className = "zap";
    ol.parentNode.insertBefore(z, ol);
    if(ol.getAttribute("data-titulo")){ var t = document.createElement("span"); t.className = "zt"; t.textContent = ol.getAttribute("data-titulo"); z.appendChild(t) }
    z.appendChild(ol);
    if(itens.length > mostra){
      var btn = document.createElement("button"), aberto = false;
      btn.type = "button"; btn.textContent = "... Ver mais"; btn.setAttribute("aria-expanded", "false");
      btn.addEventListener("click", function(){
        aberto = !aberto;
        Array.prototype.forEach.call(itens, function(li, i){ if(i >= mostra) li.className = aberto ? "" : "zx" });
        btn.textContent = aberto ? "Ver menos" : "... Ver mais"; btn.setAttribute("aria-expanded", String(aberto));
        if(!aberto) z.scrollIntoView({block:"center"});
      });
      z.appendChild(btn);
    }
    var d = new Date(), h = document.createElement("span"); h.className = "zh";
    h.innerHTML = ("0" + d.getHours()).slice(-2) + ":" + ("0" + d.getMinutes()).slice(-2) + "<i>✓✓</i>";
    z.appendChild(h);
  });
}
if(document.readyState === "loading") document.addEventListener("DOMContentLoaded", monta); else monta();
})();
