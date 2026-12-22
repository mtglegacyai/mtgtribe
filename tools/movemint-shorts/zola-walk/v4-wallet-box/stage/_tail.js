 confetti(t);
 // captions
 const cap=$('#cap');let html='';
 for(const g of TL.caps){if(t>=g.t0&&t<g.t1){
   html=g.w.map(w=>{const a=(t-w.a)/0.18;if(t<w.a)return '';const s=a<1?0.6+0.4*eb(a):1;
     return `<span class="w${w.k?' k':''}${(t>=w.a&&t<w.b+0.08&&!w.k)?' on':''}" style="transform:scale(${s.toFixed(3)})">${w.w}</span>${w.em==='wallet'?`<img class="emw" src="wallet.svg" alt="" style="transform:scale(${s.toFixed(3)})">`:w.em?`<span class="em" style="transform:scale(${s.toFixed(3)})">${w.em}</span>`:''}`}).join('');break}}
 cap.innerHTML=html;cap.style.transform='';{const r=[...cap.children].reduce((s,e)=>s+e.offsetWidth+28,0);if(r>1010)cap.style.transform=`scale(${(1010/r).toFixed(3)})`;}
 // the link pill: bottom band, then centre stage for the call to action
 const pw=$('#pillw');
 const k1=eo((t-C.cta)/0.55);const y0=1515,y1=1080;const sc=1+0.32*k1+0.05*Math.max(0,1-((t-C.tap)/0.3))*(t>=C.tap?1:0);
 const yy=y0+(y1-y0)*k1;
 pw.style.left=(540-pw.offsetWidth/2)+'px';pw.style.top=(yy-pw.offsetHeight/2)+'px';pw.style.transform=`scale(${sc})`;
 $('#hand').style.transform=`translateX(${Math.sin(t*7)*10}px)`;
 const sp=((t%2.6)/2.6);$('#shine').style.left=(-160+sp*1100)+'px';
 ['p1','p2','p3','p4'].forEach((id,i)=>{$('#'+id).className=(t>=C.spell[i]&&t<C.spellEnd)||(t>=C.end+0.2)?'on':''});
 const rp=$('#ripple'),ra=(t-C.tap)/0.7;
 if(ra>0&&ra<1){rp.style.opacity=1-ra;const w=pw.offsetWidth*(1+ra*0.5),h=110*(1+ra*1.2);rp.style.width=w+'px';rp.style.height=h+'px';rp.style.marginLeft=(-w/2+20)+'px';rp.style.marginTop=(-h/2)+'px'}else rp.style.opacity=0;
 const en=$('#end');en.style.opacity=cl((t-C.end)/0.4);en.style.transform=`translateY(${(1-eo((t-C.end)/0.5))*60}px)`;
 return true;
};
document.fonts.ready.then(()=>{window.READY=true});
