const av=$('#av');let lastF=-1,fitted=false;
window.R=async function(t){
 if(!fitted){fitted=true;document.querySelectorAll('#tz .bg').forEach(b=>{let fs=112;b.parentNode.style.opacity=1;while(b.scrollWidth>1000&&fs>60){fs-=4;b.style.fontSize=fs+'px'}b.parentNode.style.opacity=0})}
 const f=Math.min(Math.floor(t*TL.fps+1e-6),TL.avN-1);
 if(f!==lastF){lastF=f;av.src=`av/f${String(f+1).padStart(5,'0')}.jpg`;await av.decode().catch(()=>{})}
 const zp=TL.punch.reduce((m,p)=>t>=p[0]?p:m,[0,1]);const zk=sm((t-zp[0])/1.2);
 const zprev=TL.punch.reduce((m,p,i,arr)=>p===zp&&i>0?arr[i-1][1]:m,1.0);
 av.style.transform=`scale(${zprev+(zp[1]-zprev)*zk})`;
 $('#dim').style.opacity=.62*sm((t-C.end)/0.5);
 // hook, with the wallet and a question mark below it
 const hk=$('#hook'),hq=eo((t-C.hookOut)/0.35),ho=t<C.hookOut?1:1-hq;hk.style.opacity=ho;
 hk.style.transform=`translateY(${-140*(t<C.hookOut?0:hq)}px) scale(${1+0.025*Math.sin(t*5)*(t>0.05?1:0)})`;
 const hw=$('#hwl');hw.style.opacity=ho;hw.style.transform=`translateY(${(t<C.hookOut?0:hq)*160+Math.sin(t*3)*10}px) rotate(${Math.sin(t*2.2)*4}deg) scale(${1-0.3*(t<C.hookOut?0:hq)})`;
 hw.querySelector('.hq').style.transform=`scale(${1+0.08*Math.sin(t*6)}) rotate(${Math.sin(t*3)*8}deg)`;
 TL.titles.forEach((s,i)=>{const e=$('#st'+i),a=(t-s.t0)/0.32,b=(s.t1-t)/0.22;
  if(t<s.t0||t>s.t1){e.style.opacity=0;return}
  const k=a<1?eb(a):1;e.style.opacity=Math.min(cl(a*1.6),cl(b));e.style.transform=`rotateX(${(1-cl(a))*-80}deg) scale(${0.7+0.3*k})`;});
 // R: the delivery box, round after round
 if(panel('#sR',t,C.sR0,C.sR1)){
  BOX.forEach((e,k)=>{const d=C.drop[k],a=(t-d)/0.55,out=(t-nxt(k))/0.4;
   if(t<d-0.3||out>1){e.style.opacity=0;return}
   const y=t<d?-330+(t-d+0.3)/0.3*0:230-560*(1-eb(cl(a)));e.style.opacity=t<d?0:cl(a*4)*(1-cl(out));
   e.style.left=(70-420*eo(cl(out)))+'px';e.style.top=(t<d?-330:y)+'px';
   const sq=t>=d+0.45&&t<d+0.7?Math.sin((t-d-0.45)/0.25*Math.PI)*0.06:0;
   e.style.transform=`scale(${1+sq},${1-sq}) rotate(${(1-eo(cl(a)))*-8}deg)`;
   const o=C.open[k],la=(t-o)/0.4;
   const lk=t<o?0:eb(cl(la));e.querySelector('.lid').style.transform=t<o?`rotate(${Math.sin(t*9)*(t>d+0.6?1.2:0)}deg)`:`translate(${-8*lk}px,${-74*lk}px) rotate(${-12*lk}deg)`;
   e.querySelector('.glow').setAttribute('opacity',t<o?0:(0.55+0.3*Math.sin(t*8))*cl(la*2));});
  // the stamps: Every Round, then Round 1, 2, 3
  const ST=[[C.every,C.r[0]],[C.r[0],C.r[1]],[C.r[1],C.r[2]],[C.r[2],C.sR1+1]];
  ST.forEach(([a0,a1],i)=>{const e=$('#stp'+i);if(t<a0||t>=a1){e.style.opacity=0;return}
   const a=(t-a0)/0.35;e.style.opacity=cl(a*3);e.style.transform=`rotateX(${(1-eo(a))*-90}deg) scale(${a<1?1.4-0.4*eb(a):1})`});
  // the wallet: in when the box arrives, a little bump on every landing
  const wl=$('#wlR');let hit=-9;TOK.forEach(d=>{if(t>=d.t0+0.62)hit=Math.max(hit,d.t0+0.62)});
  const hb=Math.max(0,1-(t-hit)/0.28);
  wl.style.transform=`translateY(${Math.sin(t*3)*5}px) scale(${pop(wl,t,C.arrives,.45)*(1+0.1*hb)})`;
  wl.querySelector('img').style.filter=`drop-shadow(0 10px 18px rgba(0,0,0,.55)) drop-shadow(0 0 ${10+30*hb}px rgba(127,245,234,${.3+.6*hb}))`;
  // the tokens: up out of the box, then an arc into the wallet
  TOK.forEach(d=>{const a=(t-d.t0)/0.65,e=d.e;if(a<0||a>=1){e.style.opacity=0;return}
   let x,y,s,o=1;
   if(a<0.3){const u=a/0.3;x=210;y=300-110*eo(u);s=0.3+0.55*eb(u)}
   else{const b=(a-0.3)/0.7;x=210+555*sm(b);y=190+110*b*b-Math.sin(b*Math.PI)*45;s=0.85-0.45*b;o=1-cl((b-0.85)/0.15)}
   e.style.opacity=o;e.style.left=(x-75)+'px';e.style.top=(y-75)+'px';e.style.transform=`scale(${s}) rotate(${(a-0.3)*30}deg)`});
  // what came this round, in a row at the top
  MINI.forEach(d=>{const e=d.e,gone=t>=nxt(d.k)-0.05;e.style.display=(t>=C.drop[d.k]-0.4&&!gone)?'':'none';
   e.style.transform=`scale(${pop(e,t,d.t0,.35)})`;if(t<d.t0)e.style.opacity=0});
 }
 // E: one kind per round, straight into your wallet, nothing to claim
 if(panel('#sE',t,C.sE0,C.sE1)){
  const w=$('#wlE');w.style.transform=`translateY(${Math.sin(t*3)*6}px) scale(${pop(w,t,C.sE0+0.15,.45)})`;
  w.querySelector('img').style.filter=t>=C.own?`drop-shadow(0 10px 18px rgba(0,0,0,.55)) drop-shadow(0 0 ${26+14*Math.sin(t*7)}px rgba(127,245,234,.8))`:'';
  [['#ck0',C.kind],['#ck1',C.straight]].forEach(([id,t0])=>{const e=$(id);e.style.transform=`translateX(${(1-eo((t-t0)/0.4))*80}px) scale(${pop(e,t,t0,.4)})`});
  const nc=$('#ck2'),na=(t-C.claim)/0.35;nc.style.opacity=t<C.claim?0:cl(na*3);nc.style.transform=`rotate(-2deg) scale(${t<C.claim?2:2-eo(na)})`;
 }
 // F: a tokenized stock follows the real price; not broker shares; yours to keep or sell
 if(panel('#sF',t,C.sF0,C.sF1)){
  const p=sm((t-C.follows+0.2)/(C.real+0.6-C.follows+0.2)),n=Math.round(p*60)+1;
  $('#lg').style.opacity=cl((t-C.sF0-0.2)/0.4);
  $('#cR').setAttribute('d',pth(Math.min(61,n+2),0));$('#cT').setAttribute('d',pth(n,5));
  const q=PTS[Math.min(60,n-1)];const D=$('#cD');D.setAttribute('cx',q[0]);D.setAttribute('cy',q[1]+5);D.setAttribute('r',13+3*Math.sin(t*8));D.style.opacity=p>0.01?1:0;
  [['#fr0',C.follows],['#fr1',C.notb],['#fr2',C.yours]].forEach(([id,t0])=>{const e=$(id);e.style.transform=`translateX(${(1-eo((t-t0)/0.4))*-60}px)`;e.style.opacity=cl((t-t0)/0.3);
   e.querySelector('.tick').style.transform=`scale(${t<t0?0.3:eb((t-t0)/0.4)})`});
  $('#fr2').style.color=t>=C.sell?'#cbfb61':'';
 }
 // G: the one difference: you don't pick what comes, and how much depends on trading
 if(panel('#sG',t,C.sG0,C.sG1)){
  const bb=$('#bubble');bb.style.transform=`scale(${pop(bb,t,C.sG0+0.15,.45)})`;
  const cy=$('#cyc'),ci=Math.floor(t/0.3)%CYC.length,cf=(t/0.3)%1;cy.textContent=CYC[ci];cy.style.transform=`translateY(${(1-eo(cf/0.35))*40}px) scale(${0.8+0.2*eo(cf/0.35)})`;
  const bq=$('#boxQ');bq.style.transform=`translateY(${Math.sin(t*3)*6}px) rotate(${Math.sin(t*9)*(t>=C.pick?2.5:1)}deg) scale(${pop(bq,t,C.sG0+0.05,.45)})`;
  const g0=$('#gc0');g0.style.transform=`scale(${pop(g0,t,C.diff,.4)})`;
  const g1=$('#gc1');g1.style.transform=`scale(${pop(g1,t,C.pick-0.1,.4)})`;
  const me=$('#meter');me.style.transform=`scale(${pop(me,t,C.how,.4)})`;
  BARS.forEach((b,i)=>{const h=0.22+0.7*Math.abs(Math.sin(t*(1.3+i*0.37)+i*1.7))*(t>=C.dep?1:0.35);b.style.height=(h*100).toFixed(1)+'%'});
 }
