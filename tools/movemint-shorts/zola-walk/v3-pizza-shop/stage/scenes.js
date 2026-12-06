const $=s=>document.querySelector(s);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const eo=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const eb=x=>{x=cl(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const sm=x=>{x=cl(x);return x*x*(3-2*x)};
const env=(t,a,b,fi=.3,fo=.25)=>cl(Math.min((t-a)/fi,(b-t)/fo));
const TL=window.TL,C=TL.cue;
const mk=(par,cls,html,st)=>{const d=document.createElement('div');d.className=cls;d.innerHTML=html||'';Object.assign(d.style,st||{});par.appendChild(d);return d};
// pizza drawings (the page's own pizza: crust, cheese, tomato and one green topping)
let PZN=0;
const P=(r,a)=>{a=a*Math.PI/180;return [(65+r*Math.sin(a)).toFixed(2),(65-r*Math.cos(a)).toFixed(2)]};
const WG=(r,a0,a1)=>{const p0=P(r,a0),p1=P(r,a1);return `M65 65 L${p0[0]} ${p0[1]} A${r} ${r} 0 ${a1-a0>180?1:0} 1 ${p1[0]} ${p1[1]} Z`};
const GR=id=>`<defs><radialGradient id="${id}" cx="50%" cy="45%"><stop offset="0" stop-color="#ffd27a"/><stop offset="1" stop-color="#e59a3a"/></radialGradient></defs>`;
function wedgeTops(a0,a1){const m=(a0+a1)/2;let s='';const q=P(32,m);s+=`<circle cx="${q[0]}" cy="${q[1]}" r="6" fill="#d6402f"/>`;
 if(a1-a0>60){const q2=P(22,m-22),q3=P(40,m+20);s+=`<circle cx="${q2[0]}" cy="${q2[1]}" r="5" fill="#d6402f"/><circle cx="${q3[0]}" cy="${q3[1]}" r="3.5" fill="#40e4a8"/>`}return s}
function pizzaSVG(w){const id='pz'+(PZN++);
 let s=`<svg viewBox="0 0 130 130">${GR(id)}<circle cx="65" cy="65" r="58" fill="#b8692a"/><circle cx="65" cy="65" r="50" fill="url(#${id})"/>`;
 s+=`<g fill="#d6402f"><circle cx="45" cy="50" r="7"/><circle cx="80" cy="40" r="6"/><circle cx="50" cy="86" r="6"/><circle cx="88" cy="80" r="7"/><circle cx="66" cy="66" r="5"/></g>`;
 s+=`<g fill="#40e4a8"><circle cx="33" cy="70" r="3.5"/><circle cx="70" cy="28" r="3"/><circle cx="97" cy="57" r="3.5"/></g>`;
 s+=`<g stroke="#9a5420" stroke-width="1.6">`+[0,60,120,180,240,300].map(a=>{const p=P(58,a);return `<line x1="65" y1="65" x2="${p[0]}" y2="${p[1]}"/>`}).join('')+`</g>`;
 if(w){s+=`<path class="hole" d="${WG(59,w[0],w[1])}" fill="#061c1e" opacity="0"/><g class="wd"><path class="wo" d="${WG(58,w[0],w[1])}" fill="#b8692a" stroke="#ffe07a" stroke-width="0"/><path d="${WG(50,w[0],w[1])}" fill="url(#${id})"/>${wedgeTops(w[0],w[1])}</g>`}
 return s+'</svg>'}
function sliceSVG(a0,a1,vb){const id='pz'+(PZN++);return `<svg viewBox="${vb||'0 0 130 130'}">${GR(id)}<path d="${WG(58,a0,a1)}" fill="#b8692a"/><path d="${WG(50,a0,a1)}" fill="url(#${id})"/>${wedgeTops(a0,a1)}</svg>`}
// pots
document.querySelectorAll('.potw').forEach(w=>{w.innerHTML=`<div class="rim"></div><div class="pot"><div class="pf"></div></div><div class="pl">${w.dataset.l||''}</div>`});
const fillPot=(w,f)=>{w.querySelector('.pf').style.height=(cl(f)*100).toFixed(1)+'%'};
// titles (auto-fit to 1000 px)
const tz=$('#tz');
TL.titles.forEach((s,i)=>{const d=document.createElement('div');d.className='st';d.id='st'+i;d.innerHTML=s.html;tz.appendChild(d)});
function panel(id,t,a,b){const e=$(id),o=env(t,a,b,.35,.3);e.style.opacity=o;
 e.style.transform=`translateY(${(1-eo((t-a)/0.45))*120+eo((t-b+0.3)/0.3)*-60}px) scale(${0.92+0.08*eo((t-a)/0.45)})`;return o>0}
function pop(e,t,t0,dur=.4){const a=(t-t0)/dur;e.style.opacity=t<t0?0:cl(a*2.5);return t<t0?0.3:eb(a)}
// build the pieces
$('#hpz').innerHTML=pizzaSVG();$('#pzA').innerHTML=pizzaSVG();
const BELT=[];for(let k=-2;k<=10;k++){const d=C.slice+0.35+0.5*k;BELT.push({d,drop:k>=0&&d<C.sB1-0.3,e:mk($('#pzs'),'bp',pizzaSVG([150,210])),s:mk($('#sls'),'bs',sliceSVG(150,210))})}
const RAYS=[];for(let k=0;k<8;k++)RAYS.push(mk($('#rays'),'ray'));
$('#pf1').innerHTML=pizzaSVG([30,66]);$('#pf2').innerHTML=pizzaSVG([10,130]);
const FL=[];for(let w=0;w<4;w++)for(let i=0;i<4;i++)FL.push({w,i,t0:C.drop+w*0.12+i*0.26,e:mk($('#fls'),'fl2 e',['📈','🥇','🥈','💵'][i])});
const FZB=[],FZQ=[];
for(let k=0;k<60;k++)FZB.push({t0:C.sG0+0.15+k*0.11,x:216-44+Math.sin(k*2.7)*120,e:mk($('#strB'),'fz',pizzaSVG())});
for(let k=0;k<5;k++)FZQ.push({t0:C.quiet-0.15+k*0.85,x:216-44+Math.sin(k*1.9)*90,e:mk($('#strQ'),'fz',pizzaSVG())});
const RH=[280,120,200],RS=[120,70,96];
for(let i=0;i<3;i++){const r=$('#rc'+i);r.querySelector('.rb').style.height=RH[i]+'px';const s=r.querySelector('.rs');s.innerHTML=sliceSVG(330,30,'33 4 64 64');
 s.style.width=RS[i]+'px';s.style.height=RS[i]+'px';s.style.marginLeft=(-RS[i]/2)+'px';s.style.top=(468-RH[i]-RS[i]-12)+'px'}
const TK=[];for(let k=0;k<7;k++)TK.push(mk($('#tks'),'tk','🪙 MINT Trade',{top:(420-k*44)+'px'}));
// confetti (deterministic)
const CF=[];let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
for(let i=0;i<110;i++)CF.push({a:rnd()*Math.PI*2,v:500+rnd()*900,c:['#ffd56b','#7ff5ea','#cbfb61','#ffffff','#19c4c4','#d6402f'][i%6],s:10+rnd()*14,r:rnd()*6,vr:(rnd()-.5)*14});
const cx=$('#conf').getContext('2d');
const BY=[1270,1100];
function confetti(t){cx.clearRect(0,0,1080,1920);C.bursts.forEach((b,bi)=>{const a=t-b;if(a<0||a>2.2)return;
 for(const p of CF){const x=540+Math.cos(p.a)*p.v*a*.9,y=BY[bi]+Math.sin(p.a)*p.v*a*.8+700*a*a;
  cx.save();cx.globalAlpha=cl(1.6-a*.75);cx.translate(x,y);cx.rotate(p.r+p.vr*a);cx.fillStyle=p.c;cx.fillRect(-p.s/2,-p.s/4,p.s,p.s/2);cx.restore()}})}
const av=$('#av');let lastF=-1,fitted=false;
window.R=async function(t){
 if(!fitted){fitted=true;document.querySelectorAll('#tz .bg').forEach(b=>{let fs=112;b.parentNode.style.opacity=1;while(b.scrollWidth>1000&&fs>60){fs-=4;b.style.fontSize=fs+'px'}b.parentNode.style.opacity=0})}
 const f=Math.min(Math.floor(t*TL.fps+1e-6),TL.avN-1);
 if(f!==lastF){lastF=f;av.src=`av/f${String(f+1).padStart(5,'0')}.jpg`;await av.decode().catch(()=>{})}
 const zp=TL.punch.reduce((m,p)=>t>=p[0]?p:m,[0,1]);const zk=sm((t-zp[0])/1.2);
 const zprev=TL.punch.reduce((m,p,i,arr)=>p===zp&&i>0?arr[i-1][1]:m,1.0);
 av.style.transform=`scale(${zprev+(zp[1]-zprev)*zk})`;
 $('#dim').style.opacity=.62*sm((t-C.end)/0.5);
 // hook, with a pizza spinning below it
 const hk=$('#hook'),hq=eo((t-C.hookOut)/0.35),ho=t<C.hookOut?1:1-hq;hk.style.opacity=ho;
 hk.style.transform=`translateY(${-140*(t<C.hookOut?0:hq)}px) scale(${1+0.025*Math.sin(t*5)*(t>0.05?1:0)})`;
 const hp=$('#hpz');hp.style.opacity=ho;hp.style.transform=`translateY(${(t<C.hookOut?0:hq)*160+Math.sin(t*3)*8}px) rotate(${t*24}deg) scale(${1-0.3*(t<C.hookOut?0:hq)})`;
 TL.titles.forEach((s,i)=>{const e=$('#st'+i),a=(t-s.t0)/0.32,b=(s.t1-t)/0.22;
  if(t<s.t0||t>s.t1){e.style.opacity=0;return}
  const k=a<1?eb(a):1;e.style.opacity=Math.min(cl(a*1.6),cl(b));e.style.transform=`rotateX(${(1-cl(a))*-80}deg) scale(${0.7+0.3*k})`;});
 // A: every MINT trade is like a pizza sold
 if(panel('#sA',t,C.sA0,C.sA1)){
  const tc=$('#trc');tc.style.transform=`scale(${pop(tc,t,C.trade,.4)})`;
  const eq=$('#eqs');eq.style.transform=`scale(${pop(eq,t,C.eq,.35)})`;
  const pz=$('#pzA'),a=(t-C.pz+0.15)/0.6;
  if(t<C.pz-0.15)pz.style.opacity=0;else{const k=eo(a),x0=36+22+24+98-100,y0=52+170+50+75-100,x1=580,y1=246;
   pz.style.opacity=cl(a*4);pz.style.left=(x0+(x1-x0)*k)+'px';pz.style.top=(y0+(y1-y0)*k-Math.sin(cl(a)*Math.PI)*110)+'px';
   pz.style.transform=`scale(${0.3+0.7*eb(a)}) rotate(${(1-k)*-300+(t>C.sold?Math.sin((t-C.sold)*3)*4:0)}deg)`}
  const so=$('#soldS'),sa=(t-C.sold)/0.35;so.style.opacity=t<C.sold?0:cl(sa*3);so.style.transform=`rotate(-7deg) scale(${t<C.sold?2:2-eo(sa)})`;
  $('#shop .win').style.boxShadow=`0 0 ${50+18*Math.sin(t*5)}px rgba(255,190,80,.65),inset 0 0 0 6px #5a3010`;
 }
 // B: a slice of every sale drops into the shared pot; then the clever part
 if(panel('#sB',t,C.sB0,C.sB1)){
  $('#belt').style.backgroundPosition=((t*600)%68).toFixed(1)+'px 0';
  let n=0;
  BELT.forEach(b=>{const x=466+(t-b.d)*600;const cut=b.drop&&t>=b.d;
   b.e.style.left=(x-65)+'px';b.e.style.opacity=(x>-80&&x<1010)?1:0;
   b.e.querySelector('.hole').style.opacity=cut?1:0;b.e.querySelector('.wd').style.opacity=cut?0:1;
   const a=(t-b.d)/0.5;
   if(!b.drop||t<b.d||a>1){b.s.style.opacity=0;if(b.drop&&a>1)n++;return}
   b.s.style.opacity=1-cl((a-0.65)/0.35);b.s.style.left=(401+a*10)+'px';b.s.style.top=(72+250*a*a)+'px';b.s.style.transform=`rotate(${a*25}deg) scale(${1-0.25*a})`;});
  const pw=$('#potB');fillPot(pw,0.08+0.78*Math.min(n,7)/7);
  const lb=pw.querySelector('.pl'),la=(t-C.shared)/0.4;lb.style.opacity=t<C.shared?0:cl(la*3);lb.style.transform=`scale(${t<C.shared?0.5:eb(la)})`;
  const bump=t>=C.pot?Math.max(0,1-(t-C.pot)/0.35):0;pw.style.transform=`scale(${1+0.06*bump})`;
  pw.querySelector('.pot').style.boxShadow=t>=C.pot?`0 0 ${40+22*Math.sin(t*8)}px rgba(255,213,107,.8),inset 0 -20px 40px rgba(0,0,0,.35)`:'';
  const bu=$('#bulb'),bs=pop(bu,t,C.clever,.45);bu.style.transform=`translateY(${Math.sin(t*4)*8}px) scale(${bs})`;
  RAYS.forEach((r,k)=>{const ang=k*45,ra=(t-C.clever-0.1)/0.5;if(t<C.clever+0.1){r.style.opacity=0;return}
   const d=70+30*eo(ra)+6*Math.sin(t*6+k);r.style.opacity=0.85;r.style.left=(735-4+Math.sin(ang*Math.PI/180)*d)+'px';r.style.top=(325-17-Math.cos(ang*Math.PI/180)*d)+'px';r.style.transform=`rotate(${ang}deg) scaleY(${eo(ra)})`});
 }
 // D: the pot buys treats
 if(panel('#sD',t,C.sD0,C.sD1)){
  const pw=$('#potD');fillPot(pw,0.86-0.12*eo((t-C.tr[3])/0.6));
  pw.querySelector('.pot').style.boxShadow=`0 0 ${40+20*Math.sin(t*7)}px rgba(255,213,107,.75),inset 0 -20px 40px rgba(0,0,0,.35)`;
  const lb=pw.querySelector('.pl');lb.style.opacity=1;
  const TCP=[[330,56],[622,56],[330,236],[622,236]];
  C.tr.forEach((t0,i)=>{const e=$('#tc'+i),a=(t-t0+0.12)/0.45;if(t<t0-0.12){e.style.opacity=0;return}
   const dx=169-(TCP[i][0]+135),dy=170-(TCP[i][1]+80);
   e.style.opacity=cl(a*3);e.style.transform=`translate(${dx*(1-eo(a))}px,${dy*(1-eo(a))-Math.sin(cl(a)*Math.PI)*60}px) scale(${0.25+0.75*eb(a)})`;
   e.style.borderColor=(t>=t0&&t<t0+0.5)?'#cbfb61':'';});
  $('#sD .ft').style.opacity=cl((t-C.tr[0]-0.5)/0.4)*0.95;
 }
 // E: shared out into every holder's wallet, nothing to claim
 if(panel('#sE',t,C.sE0,C.sE1)){
  for(let i=0;i<4;i++){const e=$('#ti'+i);e.style.transform=`translateY(${Math.sin(t*4+i)*6}px) scale(${pop(e,t,C.sE0+0.15+i*0.08,.4)})`;e.style.opacity=cl((t-C.sE0-0.15-i*0.08)*3)}
  const WX=[146,366,586,806],IX=[196,376,556,736];const hits=[0,0,0,0],last=[-9,-9,-9,-9];
  FL.forEach(d=>{const a=(t-d.t0)/0.5;if(a>=1){hits[d.w]++;last[d.w]=Math.max(last[d.w],d.t0+0.5)}
   if(a<0||a>=1){d.e.style.opacity=0;return}
   d.e.style.opacity=1-cl((a-0.85)/0.15);d.e.style.left=(IX[d.i]+(WX[d.w]-IX[d.i])*a-24)+'px';d.e.style.top=(80+190*a*a-Math.sin(a*Math.PI)*40)+'px';d.e.style.transform=`scale(${1-0.35*a})`;});
  for(let w=0;w<4;w++){const e=$('#wa'+w),s=pop(e,t,C.holders-0.3+w*0.09,.45),hb=Math.max(0,1-(t-last[w])/0.25)*(last[w]>0?1:0);
   e.style.transform=`scale(${s*(1+0.12*hb)})`;
   const mb=e.querySelector('.mb');mb.style.transform=`scale(${pop(mb,t,C.mintTag+w*0.06,.35)})`;
   const tk=e.querySelector('.tick');tk.style.transform=`scale(${pop(tk,t,C.own+w*0.07,.35)})`;}
  const nc=$('#ncl'),na=(t-C.claim)/0.35;nc.style.opacity=t<C.claim?0:cl(na*3);nc.style.transform=`rotate(-3deg) scale(${t<C.claim?2:2-eo(na)})`;
 }
 // F: hold a little, get a little slice; hold more, get a bigger slice
 if(panel('#sF',t,C.sF0,C.sF1)){
  [['#pf1',C.p1,C.w1,[30,66],'#fl1'],['#pf2',C.p2,C.w2,[10,130],'#fl2']].forEach(([id,tp,tw,w,fl])=>{const e=$(id);
   e.style.transform=`scale(${pop(e,t,tp-0.12,.45)}) rotate(${(1-eo((t-tp+0.12)/0.6))*-120}deg)`;
   const g=e.querySelector('.wd'),h=e.querySelector('.hole'),o=e.querySelector('.wo'),a=eo((t-tw)/0.45),m=(w[0]+w[1])/2*Math.PI/180,d=15*a;
   g.style.transform=`translate(${(Math.sin(m)*d).toFixed(2)}px,${(-Math.cos(m)*d).toFixed(2)}px)`;h.style.opacity=t>=tw?1:0;o.setAttribute('stroke-width',(3.5*a).toFixed(2));
   g.style.filter=t>=tw?`drop-shadow(0 0 ${(4+3*Math.sin(t*7)).toFixed(1)}px rgba(255,224,122,.95))`:'';
   const L=$(fl);L.style.transform=`translateY(${(1-eo((t-tp)/0.4))*30}px)`;L.style.opacity=cl((t-tp)/0.3);
   const B=L.querySelector('b'),ba=(t-tw)/0.35;B.style.opacity=t<tw?0:cl(ba*3);B.style.transform=`scale(${t<tw?0.5:eb(ba)})`;});
 }
 // G: busy night, the pot fills fast; quiet night, it's smaller
 if(panel('#sG',t,C.sG0,C.sG1)){
  const qOn=cl((t-C.quiet+0.3)/0.35);
  const nq=$('#ncQ');nq.style.opacity=0.38+0.62*qOn;nq.style.filter=`saturate(${0.25+0.75*qOn}) brightness(${0.7+0.3*qOn})`;
  const nb=$('#ncB');nb.style.opacity=1-0.3*qOn;
  [[FZB,'#ncB'],[FZQ,'#ncQ']].forEach(([L,id])=>L.forEach((p,k)=>{const a=(t-p.t0)/0.7;if(a<0||a>1){p.e.style.opacity=0;return}
   p.e.style.opacity=1-cl((a-0.8)/0.2);p.e.style.left=p.x+'px';p.e.style.top=(90+200*a*a)+'px';p.e.style.transform=`rotate(${a*200+k*40}deg) scale(${1-0.3*a})`}));
  const pb=$('#ncB .potw'),pq=$('#ncQ .potw');
  fillPot(pb,0.06+0.86*sm((t-C.sG0-0.3)/(C.fills+0.6-C.sG0-0.3)));fillPot(pq,0.05+0.2*sm((t-C.quiet+0.15)/(C.smaller+0.4-C.quiet+0.15)));
  const lb=pb.querySelector('.pl');lb.style.transform=`scale(${pop(lb,t,C.fills,.4)})`;
  const lq=pq.querySelector('.pl');lq.style.transform=`scale(${pop(lq,t,C.smaller,.4)})`;
  pb.querySelector('.pot').style.boxShadow=t>=C.fills?`0 0 ${36+18*Math.sin(t*8)}px rgba(255,180,77,.85),inset 0 -20px 40px rgba(0,0,0,.35)`:'';
 }
 // H: the slices change from round to round
 if(panel('#sH',t,C.sH0,C.sH1)){
  for(let i=0;i<3;i++){const r=$('#rc'+i),b=r.querySelector('.rb'),a=(t-C.sH0-0.25-i*0.18)/0.5;b.style.transform=`scaleY(${Math.max(0.02,eb(a))})`;b.style.opacity=t<C.sH0+0.25+i*0.18?0:1;
   const s=r.querySelector('.rs');s.style.transform=`translateY(${Math.sin(t*4+i)*5}px) scale(${pop(s,t,C.r[i],.4)})`;
   const l=r.querySelector('.rl');l.style.transform=`scale(${pop(l,t,C.r[i]-0.1,.35)})`;}
 }
 // I: the more MINT is traded, the fuller the pot
 if(panel('#sI',t,C.sI0,C.sI1)){
  const i0=$('#il0');i0.style.transform=`scale(${pop(i0,t,C.sI0+0.1,.4)})`;const i1=$('#il1');i1.style.transform=`scale(${pop(i1,t,C.fuller-0.05,.4)})`;
  TK.forEach((e,k)=>{const t0=C.more+k*0.14,a=(t-t0)/0.3;e.style.opacity=t<t0?0:cl(a*3);e.style.transform=`translateY(${(1-eo(a))*-40}px)`});
  $('#arp').style.strokeDashoffset=(240*(1-eo((t-C.traded)/0.45))).toFixed(1);
  $('#arI').style.transform=`translateX(${t>C.traded+0.45?Math.sin((t-C.traded)*6)*6:0}px)`;
  const pw=$('#potI');fillPot(pw,0.14+0.82*sm((t-C.traded+0.1)/(C.ipot-C.traded+0.3)));
  pw.querySelector('.pot').style.boxShadow=t>=C.ipot?`0 0 ${46+22*Math.sin(t*8)}px rgba(255,213,107,.85),inset 0 -20px 40px rgba(0,0,0,.35)`:'';
  for(let i=0;i<4;i++){const e=$('#tt'+i);e.style.transform=`translateY(${Math.sin(t*5+i)*6}px) scale(${pop(e,t,C.ipot+i*0.08,.4)})`}
  $('#sI .ft').style.opacity=cl((t-C.sI0-0.6)/0.4)*0.95;
 }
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
