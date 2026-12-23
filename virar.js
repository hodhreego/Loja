/* Virada de folha em 3D com a folha curvando (parábola), desenhada em canvas.
   Só usa processamento enquanto a folha está virando.
   virarFolha(caixa, {img, dur, dir, posY, sobraE, sobraD, espiar, aoFim}) -> {parar()}
     caixa : elemento da página (o canvas é colocado sobre ele)
     img   : <img> já carregada que está na folha
     dir   : 1 vira para a frente, -1 volta
     posY  : alinhamento vertical do recorte (0 topo, .5 centro)
     sobraE/sobraD : área extra à esquerda/direita da página (fração da largura) */
(function(){
  var N=30;
  window.virarFolha=function(caixa,o){
    var W=caixa.clientWidth,H=caixa.clientHeight,img=o.img;
    if(!W||!H||!img.naturalWidth){if(o.aoFim)setTimeout(o.aoFim,0);return{parar:function(){}}}
    var dpr=Math.min(window.devicePixelRatio||1,2);
    var sobraE=(o.sobraE||0)*W,sobraD=(o.sobraD||0)*W,dir=o.dir||1,dur=o.dur||1300;
    var cv=document.createElement("canvas");
    cv.className="virando";cv.setAttribute("aria-hidden","true");
    cv.width=Math.round((W+sobraE+sobraD)*dpr);cv.height=Math.round(H*dpr);
    cv.style.cssText="position:absolute;top:0;pointer-events:none;left:"+(-sobraE)+"px;width:"+(W+sobraE+sobraD)+"px;height:"+H+"px;z-index:"+(o.z||0);
    var c=cv.getContext("2d");
    /* a página é recortada uma única vez, no tamanho da tela (igual a object-fit:cover) */
    var pag=document.createElement("canvas");pag.width=Math.round(W*dpr);pag.height=Math.round(H*dpr);
    var esc=Math.max(W/img.naturalWidth,H/img.naturalHeight),sw=W/esc,sh=H/esc;
    pag.getContext("2d").drawImage(img,(img.naturalWidth-sw)/2,(img.naturalHeight-sh)*(o.posY||0),sw,sh,0,0,pag.width,pag.height);
    var pw=pag.width/N;

    function escuro(f){return"rgba(0,0,0,"+(.5*Math.pow(Math.max(0,Math.sin(f)),2)).toFixed(3)+")"}
    function brilho(f){return"rgba(255,255,255,"+(.22*Math.exp(-Math.pow((f-.55)/.3,2))).toFixed(3)+")"}
    function papel(f){var k=Math.round(250-70*Math.pow(Math.max(0,Math.sin(f)),3));return"rgb("+k+","+(k-4)+","+(k-15)+")"}
    function quad(a,b){c.beginPath();c.moveTo(a.x,a.t);c.lineTo(b.x,b.t);c.lineTo(b.x,b.b);c.lineTo(a.x,a.b);c.closePath()}
    function desenha(teta,alfa){
      c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,cv.width,cv.height);
      c.setTransform(dpr,0,0,dpr,sobraE*dpr,0);
      /* curva: a folha sai da lombada com um ângulo e a ponta segue com outro */
      var curva=.78*Math.sin(teta),x=0,z=0,ds=W/N,D=4.2*W,pts=[],segs=[],maxX=0,i;
      for(i=0;i<=N;i++){
        var p=D/(D-z),X=W/2+(x-W/2)*p;
        /* bordas em pixel inteiro: não aparece risco entre as tiras */
        X=Math.round(X*dpr)/dpr;pts.push({x:X,t:z*.07,b:H-z*.14,z:z});
        if(X>maxX)maxX=X;
        if(i<N){var f=teta+curva*(2*(i+.5)/N-1);segs.push({i:i,f:f,z:z+Math.sin(f)*ds/2});x+=Math.cos(f)*ds;z+=Math.sin(f)*ds}
      }
      var sen=Math.sin(teta);
      c.globalAlpha=alfa;
      /* sombra da folha sobre a página de baixo */
      var larg=W*(.1+.22*sen),g=c.createLinearGradient(maxX,0,maxX+larg,0);
      g.addColorStop(0,"rgba(0,0,0,"+(.5*sen)+")");g.addColorStop(1,"rgba(0,0,0,0)");
      c.save();c.beginPath();c.rect(0,0,W,H);c.clip();
      c.fillStyle=g;c.fillRect(maxX,0,larg,H);
      c.fillStyle="rgba(0,0,0,"+(.2*sen)+")";c.fillRect(0,0,Math.max(0,maxX),H);
      c.restore();
      var ordem=segs.slice().sort(function(a,b){return a.z-b.z});
      ordem.forEach(function(s){
        var i=s.i,a=pts[i],b=pts[i+1],frente=b.x>=a.x,
            e=frente?a:b,d=frente?b:a,
            fe=teta+curva*(2*(frente?i:i+1)/N-1),fd=teta+curva*(2*(frente?i+1:i)/N-1),
            lw=d.x-e.x;
        if(lw<.05)return;
        var topo=Math.min(e.t,d.t),alt=Math.max(e.b,d.b)-topo;
        function tira(alfaImg){
          c.save();quad(e,d);c.clip();c.globalAlpha=alfaImg;
          if(!frente){c.translate(2*e.x+lw,0);c.scale(-1,1)} /* no verso a impressão aparece espelhada */
          c.drawImage(pag,i*pw,0,pw,pag.height,e.x,topo,lw,alt);
          c.restore();
        }
        function tom(f1,f2){var g=c.createLinearGradient(e.x,0,d.x,0);g.addColorStop(0,f1);g.addColorStop(1,f2);quad(e,d);c.fillStyle=g;c.fill()}
        if(frente){
          tira(alfa);
          tom(escuro(fe),escuro(fd));
          tom(brilho(fe),brilho(fd));
        }else{
          /* verso do papel: creme, com a impressão da frente aparecendo de leve */
          tom(papel(fe),papel(fd));
          tira(alfa*.09);
        }
      });
      /* contorno da folha: realça a parábola */
      c.lineWidth=1;c.strokeStyle="rgba(0,0,0,"+(.35*sen)+")";
      ["t","b"].forEach(function(k){c.beginPath();pts.forEach(function(q,j){j?c.lineTo(q.x,q[k]):c.moveTo(q.x,q[k])});c.stroke()});
      var fim=pts[N];c.lineWidth=1.6;c.strokeStyle="rgba(255,255,255,"+Math.min(.9,sen*1.4)+")";
      c.beginPath();c.moveTo(fim.x,fim.t);c.lineTo(fim.x,fim.b);c.stroke();
      /* dobra junto à lombada */
      var l=c.createLinearGradient(0,0,Math.max(7,W*.04),0);
      l.addColorStop(0,"rgba(0,0,0,.35)");l.addColorStop(1,"rgba(0,0,0,0)");
      c.fillStyle=l;c.fillRect(0,0,Math.max(7,W*.04),H);
      c.globalAlpha=1;
    }

    var parado=false,t0=null,raf=0;
    var teto=o.sobraE?Math.PI:Math.PI*.84;
    function quadro(t){
      if(parado)return;
      if(!cv.isConnected){parado=true;return}
      if(t0===null)t0=t;
      var u=Math.min(1,(t-t0)/dur),e=(1-Math.cos(Math.PI*u))/2,teta,alfa=1;
      if(o.espiar)teta=1.05*Math.sin(Math.PI*u);
      else{e=dir>0?e:1-e;teta=teto*e;if(o.sobraE&&e>.78)alfa=Math.max(0,(1-e)/.22)}
      desenha(teta,alfa);
      if(u<1)raf=requestAnimationFrame(quadro);
      else{parado=true;if(o.aoFim)o.aoFim();cv.remove()}
    }
    desenha(o.espiar||dir>0?0:teto,o.sobraE&&dir<0?0:1);
    caixa.appendChild(cv);
    raf=requestAnimationFrame(quadro);
    return{parar:function(){parado=true;cancelAnimationFrame(raf);cv.remove()}};
  };
})();
