/* Livros flutuantes que abrem sozinhos, viram as folhas e trocam de lugar (base: vitrine de 13/10/2026, commit 2c8bf19).
   Uso: <section class="flut" data-livros="av192|Tabuada para pintar;animais|Animais"></section>
   Páginas em /img/livro/<nome>-0..5.jpg (0 = capa).
   Av190/Av200: data-limpas="ferias|jogos" usa window.PAGINAS_LIMPAS (30 páginas internas sem carimbo
   AMOSTRA, ver paginas-limpas.js) e data-capa="<url>" mostra a capa metade colorida na diagonal
   noroeste e metade sem cor na diagonal sudeste. */
(function(){
  var sec=document.querySelector(".flut");if(!sec)return;
  var base=sec.getAttribute("data-base")||"../img/livro/";
  var L=sec.getAttribute("data-livros").split(";").map(function(s){var p=s.split("|");return{n:p[0],t:p[1]||p[0]}});
  if(!L.length)return;
  var calmo=matchMedia("(prefers-reduced-motion: reduce)").matches;
  var limpas=sec.getAttribute("data-limpas");
  var paginasLimpas=(limpas&&window.PAGINAS_LIMPAS&&window.PAGINAS_LIMPAS[limpas])||null;
  var capaUrl=sec.getAttribute("data-capa");
  function src(l,k){
    if(paginasLimpas&&k>=1)return paginasLimpas[Math.min(k,paginasLimpas.length)-1];
    if(k===0&&capaUrl)return capaUrl;
    return base+l.n+"-"+k+".jpg?v=1";
  }
  function totalPaginas(){return paginasLimpas?paginasLimpas.length:5}

  var st=document.createElement("style");
  st.textContent=
  ".flut{max-width:900px;margin:28px auto 6px;padding:22px 10px 18px;text-align:center;background:linear-gradient(180deg,#0B1E3B,#17335f);border-radius:18px;color:#fff;overflow:hidden}"+
  ".flut h2{font-size:1.35rem;margin:0 0 2px;color:#fff}.flut>p{margin:0;color:#c9d4ea;font-size:.9rem}"+
  ".fpalco{position:relative;--w:min(40vw,220px);height:calc(var(--w)*1.414 + 56px);margin-top:14px}"+
  ".fl3{position:absolute;top:26px;width:var(--w);height:calc(var(--w)*1.414);left:calc(50% - var(--w)/2);cursor:pointer;animation:fonda 5.5s ease-in-out infinite;transition:left .9s cubic-bezier(.5,.05,.25,1),transform .9s cubic-bezier(.5,.05,.25,1),opacity .5s;perspective:1700px}"+
  "@keyframes fonda{0%,100%{margin-top:0}50%{margin-top:-13px}}"+
  ".fl3.meio{z-index:5}.fl3.esq,.fl3.dir{z-index:2;opacity:.93}"+
  ".fl3.esq{left:0;transform:scale(.62) rotate(-9deg);transform-origin:0 60%}.fl3.dir{left:calc(100% - var(--w));transform:scale(.62) rotate(9deg);transform-origin:100% 60%;animation-delay:-2.2s}"+
  ".fpalco.abrindo .fl3.esq,.fpalco.abrindo .fl3.dir{opacity:.14}"+
  ".fbk{position:absolute;inset:0;transform-style:preserve-3d;transition:transform 1.6s cubic-bezier(.5,.05,.3,1)}"+
  ".fl3.aberto .fbk{transform:translateX(47%) rotateX(5deg) rotateY(-7deg)}"+
  ".fpg,.ffo{position:absolute;inset:2% 2% 2% 0;background:#fff}"+
  ".fpg{box-shadow:3px 3px 0 #f4f1e8,6px 6px 0 #e9e4d6,9px 9px 0 #ddd6c4,0 24px 50px rgba(0,0,0,.5)}"+
  ".fbk img{width:100%;height:100%;object-fit:contain;display:block;background:#fff;-webkit-user-drag:none}"+
  ".fpg:after,.ffo .ff:after{content:'';position:absolute;left:0;top:0;bottom:0;width:13%;background:linear-gradient(90deg,rgba(0,0,0,.3),transparent)}"+
  ".ffo{transform-origin:0 50%;transform-style:preserve-3d;transition:transform 1.2s cubic-bezier(.5,.05,.3,1)}"+
  ".ffo.v{transform:rotateY(calc(-165deg + var(--i)*2deg))}"+
  ".ff{box-shadow:2px 2px 0 #f4f1e8,4px 4px 0 #e9e4d6}"+
  ".ff,.fb,.fcf,.fcb{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}"+
  ".fb{transform:rotateY(180deg);background:#fff;cursor:pointer}"+
  ".fb:after{content:'';position:absolute;right:0;top:0;bottom:0;width:13%;background:linear-gradient(270deg,rgba(0,0,0,.28),transparent)}"+
  ".fcapa{position:absolute;inset:0;transform-origin:0 50%;transform-style:preserve-3d;transition:transform 1.6s cubic-bezier(.5,.05,.3,1)}"+
  ".fl3.aberto .fcapa{transform:rotateY(-168deg)}"+
  ".fcf{transform:translateZ(1.6px);box-shadow:0 20px 40px rgba(0,0,0,.45)}.fcf img{object-fit:contain}"+
  ".fcf .fcapa-cor{position:absolute;inset:0;clip-path:polygon(0 0,100% 0,0 100%)}"+
  ".fcf .fcapa-semcor{filter:grayscale(1)}"+
  ".fcb{transform:rotateY(180deg) translateZ(1.6px);background:#fff;box-shadow:0 20px 40px rgba(0,0,0,.45);cursor:pointer}"+
  ".fesp{display:none;position:absolute;left:-9px;top:2%;bottom:2%;width:15px;display:flex;flex-direction:column;pointer-events:none;transform:translateZ(3px)}"+
  ".fesp b{flex:1;position:relative}"+
  ".fesp b:before{content:'';position:absolute;left:9px;top:50%;width:3.4px;height:max(1.6px,52%);transform:translateY(-50%);border-radius:50%;background:#05070a}"+
  ".fesp b:after{content:'';position:absolute;left:0;top:50%;width:11px;height:max(1.5px,48%);transform:translateY(-52%) rotate(-9deg);border-radius:2px;background:linear-gradient(#fff,#dfe4ea 28%,#9aa2ae 62%,#4a515b)}"+
  ".fnome{font-weight:800;margin:6px 0 2px;color:#ffd45c}.fdica{font-size:.8rem;color:#b9c7e0;margin:0}"+
  "@media(prefers-reduced-motion:reduce){.fl3{animation:none}}";
  document.head.appendChild(st);

  sec.innerHTML='<h2>Folheie o caderno</h2><p>Ele abre sozinho e mostra as páginas de dentro.</p><div class="fpalco"></div><p class="fnome"></p><p class="fdica">Toque de novo para virar a folha · toque em outro livro para trocar</p>';
  var palco=sec.querySelector(".fpalco"),nome=sec.querySelector(".fnome");
  var esp=''; /* bloco de paginas soltas: sem espiral, sem perfuracao */
  function monta(el,l){
    var tot=totalPaginas(),f="";
    for(var k=tot-1;k>=1;k--)f+='<div class="ffo" style="--i:'+(k-1)+';z-index:'+(tot-k)+';transform-origin:0 50%"><div class="ff"><img alt="Página '+k+'" data-k="'+k+'"></div><div class="fb"><img alt="Página '+k+'" data-k="'+k+'"></div></div>';
    var capa=capaUrl
      ?'<img class="fcapa-semcor" alt="Capa: '+l.t+'"><img class="fcapa-cor" alt="" aria-hidden="true">'
      :'<img alt="Capa: '+l.t+'">';
    el.innerHTML='<div class="fbk"><div class="fpg"><img alt="Página" data-k="'+tot+'"></div>'+f+esp+'<div class="fcapa"><div class="fcf">'+capa+esp+'</div><div class="fcb"><img alt="Capa: '+l.t+'"></div></div></div>';
    el.querySelectorAll(".fcf img,.fcb img").forEach(function(i){i.src=src(l,0)});el._l=l;
  }
  function paginas(el){el.querySelectorAll("img[data-k]").forEach(function(i){if(!i.getAttribute("src"))i.src=src(el._l,+i.getAttribute("data-k"))})}
  var n=Math.min(3,L.length),els=[],pos=n===1?["meio"]:n===2?["meio","dir"]:["meio","dir","esq"];
  var resto=L.slice(n);
  for(var j=0;j<n;j++){var el=document.createElement("div");el.className="fl3 "+pos[j];monta(el,L[j]);palco.appendChild(el);els.push(el)}
  function meio(){return els.filter(function(e){return e.classList.contains("meio")})[0]}
  function rotulo(){nome.textContent=meio()._l.t}
  rotulo();

  var virada=0,t=null,visivel=false,dono=0,capaDesde=Date.now();   /* dono: até quando o visitante está no comando; capaDesde: quando a capa atual ficou visível (fica 3s antes de abrir) */
  function folhas(el){return Array.prototype.slice.call(el.querySelectorAll(".ffo")).reverse()}
  function abre(el){paginas(el);el.classList.add("aberto");palco.classList.add("abrindo");virada=0}
  function fecha(el){folhas(el).forEach(function(f){f.classList.remove("v")});el.classList.remove("aberto");palco.classList.remove("abrindo");virada=0;capaDesde=Date.now()}
  function vira(el){var f=folhas(el)[virada];if(!f)return false;f.classList.add("v");virada++;return true}
  function troca(novo){
    var m=meio();if(novo===m)return;
    fecha(m);
    var p=novo.classList.contains("esq")?"esq":"dir";
    m.classList.remove("meio");m.classList.add(p);novo.classList.remove("esq","dir");novo.classList.add("meio");rotulo();capaDesde=Date.now();
  }
  function gira(){   /* um dos livros de trás dá lugar a uma apostila que estava fora */
    if(!resto.length)return;
    var fora=els.filter(function(e){return e!==meio()});var e=fora[Math.floor(Math.random()*fora.length)];
    var l=resto.shift();resto.push(e._l);monta(e,l);
  }
  function auto(){
    clearTimeout(t);
    if(!visivel||calmo)return;
    var falta=dono-Date.now();if(falta>0){t=setTimeout(auto,falta+100);return}
    if(document.hidden){t=setTimeout(auto,1500);return}
    var m=meio();
    if(!m.classList.contains("aberto")){var esperaCapa=3000-(Date.now()-capaDesde);if(esperaCapa>0){t=setTimeout(auto,esperaCapa);return}abre(m);t=setTimeout(auto,2600);return}
    if(vira(m)){t=setTimeout(auto,2100);return}
    fecha(m);
    t=setTimeout(function(){
      var lados=els.filter(function(e){return e!==meio()});
      if(lados.length){troca(lados[lados.length-1]);gira()}
      t=setTimeout(auto,1800);
    },1900);
  }
  function mando(ms){ms=ms||9000;dono=Date.now()+ms;clearTimeout(t);t=setTimeout(auto,ms+100)}
  function volta(el){if(virada<=0)return false;virada--;folhas(el)[virada].classList.remove("v");return true}
  palco.addEventListener("click",function(ev){
    var el=ev.target.closest(".fl3");if(!el)return;
    if(el!==meio()){mando();troca(el);abre(el);return}
    if(!el.classList.contains("aberto")){mando();abre(el);return}
    /* pagina da esquerda (ja virada ou verso da capa): volta pra anterior e pausa mais tempo nela */
    if(ev.target.closest(".ffo.v,.fcb")){mando(16000);if(!volta(el))fecha(el);return}
    mando();if(!vira(el))fecha(el);
  });
  if(matchMedia("(hover:hover)").matches){
    palco.addEventListener("mouseover",function(ev){var el=ev.target.closest(".fl3");if(el&&el===meio()&&!el.classList.contains("aberto")&&Date.now()-capaDesde>=3000)abre(el)});
  }
  new IntersectionObserver(function(es){
    visivel=es[0].isIntersecting;clearTimeout(t);
    if(visivel){capaDesde=Date.now();t=setTimeout(auto,250)}else fecha(meio());
  },{threshold:.1}).observe(palco);
})();
