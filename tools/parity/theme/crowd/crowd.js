/* the crowd behind the page (MTG, 22 Dec 2026): Papi and the fans hold their breath, the ball drops in, everybody erupts, over and over, without a sound.
   A tall screen has one picture; a wide one has a side each, started together so the ball drops on the right as Papi jumps on the left. The still shows
   first; the clip loads after the page has, only on a connection that can carry it, and rests when the tab is hidden or one of the page's videos plays. */
(function(){
  var sky=document.querySelector('.sky.crowd');if(!sky)return;
  var c=navigator.connection||{},slow=c.saveData||/2g|3g/.test(c.effectiveType||''),html=document.documentElement;
  if(slow||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var wide=matchMedia('(min-width:1000px) and (min-aspect-ratio:1/1)'),all=[].slice.call(sky.querySelectorAll('video')),on=false;
  function mine(){return all.filter(function(v){return v.parentNode.classList.contains('phone')!==wide.matches;});}
  function rest(){return document.hidden||html.classList.contains('vid-on')||[].some.call(document.querySelectorAll('video'),function(o){return all.indexOf(o)<0&&!o.paused&&!o.ended;});}
  function sync(){
    if(!on)return;
    var m=mine(),still=rest();
    all.forEach(function(v){if(m.indexOf(v)<0||still)v.pause();});
    if(still)return;
    m.forEach(function(v){v.muted=true;if(!v.src)v.src=v.getAttribute('data-src');});
    if(m.every(function(v){return v.readyState>2;}))m.forEach(function(v){
      if(m[0]!==v&&Math.abs(v.currentTime-m[0].currentTime)>.25)v.currentTime=m[0].currentTime;
      if(v.paused){var p=v.play();if(p&&p.catch)p.catch(function(){});}});
    else m.forEach(function(v){if(v.networkState===0||v.preload==='none'){v.preload='auto';v.load();}});
  }
  all.forEach(function(v){
    v.addEventListener('canplay',sync);
    v.addEventListener('playing',function(){v.classList.add('go');});        /* it fades in over its still only once it really moves */
  });
  function go(){on=true;sync();
    document.addEventListener('visibilitychange',sync);
    ['play','playing','pause','ended','emptied'].forEach(function(t){document.addEventListener(t,function(e){if(all.indexOf(e.target)<0)sync();},true);});
    new MutationObserver(sync).observe(html,{attributes:true,attributeFilter:['class']});
    if(wide.addEventListener)wide.addEventListener('change',sync);}
  function soon(){(window.requestIdleCallback||function(f){setTimeout(f,300)})(go);}
  if(document.readyState==='complete')soon();else addEventListener('load',soon);
})();
