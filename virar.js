/* Virada de folha puxada pelo canto inferior direito: o canto levanta, a dobra corre em diagonal,
   o papel enrola e passa para a esquerda. Desenhada em canvas; só usa processamento enquanto vira.
   virarFolha(caixa, {img, dur, dir, posY, sobraE, sobraD, sobraV, espiar, aoFim}) -> {parar()}
     caixa : elemento da página (o canvas é colocado sobre ele)
     img   : <img> já carregada que está na folha
     dir   : 1 vira para a frente, -1 volta
     posY  : alinhamento vertical do recorte (0 topo, .5 centro)
     sobraE/sobraD/sobraV : área extra à esquerda, à direita e em cima/embaixo (fração da página) */
(function(){
  var FATIAS=9; /* tiras em cada metade do rolo */
  function recorta(pts,nx,ny,lim,sinal){ /* mantém o lado em que sinal*(n·p - lim) >= 0 */
    var out=[],i,a,b,da,db,t;
    for(i=0;i<pts.length;i++){
      a=pts[i];b=pts[(i+1)%pts.length];
      da=sinal*(nx*a[0]+ny*a[1]-lim);db=sinal*(nx*b[0]+ny*b[1]-lim);
      if(da>=0)out.push(a);
      if((da>=0)!==(db>=0)){t=da/(da-db);out.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t])}
    }
    return out;
  }
  window.virarFolha=function(caixa,o){
    var W=caixa.clientWidth,H=caixa.clientHeight,img=o.img;
    if(!W||!H||!img.naturalWidth){if(o.aoFim)setTimeout(o.aoFim,0);return{parar:function(){}}}
    var dpr=Math.min(window.devicePixelRatio||1,2);
    var sE=(o.sobraE||0)*W,sD=(o.sobraD||0)*W,sV=(o.sobraV||0)*H,dir=o.dir||1,dur=o.dur||1300;
    var cv=document.createElement("canvas");
    cv.className="virando";cv.setAttribute("aria-hidden","true");
    cv.width=Math.round((W+sE+sD)*dpr);cv.height=Math.round((H+2*sV)*dpr);
    cv.style.cssText="position:absolute;pointer-events:none;left:"+(-sE)+"px;top:"+(-sV)+"px;width:"+(W+sE+sD)+"px;height:"+(H+2*sV)+"px;z-index:"+(o.z||0);
    var c=cv.getContext("2d");
    /* a página é recortada uma única vez, no tamanho da tela (igual a object-fit:cover) */
    var pag=document.createElement("canvas");pag.width=Math.round(W*dpr);pag.height=Math.round(H*dpr);
    var esc=Math.max(W/img.naturalWidth,H/img.naturalHeight),sw=W/esc,sh=H/esc;
    pag.getContext("2d").drawImage(img,(img.naturalWidth-sw)/2,(img.naturalHeight-sh)*(o.posY||0),sw,sh,0,0,pag.width,pag.height);
    var FOLHA=[[0,0],[W,0],[W,H],[0,H]];

    function tela(){c.setTransform(dpr,0,0,dpr,sE*dpr,sV*dpr)}
    function caminho(p){c.beginPath();for(var i=0;i<p.length;i++)i?c.lineTo(p[i][0],p[i][1]):c.moveTo(p[i][0],p[i][1]);c.closePath()}

    function desenha(e){
      c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,cv.width,cv.height);tela();
      /* o canto inferior direito é puxado em arco para a esquerda */
      var fim=o.sobraE?1:1.2,sen=Math.sin(Math.PI*e),
          dx=(1+fim)*W*e,dy=.42*H*sen,L=Math.sqrt(dx*dx+dy*dy);
      if(L<.6){c.drawImage(pag,0,0,W,H);lombada();return}
      var nx=dx/L,ny=dy/L,r=W*(.035+.13*sen),meia=Math.PI*r,sc,a,b,i;
      if(L>=meia)sc=(L+meia)/2;
      else{a=0;b=meia;for(i=0;i<22;i++){sc=(a+b)/2;if(sc-r*Math.sin(sc/r)<L)a=sc;else b=sc}}
      var d=nx*W+ny*H-sc; /* linha da dobra: n·p = d */
      /* a folha continua presa na lombada enquanto a maior parte dela ainda não virou */
      var preso=e<.55?1:Math.max(0,1-(e-.55)/.2);
      d=Math.max(d,ny*H*preso);

      function enrolado(s){return s<=0?s:s<meia?r*Math.sin(s/r):meia-s}
      function leva(p){var s=nx*p[0]+ny*p[1]-d,m=enrolado(s)-s;return[p[0]+nx*m,p[1]+ny*m]}
      function faixa(s0,s1){var p=recorta(FOLHA,nx,ny,d+s0,1);return s1===null?p:recorta(p,nx,ny,d+s1,-1)}
      /* posiciona uma tira da folha: leva [s0,s1] para [f0,f1] ao longo de n */
      function posiciona(s0,f0,k){
        var q=k-1,t=f0-k*s0-q*d;
        c.setTransform(dpr*(1+q*nx*nx),dpr*q*nx*ny,dpr*q*nx*ny,dpr*(1+q*ny*ny),dpr*(t*nx+sE),dpr*(t*ny+sV));
      }
      function tons(s0,s1,cores){
        var g=c.createLinearGradient(nx*(d+s0),ny*(d+s0),nx*(d+s1),ny*(d+s1));
        cores.forEach(function(x){g.addColorStop(x[0],x[1])});return g;
      }

      /* 1. sombra do rolo sobre a página de baixo */
      var vivo=Math.min(1,e*5)*(1-Math.max(0,e-.8)*5),ini=d+r*.55,larg=W*(.1+.16*sen),
          sobre=recorta(FOLHA,nx,ny,d,1);
      if(sobre.length>2&&vivo>0){
        var g=c.createLinearGradient(nx*ini,ny*ini,nx*(ini+larg),ny*(ini+larg));
        g.addColorStop(0,"rgba(0,0,0,"+(.5*vivo)+")");g.addColorStop(1,"rgba(0,0,0,0)");
        caminho(sobre);c.fillStyle=g;c.fill();
      }
      /* 2. parte da folha que ainda está deitada */
      var parada=recorta(FOLHA,nx,ny,d+.7,-1);
      if(parada.length>2){c.save();caminho(parada);c.clip();c.drawImage(pag,0,0,W,H);c.restore()}

      /* 3. rolo: metade de baixo mostra a frente, metade de cima já mostra o verso */
      var G=[[0,"rgba(0,0,0,0)"],[.35,"rgba(255,255,255,.16)"],[.6,"rgba(0,0,0,.04)"],[1,"rgba(0,0,0,.42)"]],
          V=[[0,"rgb(176,170,156)"],[.45,"rgb(255,253,247)"],[1,"rgb(239,235,224)"]];
      for(i=0;i<2*FATIAS;i++){
        var a0=Math.PI*i/(2*FATIAS),a1=Math.PI*(i+1)/(2*FATIAS),s0=r*a0,s1=r*a1,
            f0=r*Math.sin(a0),f1=r*Math.sin(a1),k=(f1-f0)/(s1-s0),
            emenda=i<2*FATIAS-1?Math.min((s1-s0)*.7,.9/Math.max(.25,Math.abs(k))):0,
            p=faixa(s0,s1+emenda);
        if(p.length<3)continue;
        c.save();posiciona(s0,f0,k);caminho(p);c.clip();
        if(i<FATIAS){
          c.drawImage(pag,0,0,W,H);
          c.fillStyle=tons(0,meia/2,G);c.fillRect(-W,-H,3*W,3*H);
        }else{
          c.fillStyle=tons(meia/2,meia,V);c.fillRect(-W,-H,3*W,3*H);
          c.globalAlpha=.08;c.drawImage(pag,0,0,W,H);
        }
        c.restore();
      }
      /* 4. parte já virada, deitada por cima com o verso à mostra */
      var virada=faixa(meia,null);
      if(virada.length>2){
        var destino=virada.map(leva);
        c.save();tela();c.shadowColor="rgba(0,0,0,.45)";c.shadowBlur=W*.07*dpr;c.shadowOffsetX=-W*.012*dpr;c.shadowOffsetY=W*.018*dpr;
        caminho(destino);c.fillStyle="rgb(240,236,225)";c.fill();c.restore();
        c.save();posiciona(meia,0,-1);caminho(virada);c.clip();
        c.fillStyle=tons(meia,meia+W*.6,[[0,"rgb(240,236,225)"],[.3,"rgb(255,253,247)"],[1,"rgb(243,239,229)"]]);c.fillRect(-W,-H,3*W,3*H);
        c.globalAlpha=.08;c.drawImage(pag,0,0,W,H);c.restore();
      }
      /* 5. borda livre do papel (lado direito e de baixo) */
      tela();
      c.beginPath();
      for(i=0;i<=60;i++){var u=i/30,q=leva(u<=1?[W,H*u]:[W*(2-u),H]);i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])}
      c.lineWidth=2.4;c.strokeStyle="rgba(0,0,0,"+(.22*Math.min(1,e*6))+")";c.stroke();
      c.lineWidth=1;c.strokeStyle="rgba(255,255,255,"+(.95*Math.min(1,e*6))+")";c.stroke();
      lombada();
    }
    function lombada(){ /* dobra junto à lombada */
      tela();var m=Math.max(7,W*.04),l=c.createLinearGradient(0,0,m,0);
      l.addColorStop(0,"rgba(0,0,0,.35)");l.addColorStop(1,"rgba(0,0,0,0)");
      c.fillStyle=l;c.fillRect(0,0,m,H);
    }

    var parado=false,t0=null,raf=0;
    var teto=o.sobraE?1:.86;
    function quadro(t){
      if(parado)return;
      if(!cv.isConnected){parado=true;return}
      if(t0===null)t0=t;
      var u=Math.min(1,(t-t0)/dur),s=(1-Math.cos(Math.PI*u))/2,e;
      if(o.espiar)e=.2*Math.sin(Math.PI*u);
      else{
        if(dir<0)s=1-s;
        e=teto*s;
        if(o.sobraE)cv.style.opacity=s>.8?Math.max(0,(1-s)/.2):1;
      }
      desenha(e);
      if(u<1)raf=requestAnimationFrame(quadro);
      else{parado=true;if(o.aoFim)o.aoFim();cv.remove()}
    }
    desenha(o.espiar||dir>0?0:teto);
    if(o.sobraE&&dir<0)cv.style.opacity=0;
    caixa.appendChild(cv);
    raf=requestAnimationFrame(quadro);
    return{parar:function(){parado=true;cancelAnimationFrame(raf);cv.remove()}};
  };
})();
