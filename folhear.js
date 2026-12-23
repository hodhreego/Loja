/* Troca as páginas de amostra com efeito de virar folha (usa IMGS, atual, troca, passo e lightbox da página). */
(function(){
  if(typeof IMGS==="undefined"||!IMGS.length)return;
  var item=document.body.getAttribute("data-item")||"";
  IMGS.forEach(function(u){var i=new Image();i.src=u});

  // A folha gira em 3D presa na lombada. A transparência vai só nas faces: opacidade
  // no elemento que gira achata o 3D no navegador.
  function virar(livro,src,dir){
    var img=livro.querySelector(":scope>img");
    if(livro._fim)livro._fim();
    var velho=img.getAttribute("src");
    if(velho===src)return;
    if(!dir||!img.animate){img.src=src;return}
    var f=folha(dir>0?velho:src);
    if(dir>0)img.src=src;
    livro.appendChild(f);
    var a="rotateY(0deg)",b="rotateY(-180deg)",op={duration:1200,easing:"cubic-bezier(.45,.1,.35,1)",fill:"both"};
    var an=f.animate(dir>0?[{transform:a},{transform:b}]:[{transform:b},{transform:a}],op);
    f.querySelectorAll(":scope>div").forEach(function(face){
      face.animate(dir>0?[{opacity:1},{opacity:1,offset:.75},{opacity:0}]:[{opacity:0},{opacity:1,offset:.25},{opacity:1}],op);
    });
    f.querySelectorAll("i").forEach(function(s){s.animate([{opacity:0},{opacity:.7,offset:.5},{opacity:0}],op)});
    livro._fim=function(){an.onfinish=null;an.cancel();img.src=src;f.remove();livro._fim=null};
    an.onfinish=livro._fim;
  }
  function folha(frente){
    var f=document.createElement("div");f.className="folha";
    f.innerHTML='<div class="frente"><img alt=""><i></i></div><div class="verso"><i></i></div>';
    f.querySelector("img").src=frente;
    return f;
  }
  // Ao abrir, a folha levanta um pouco e volta: mostra que dá para virar.
  function espiar(livro,proxima){
    var img=livro.querySelector(":scope>img");
    if(livro._fim||!img.animate||!proxima)return;
    var atualSrc=img.getAttribute("src"),f=folha(atualSrc);
    img.src=proxima;livro.appendChild(f);
    var an=f.animate([{transform:"rotateY(0deg)"},{transform:"rotateY(-48deg)",offset:.5},{transform:"rotateY(0deg)"}],{duration:1500,easing:"ease-in-out",fill:"both"});
    livro._fim=function(){an.onfinish=null;an.cancel();img.src=atualSrc;f.remove();livro._fim=null};
    an.onfinish=livro._fim;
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
  setTimeout(function(){if(atual===0)espiar(l1,IMGS[1])},900);
})();
