/* the moving background of Parity's sign-in screen (MTG, 22 Dec 2026; it replaced the drawn globe): it loads after the page has, only on a connection that can carry it, and rests when the tab is out of sight */
(function(){
  var v=document.querySelector('.sky video');if(!v)return;
  var c=navigator.connection||{},slow=c.saveData||/2g|3g/.test(c.effectiveType||'');
  if(slow||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  function play(){var p=v.play();if(p&&p.catch)p.catch(function(){});}
  function go(){v.muted=true;v.src=v.getAttribute('data-src');play();
    var html=document.documentElement;
    function rest(){                                                       // out of sight, or one of the page's own videos is playing
      return document.hidden||html.classList.contains('vid-on')||[].some.call(document.querySelectorAll('video'),function(o){return o!==v&&!o.paused&&!o.ended;});}
    function sync(){if(rest())v.pause();else if(v.paused)play();}
    document.addEventListener('visibilitychange',sync);
    ['play','playing','pause','ended','emptied'].forEach(function(t){document.addEventListener(t,function(e){if(e.target!==v)sync();},true);});
    new MutationObserver(sync).observe(html,{attributes:true,attributeFilter:['class']});}
  function soon(){(window.requestIdleCallback||function(f){setTimeout(f,300)})(go);}
  if(document.readyState==='complete')soon();else addEventListener('load',soon);
})();
