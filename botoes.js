/* Botões da barra das páginas de produto: restaurar/maximizar (toggle tela cheia). */
function alternarJanela(btn){
  if(document.fullscreenElement){document.exitFullscreen&&document.exitFullscreen();}
  else if(document.documentElement.requestFullscreen){document.documentElement.requestFullscreen().catch(function(){});}
}
document.addEventListener('fullscreenchange',function(){
  var full=!!document.fullscreenElement;
  document.querySelectorAll('.wrestaurar').forEach(function(b){
    b.title=full?'Restaurar':'Maximizar';
    b.setAttribute('aria-label',b.title);
  });
});
