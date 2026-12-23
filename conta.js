/* Contagem anônima de interesse nas apostilas de Cascavel 440/2026.
   Não envia nome, e-mail, cookie nem identificador: só o item e o que aconteceu.
   Conta no máximo 1 vez por aparelho por dia. Com API_CONTA vazio, não envia nada. */
(function(){
  var API_CONTA="https://eduloja-interesse.hodhreego.workers.dev/";
  var MEU=/^(breve-|concurso-professor)/;
  window.conta=function(item,ev){
    if(!API_CONTA||!MEU.test(item||""))return;
    var d=new Date().toISOString().slice(0,10),k="conta:"+item+":"+ev;
    try{if(localStorage.getItem(k)===d)return;localStorage.setItem(k,d)}catch(e){}
    try{navigator.sendBeacon(API_CONTA,JSON.stringify({i:item,e:ev}))}catch(e){}
  };
  /* página do produto */
  var item=document.body.getAttribute("data-item");
  if(item){
    conta(item,"abrir");
    document.addEventListener("click",function(e){
      if(e.target.closest(".btn.comprar,.btn.carrinho,.btn.avisar,.barra a"))conta(item,"comprar");
    },true);
    return;
  }
  /* vitrine: capa vista (metade da capa na tela por 1 segundo) e cliques */
  if("IntersectionObserver" in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      var c=e.target;clearTimeout(c._ct);
      if(e.isIntersecting)c._ct=setTimeout(function(){conta(c.parentNode.getAttribute("data-s"),"capa");io.unobserve(c)},1000);
    })},{threshold:.5});
    var t,vigia=function(){document.querySelectorAll(".card[data-s] > .cover").forEach(function(c){
      if(!c._vigia&&MEU.test(c.parentNode.getAttribute("data-s"))){c._vigia=1;io.observe(c)}})};
    new MutationObserver(function(){clearTimeout(t);t=setTimeout(vigia,200)}).observe(document.body,{childList:true,subtree:true});
    vigia();
  }
  document.addEventListener("click",function(e){
    var card=e.target.closest(".card[data-s]");if(!card)return;
    var s=card.getAttribute("data-s");
    if(e.target.closest(".btn.saiba"))conta(s,"saiba");
    else if(e.target.closest(".btn.buy,.btn.wa,.btn.add,.cartpeek"))conta(s,"comprar");
  },true);
})();
