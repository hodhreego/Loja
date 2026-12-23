/* Troca as páginas de amostra com efeito de virar folha (usa IMGS, atual, troca, passo e lightbox da página). */
(function(){
  if(typeof IMGS==="undefined"||!IMGS.length)return;
  var item=document.body.getAttribute("data-item")||"";

  // A folha vira presa na lombada, curvando como papel (ver virar.js).
  function carregada(src){var i=new Image();i.src=src;return i}
  var cache={};IMGS.forEach(function(u){cache[u]=carregada(u)});
  function virar(livro,src,dir){
    var img=livro.querySelector(":scope>img");
    if(livro._fim)livro._fim();
    var velho=img.getAttribute("src");
    if(velho===src)return;
    var folhaImg=cache[dir>0?velho:src];
    if(!dir||!window.virarFolha||!folhaImg||!folhaImg.naturalWidth){img.src=src;return}
    if(dir>0)img.src=src;
    var v=virarFolha(livro,{img:folhaImg,dir:dir,dur:1300,posY:.5,z:3,sobraE:.9,sobraD:.03,sobraV:.3,aoFim:function(){img.src=src;livro._fim=null}});
    livro._fim=function(){v.parar();img.src=src;livro._fim=null};
  }
  // Ao abrir, a folha levanta um pouco e volta: mostra que dá para virar.
  function espiar(livro,proxima){
    var img=livro.querySelector(":scope>img");
    var atualSrc=img.getAttribute("src"),folhaImg=cache[atualSrc];
    if(livro._fim||!window.virarFolha||!proxima||!folhaImg||!folhaImg.naturalWidth)return;
    img.src=proxima;
    var v=virarFolha(livro,{img:folhaImg,espiar:true,dur:1600,posY:.5,z:3,sobraE:.9,sobraD:.03,sobraV:.3,aoFim:function(){img.src=atualSrc;livro._fim=null;livro._espiando=false}});
    livro._espiando=true;
    livro._fim=function(){v.parar();img.src=atualSrc;livro._fim=null;livro._espiando=false};
  }

  function montar(livro,img){
    img.parentNode.insertBefore(livro,img);livro.appendChild(img);
  }
  function novo(){var d=document.createElement("div");d.className="livro";return d}
  function barra(comLupa){
    var n=document.createElement("div");n.className="nav-livro";
    n.innerHTML='<button type="button" class="ant" aria-label="Página anterior">‹</button><span></span><button type="button" class="prox" aria-label="Próxima página">›</button>'
      +(comLupa?'<button type="button" class="lupa">Ampliar</button>':'');
    return n;
  }
  function gestos(el){
    var x=null,arrastou=false;
    el.addEventListener("pointerdown",function(e){x=e.clientX;arrastou=false});
    el.addEventListener("pointerup",function(e){
      if(x===null)return;var dx=e.clientX-x;x=null;
      if(Math.abs(dx)>35){arrastou=true;ir(atual+(dx<0?1:-1))}
    });
    el.addEventListener("click",function(e){
      e.stopPropagation();
      if(arrastou)return;
      var r=el.getBoundingClientRect();
      ir(atual+((e.clientX-r.left)<r.width*.3?-1:1));
    });
  }

  var foto=document.querySelector(".foto"),big=document.getElementById("big"),lb=document.getElementById("lb"),lbimg=document.getElementById("lbimg");
  foto.onclick=null;foto.classList.add("com-livro");
  var zoom=foto.querySelector(".zoom");if(zoom)zoom.remove();
  var l1=novo();montar(l1,big);gestos(l1);
  var n1=barra(true);foto.appendChild(n1);
  var caixa=document.createElement("div");caixa.className="lb-livro";lb.insertBefore(caixa,lbimg);
  var l2=novo();caixa.appendChild(l2);l2.appendChild(lbimg);lbimg.src=IMGS[0];gestos(l2);
  var n2=barra(false);caixa.appendChild(n2);

  function marcar(){
    [n1,n2].forEach(function(n){
      n.querySelector("span").textContent="Página "+(atual+1)+" de "+IMGS.length;
      n.querySelector(".ant").disabled=atual===0;n.querySelector(".prox").disabled=atual===IMGS.length-1;
    });
    document.querySelectorAll(".mini-img").forEach(function(b,i){b.classList.toggle("on",i===atual)});
    if(window.conta){if(atual===1)conta(item,"indice");if(atual>1)conta(item,"amostra")}
  }
  function ir(k){
    if(k<0||k>=IMGS.length||k===atual)return;
    var dir=k>atual?1:-1;atual=k;
    var aberto=lb.classList.contains("on");
    virar(l1,IMGS[k],aberto?0:dir);virar(l2,IMGS[k],aberto?dir:0);
    marcar();
  }
  window.troca=ir;
  window.passo=function(d){ir(atual+d)};
  window.lightbox=function(abrir){
    if(!abrir){lb.classList.remove("on");return}
    if(l1._fim)l1._fim();if(l2._fim)l2._fim();lbimg.src=IMGS[atual];lb.classList.add("on");
  };
  [n1,n2].forEach(function(n){
    n.addEventListener("click",function(e){e.stopPropagation();
      if(e.target.closest(".ant"))ir(atual-1);else if(e.target.closest(".prox"))ir(atual+1);else if(e.target.closest(".lupa"))lightbox(true);
    });
  });
  marcar();
  // Rolando a página ou com o mouse/dedo na capa, ela fica parada.
  var quieto=true;
  function soCapa(){quieto=false;if(l1._espiando&&l1._fim)l1._fim()}
  addEventListener("scroll",soCapa,{passive:true});
  l1.addEventListener("pointerenter",soCapa);l1.addEventListener("pointerdown",soCapa);
  setTimeout(function(){if(atual===0&&quieto&&!l1.matches(":hover"))espiar(l1,IMGS[1])},900);
})();
