/* The camera, the headlines, the small print, the captions and the closing card: the same for every film. A film gives its places (scenes.js) and its words (film.js). */
'use strict';
/* ---------- camera: from, to (seconds), eye, look at, eye at the end, look at the end, lens ---------- */
const S=[];const shot=(a,b,e0,l0,e1=e0,l1=l0,f=.52,o={})=>S.push({a,b,e0,l0,e1,l1,f,...o});
const ZF=WIDE?1:TALL?1.75:1.45, LF=WIDE?0:TALL?.35:.2;   // narrow pictures: the camera steps back
/* fol: a function of the time that moves the whole shot (the camera rides along with something) */
const sF=(s,t)=>{if(!s.fol)return s;const o=s.fol(t);return{...s,e0:V.add(s.e0,o),l0:V.add(s.l0,o),e1:V.add(s.e1,o),l1:V.add(s.l1,o)}};
function camAt(t){let i=0;while(i<S.length-1&&t>=S[i+1].a)i++;const s=sF(S[i],t),n=S[i+1]&&sF(S[i+1],t),u=cl((t-s.a)/(s.b-s.a)),e=V.lp(s.e0,s.e1,u),l=V.lp(s.l0,s.l1,u);let E=e,Lk=l,f=s.f;if(n&&t>s.b){const p=(t-s.b)/(n.a-s.b),q=p*p*p*(p*(6*p-15)+10),d=Math.min(1,V.ln(V.sub(n.l0,s.l1))/30);E=V.lp(s.e1,n.e0,q);Lk=V.lp(s.l1,n.l0,q);const dx=n.l0[0]-s.l1[0];if(typeof SKIP!='undefined'&&Math.abs(dx)>90){const g=Math.sign(dx)*70*(q<.5?q:q-1),b=q<.5?s:n;Lk[0]=(q<.5?s.l1[0]:n.l0[0])+g;E[0]=(q<.5?s.e1[0]:n.e0[0])+g}E[2]+=sin(q*PI)*3.2*d;E[1]+=sin(q*PI)*.7*d;f=lp(s.f,n.f,q)}
 E=V.add(Lk,V.sc(V.sub(E,Lk),ZF));if(LF){E[1]+=LF;Lk=[Lk[0],Lk[1]+LF,Lk[2]]}E=[E[0]+sin(t*.6)*.04,E[1]+sin(t*.83+1)*.025,E[2]];return{E,L:Lk,f}}
/* the moments when the camera flies fast: these frames are the average of several moments (a real shutter) */
const FAST=[];const fastR=()=>{for(let i=0;i<S.length-1;i++){const d=V.ln(V.sub(sF(S[i+1],S[i+1].a).l0,sF(S[i],S[i].b).l1));if(d>4&&S[i+1].a-S[i].b>.05)FAST.push([S[i].b+.08*(S[i+1].a-S[i].b),S[i+1].a-.08*(S[i+1].a-S[i].b),d])}};
/* how long the film runs: a breath after his last word */
const TT=Math.round((VO.end+(VOICE.hold??(VAR=='site'?1.6:2.6)))*30)/30;
const at=(x,y,z,f,ry=0)=>{G.save();G.t(x,y,z);if(ry)G.ry(ry);f();G.restore()};
const popIn=(p,f)=>{if(p<=0)return;G.save();G.s(Math.max(.01,bk(p)));f();G.restore()};
const near=(cx,x,r=17)=>Math.abs(cx-x)<r;
/* a bright label on a rounded block: lb('60¢',[1.3,.6],'#e7a93c','#2b1a05') */
const lb=(s,[a,b],bg,fg,o={})=>{G.box(a,b,o.d||.14,Math.min(.14,b*.24),m(bg,{e:bg,es:o.es??.22,r:.5,ns:o.ns??G.lbns}));G.save();G.t(0,0,(o.d||.14)/2+.006);G.quad(a*.94,b*.9,{tx:T(`lb|${s}|${fg}|${a}|${b}|${o.fs||''}`,Math.round(341*Math.min(8,a/b)),Math.round(512/1.5),(x,q,h)=>{let fs=(o.fs||.68)*h;x.font=`800 ${fs}px ${F}`;const z=x.measureText(s).width;if(z>q*.94)fs*=q*.94/z;txt(x,s,q/2,h/2,fs,fg,{ls:.0})}),un:1,ns:1,c:[1,1,1]});G.restore()};

/* ---------- headlines. hl('t:Prediction markets: | the same g:street.', 18.1, out): every word lands when he says it; a word he does not say follows the one before.
   colours t teal, g gold, r red; '43¢=forty' shows 43¢ on the word forty; '|' new line on tall pictures, '||' on every picture ---------- */
const HL=[];
function hl(line,x,out,o={}){let k=0,best=1e9;const nw=VO.words.map(q=>nz(q[0]));const toks=line.split(' ').map(s=>{if(s=='|'||s=='||')return[s];const c=/^[tgr]:/.test(s)?s[0]:'';if(c)s=s.slice(2);const[a,b]=s.includes('=')?s.split('='):[s,s];return[a.replace(/_/g,' '),nz(b),c]});
 const first=toks.find(q=>q[1]&&nw.some((n,i)=>n==q[1]&&Math.abs(VO.words[i][1]-x)<1.6));let t0=x;k=VO.words.findIndex(q=>q[1]>x-1.2);
 const ws=[];let last=null;for(const q of toks){if(q[0]=='|'||q[0]=='||'){ws.push(q);continue}let j=-1;for(let i=k;i<Math.min(nw.length,k+16);i++)if(nw[i]==q[1]&&VO.words[i][1]>(last??x-1.2)-.01&&VO.words[i][1]<(last??x)+(last==null?1.6:2.6)){j=i;break}if(j>=0){last=VO.words[j][1];k=j+1}else last=last==null?x:last+.12;ws.push([q[0],o.at0?-1:last,q[2]])}
 const e=document.createElement('div');e.className='hl';const fs=o.fs||(WIDE?88:TALL?92:78);e.style.cssText=`top:${o.y??(WIDE?92:TALL?235:100)}px;font-size:${fs}px;width:${W-(WIDE?160:70)}px`;
 e.innerHTML=ws.map(([a,,c])=>a=='|'?(WIDE?'':'<br>'):a=='||'?'<br>':`<span class="w ${c||''}"><i>${a}</i></span>`).join(' ');$('hs').appendChild(e);HL.push({ws:ws.filter(q=>q[0]!='|'&&q[0]!='||'),out:out??1e9,e,is:[...e.querySelectorAll('i')]})}
function hlR(t){for(const h of HL){const on=t<h.out+.4&&t>=h.ws[0][1]-.05;h.e.style.visibility=on?'visible':'hidden';if(!on)continue;h.is.forEach((i,n)=>{const a=eo(P(t,h.ws[n][1]-.06,.6)),b=io(P(t,h.out+n*.012,.26));i.style.transform=`translateY(${(1-a)*114-b*114}%) rotate(${(1-a)*4}deg)`})}}
/* ---------- small print: the chapter, and what kind of numbers these are ---------- */
const m0=WIDE?46:36,tpY=TALL?150:WIDE?40:30;$('clk').style.cssText+=`right:${m0+6}px;top:${tpY}px;font-size:${WIDE?22:23}px`;$('chap').style.cssText+=`left:${m0+6}px;top:${tpY}px;font-size:${WIDE?22:23}px`;
let CHN=[[0,'01','']],NOTE=()=>'';
function hud(t){let i=CHN.length-1;while(CHN[i][0]>t)i--;const p=i?eo(P(t,CHN[i][0],.5)):1;$('chap').innerHTML=`<div style="transform:translateY(${(1-p)*110}%)"><b>${CHN[i][1]}</b>${CHN[i][2]}</div>`;$('clk').textContent=NOTE(t);$('bar').style.width=cl(t/TT)*100+'%'}
/* ---------- captions on the tall pictures: the spoken word lit ---------- */
const CAP=[];{let g=[];const push=()=>{if(g.length)CAP.push(g);g=[]};VO.words.forEach(q=>{if(g.length&&(q[1]-g[g.length-1][2]>.5||g.map(x=>x[0]).join(' ').length+q[0].length>27))push();g.push(q);if(/[.!?:]$/.test(q[0])||/,$/.test(q[0])&&g.map(x=>x[0]).join(' ').length>12)push()});push();for(let i=1;i<CAP.length;i++)if(CAP[i].length==1&&CAP[i-1].length>2&&CAP[i][0][1]-CAP[i-1].at(-1)[2]<.5)CAP[i].unshift(CAP[i-1].pop())}
const cE=$('cap');cE.style.cssText=`top:${TALL?1560:1215}px;width:${W-80}px;font-size:${TALL?56:50}px`;
function cap(t){if(WIDE)return;let on='';for(let i=0;i<CAP.length;i++){const g=CAP[i],a=g[0][1]-.04,b=Math.min(g[g.length-1][2]+.4,CAP[i+1]?CAP[i+1][0][1]-.04:1e9);if(t>=a&&t<b&&t<ED.a-.1){on='<span>'+g.map(q=>t>=q[1]-.03&&t<q[2]+.12?`<b>${q[0]}</b>`:q[0]).join(' ')+'</span>';break}}if(cE._h!==on){cE._h=on;cE.innerHTML=on}}
/* ---------- the closing card. site: the next step is on this page; mtg: the address. ED = {a: it starts, q: the title, l1, s: {n, b, u}, m: {n, u}, risk, t:[l1,n,btn,pop,u,risk]} ---------- */
let ED=null;const site=VAR!='mtg';
function ending(o){ED=o;const c=site?o.s:o.m;$('e0').textContent=o.q;$('e1').innerHTML=o.l1||'Now you <u>know.</u>';$('e2').innerHTML=`<b>${c.n}</b>`+(site&&o.ar?'<em id="ar">↓</em>':'');$('btn').textContent=site?'JOIN PARITY NOW':'mtgtribe.com/parity';$('e4').textContent=c.u;$('e5').innerHTML=o.risk.replace('|',WIDE?' ':'<br>');
 const pos=WIDE?[170,226,452,610,790,960]:TALL?[430,500,760,990,1180,1400]:[190,250,480,680,850,1080],fz=WIDE?[30,170,50,66,46,25]:TALL?[36,150,54,64,50,30]:[32,140,48,62,46,28];['e0','e1','e2','e3','e4','e5'].forEach((k,i)=>{$(k).style.top=pos[i]+'px';$(k).style.fontSize=fz[i]+'px'})}
function endR(t){const a=ED.a,on=t>=a-.1;$('end').style.visibility=on?'visible':'hidden';$('hud').style.opacity=on?0:1;if(!on)return;const st=(i,b,dy=46)=>{const q=eo(P(t,b,.7));$(i).style.opacity=cl(q*1.3);$(i).style.transform=`translateY(${(1-q)*dy}px)`};const[t1,tn,tb,tp,tu,tr]=ED.t;st('e0',a);st('e1',t1,70);st('e2',tn);st('e3',tb,70);st('e4',tu);st('e5',tr);
 if($('ar'))$('ar').style.transform=`translateY(${sin(t*5)*9}px)`;const z=t-tb,k=1+.02*sin(z*4.2)*(z>.7?1:0)+.07*pu(t,tp-.1,.6);$('btn').style.transform=`scale(${k})`;const n=sin(t*6)*9;$('f1').style.transform=`translateX(${n}px)`;$('f2').style.transform=`translateX(${-n}px)`}
window.QA=()=>{const r=[];for(const h of HL)if(h.e.style.visibility=='visible'){for(const i of h.is){const b=i.getBoundingClientRect();if(b.left<16||b.right>W-16)r.push(['edge',i.textContent])}if(h.e.getBoundingClientRect().height>(WIDE?130:260))r.push(['lines',h.e.textContent])}if($('end').style.visibility=='visible')for(const i of['e0','e1','e2','btn','e4','e5']){const b=$(i).getBoundingClientRect();if(b.right>W||b.left<0||b.bottom>H-8)r.push(['end',i])}return r};
let R;function START(){fastR();HL.forEach((h,i)=>{const n=HL[i+1];if(n)h.out=Math.min(h.out,n.ws[0][1]-.32);h.out=Math.min(h.out,ED.a-.12)});R=t=>{world(t);hlR(t);hud(t);cap(t);endR(t)};window.R=R;window.INFO={T:TT,END:VO.end,tEnd:ED.a,FAST};
 document.fonts.load('800 80px "Inter Display"').then(()=>Promise.all(['900 80px "Inter Display"','700 20px "JetBrains Mono"','700 20px "Inter"','60px "Noto Color Emoji"'].map(f=>document.fonts.load(f)))).then(()=>window.PREP?window.PREP():0).then(()=>{R(0);window.READY=true})}
