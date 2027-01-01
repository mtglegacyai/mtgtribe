/* The timeline: where the camera is, what is written, and the ending. R(t) draws the film at second t; the page is film.html?s=9x16 */
'use strict';
const HOLD=5.2,TT=Math.round((VO.end+HOLD)*30)/30,TH=TT-2.86;            // TH: his song sings "Let's get this crypto"
/* [from, place, eye, look, lens] : the camera glides from each line to the next; a new place is a fast flight */
const a0=q("it's",12.3),d0=q("here's",21.4),K0=[
 [0,'T',[0,2.5,5.0],[0,1.0,-.4],.74],[1.6,'T',[0,2.7,5.6],[0,1.15,-.8],.74],[3.0,'T',[0,3.4,6.9],[0,1.3,-1.8],.74],[8.6,'T',[0,3.5,7.4],[0,1.5,-2],.74],[11.2,'T',[0,4.1,8.3],[0,1.5,-2.2],.74],[a0-.22,'T',[0,4.2,8.5],[0,1.5,-2.2],.74],
 [a0-.22,'P',[0,2.9,12.9],[0,3.1,0],.68],[17.3,'P',[0,2.9,12.3],[0,3.1,0],.68],[d0-.22,'P',[.12,2.8,11.9],[.1,2.95,0],.68],
 [d0-.22,'T',[0,4.6,5.8],[0,1.9,-.6],.74],[22.7,'T',[0,4.1,4.7],[0,1.95,-.9],.74],[23.8,'T',[0,4.1,2.9],[0,1.95,-2.7],.74],[25.2,'T',[0,4.1,1.1],[0,1.95,-4.5],.74],[27.0,'T',[0,4.1,-.7],[0,1.95,-6.2],.74],[27.75,'T',[0,4.05,-.9],[0,1.95,-6.3],.74],[28.3,'T',[0,3.2,-3.4],[0,2.5,-8.7],.74],[t5-.22,'T',[0,3.1,-3.8],[0,2.5,-8.7],.74],
 [t5-.22,'S',[0,2.9,13.3],[0,4.2,0],.72],[32.6,'S',[0,3.0,12.5],[0,4.3,0],.72],[38,'S',[.25,3.0,12.2],[.05,4.3,0],.72],[47,'S',[-.25,3.0,12.0],[-.05,4.3,0],.72],[56,'S',[.2,3.0,12.2],[0,4.3,0],.72],[60.2,'S',[0,3.0,12.3],[0,4.25,0],.72],[61.8,'S',[0,2.95,11.5],[0,4.2,0],.72],[tK-.22,'S',[0,2.95,11.4],[0,4.2,0],.72],
 [tK-.22,'K',[0,2.6,12.2],[0,2.75,0],.68],[67.7,'K',[0,2.5,11.4],[0,2.7,0],.68],[tW-.22,'K',[.2,2.4,10.6],[.2,2.6,0],.68],
 [tW-.22,'W',[0,2.9,13.4],[0,3.0,0],.68],[tC-.22,'W',[0,2.8,12.2],[0,3.0,0],.68],
 [tC-.22,'T',[.25,3.1,8.6],[.25,1.7,-.6],.72],[77.9,'T',[.3,2.9,7.8],[.3,1.7,-.4],.72],[tJ-.22,'T',[.3,3.2,8.3],[.3,1.7,-.6],.72],
 [tJ-.22,'P',[0,2.8,13.2],[0,3.0,0],.68],[84.6,'P',[0,2.8,12.4],[0,3.0,0],.68],[85.6,'P',[0,2.7,11.9],[0,2.9,0],.68],[tE-.22,'P',[0,2.8,12.4],[0,3.0,0],.68],
 [tE-.22,'T',[0,4.0,7.4],[0,1.8,-2.2],.74],[100.4,'T',[0,3.9,7.0],[0,1.8,-2.2],.74],[101.3,'T',[0,3.3,6.3],[0,1.6,-1.2],.74],[103.2,'T',[0,3.3,6.3],[0,1.6,-1.2],.74],[104.2,'T',[0,4.0,7.2],[0,2.5,-1.6],.74],[TT,'T',[0,4.1,7.5],[0,2.5,-1.6],.74]];
const SC={T:sceneT,P:sceneP,S:sceneS,K:sceneK,W:sceneW},ENV={T:NIGHT,P:NIGHT,S:LATE,K:NIGHT,W:NIGHT},FL=.6,CUTS=K0.filter((k,i)=>i&&k[1]!=K0[i-1][1]).map(k=>k[0]);
const abs=k=>[V.add(k[2],[X[k[1]],0,0]),V.add(k[3],[X[k[1]],0,0]),k[4]];
function cam(t){let i=0;while(i<K0.length-1&&K0[i+1][0]<=t)i++;const A=K0[i],B=K0[i+1];if(!B)return[abs(A),A[1],A[1],0];if(B[1]!=A[1])return[abs(A),A[1],A[1],0];const u=ss(P(t,A[0],B[0]-A[0])),a=abs(A),b=abs(B);return[[L3(a[0],b[0],u),L3(a[1],b[1],u),lp(a[2],b[2],u)],A[1],A[1],0]}
function shot(t){const c=CUTS.find(c=>Math.abs(t-c)<FL/2);if(c==null)return cam(t);const u=io(P(t,c-FL/2,FL)),a=cam(c-FL/2),b=cam(c+FL/2),e=L3(a[0][0],b[0][0],u),l=L3(a[0][1],b[0][1],u),h=sin(u*PI)*.5;e[1]+=h;return[[e,l,lp(a[0][2],b[0][2],u)],a[1],b[1],u]}
/* ---------- what is written ---------- */
const HL=[];
/* 'two words g:gold | second line', a word may carry its own second: Try.@18.6 */
function hl(s,a,b,o={}){const d=document.createElement('div');d.className='hl';let i=0;d.innerHTML=s.split('|').map(l=>`<div class="l" style="white-space:nowrap">`+l.trim().split(/\s+/).map(x=>{const g=x.startsWith('g:');x=x.replace('g:','');const[tx,at0]=x.split('@');const t0=at0?+at0-.12:a+i++*.06;return`<span class="w${g?' g':''}" data-t="${t0}"><i>${tx}</i></span>`}).join(' ')+'</div>').join('');if(o.y)d.style.top=o.y+'px';$('hs').appendChild(d);HL.push({d,a,b,o,w:[...d.querySelectorAll('.w')]})}
const B=(k,x,d=.15)=>q(k,x)-d;
hl('See that | g:empty g:chair?',-2,B('i',1.6));
hl('I kept it | g:for g:you.',B('i',1.6),2.95);
hl("Hi, I'm g:MTG.",B('hi',3.1),B('thank',6.4),{y:330});
hl('g:Thank g:you | for watching.',B('thank',6.4),B("i'm",8.8),{y:330});
hl('Come and join | the g:MTG g:TRIBE.',B("i'm",8.8),a0-.3);
hl('A WhatsApp | group for g:you',B("it's",12.3),B('learn',13.9));
hl('Learn g:crypto, | one g:step at a time.',B('learn',13.9),B('you',17.6));
hl(`g:Watch.@${q('watch',17.6)} g:Try.@${q('try',18.6)} | Show@${q('show',20)} g:someone.@${q('someone',20.1)+.1}`,B('you',17.6),d0-.25);
hl('What you get | g:at g:the g:table:',B("here's",21.4),B('tutorials',22.9,.25));
hl('g:Tutorials',B('tutorials',22.9,.25),B('explainer',24,.25));
hl('g:Explainer | videos',B('explainer',24,.25),B('reminders',25.4,.25));
hl('g:Live g:call | reminders',B('reminders',25.4,.25),B('and',27.3));
hl('Stuck? g:Ask g:me.',B('and',27.3),t5-.25);
hl('What are we | g:busy g:with?',B('so',29.5),B('five',31.7));
hl('g:Five g:things | right now.',B('five',31.7),B('one',33.1));
hl('A g:new g:app, | not public yet.',B('private',33.6),B('you',36.8));
hl('Ask to become | a g:beta g:tester.',B('you',36.8),B('two',39.1));
hl("It's g:free | to join.",B('prenet',39.5),B('three',42));
hl('It looks for | g:price g:gaps.',B('parity',42.8),B('and',46.8));
hl('And it\'s | g:by g:invitation.',B('and',46.8),B('four',48.7));
hl('Spend crypto | g:like g:cash.',B('bellver',49.3),B('and',52.9));
hl('Shares in | g:gold g:mining.',B('aureus',53.6),B('you',56.8));
hl("You don't have | to join g:all g:five.",B('you',56.8),B('you',58.6));
hl('Or any of them | g:today.',B('you',58.6),B('learn',60.6));
hl(`g:Learn g:first. | Then@${q('then',61.6)} g:choose.@${q('choose',61.8)}`,B('learn',60.6),tK-.25);
hl('Stand on your | g:own g:feet.',B("i'll",63.3),B('your',65.7));
hl(`Your g:wallet.@${q('wallet',65.8)} | Your@${q('your',66.8)} g:keys.@${q('keys',66.8)}`,B('your',65.7),B('your',67.9));
hl('Your | g:decisions.',B('your',67.9),tW-.25);
hl('Want your | g:own g:website?',B('want',69.3),B('i',70.8));
hl('With g:your g:name | on it.',B('i',70.8),B('and',72.5));
hl('And g:your g:links | inside.',B('and',72.5),tC-.3);
hl('My g:favourite | part:',B('and',74.3),B('you',76));
hl('Pull out a chair | for g:somebody g:else.',B('you',76),B('because',77.9));
hl('We learn best when | we g:teach g:others.',B('because',77.9),tJ-.3);
hl('Come and | g:sit g:down.',B('so',80.3),B('go',81.9));
hl('Go to | g:this g:address:',B('go',81.9),B('tap',84.8));
hl('Tap g:Join.',B('tap',84.8),B('and',85.7));
hl('Say g:hello!',B('and',85.7),B("i'll",87.1));
hl("I'll see you | g:inside.",B("i'll",87.1),tE-.25);
hl('It pays to pay attention, | and g:take g:action.',B('it',89),B('this',91.9));
hl('This is g:education, | not financial advice.',B('this',91.9),B('so',94.3));
hl('Always do your | g:own g:research.',B('so',94.3),B('thank',96.5));
hl('Thank you | for g:watching.',B('thank',96.5),B('and',98.2));
hl('Thank g:yourself for | taking g:massive g:action.',B('and',98.2),B('you',100.9));
hl('You are | g:the g:best.',B('you',100.9),VO.end-.1);
/* captions: his words in short pieces, the one he is saying in gold */
const CP=[[]];for(const x of VO.words){const g=CP[CP.length-1],n=g.map(k=>k[0]).join(' ').length;if(g.length&&(/[.?!]$/.test(g[g.length-1][0])||/[,:]$/.test(g[g.length-1][0])&&n>9||n+x[0].length>24||x[1]-g[g.length-1][2]>.5))CP.push([x]);else g.push(x)}
const fixW=(s,i,g)=>/^MTG$/.test(s)&&/^tribe$/i.test((g[i+1]||[''])[0])&&(g[i+2]||[''])[0]=='dot'?null:s.replace('Prenet','PRENET').replace('Tribe.','TRIBE.');
const ADR=q('mtg',82.2),ADE=q('group',84.2);
function cap(t){const i=CP.findIndex((g,i)=>t>=g[0][1]-.08&&t<Math.min(g[g.length-1][2]+.35,(CP[i+1]||[[0,999]])[0][1]-.08));if(i<0)return'';const g=CP[i];return'<span>'+g.map((x,k)=>{const s=fixW(x[0],k,g)??x[0],on=t>=x[1]-.04&&t<(g[k+1]?g[k+1][1]-.04:99);return on?`<b>${s}</b>`:s}).join(' ')+'</span>'}
{const k=CP.findIndex(g=>g.some(x=>x[1]>=ADR-.01));/* the address is written as an address */const all=VO.words.filter(x=>x[1]>=q('go',81.9)-.01&&x[1]<q("i'll",87.1)-.01),s=CP.findIndex(g=>g[0][1]>=q('go',81.9)-.01),e=CP.findIndex(g=>g[0][1]>=q("i'll",87.1)-.01),f=n=>all.find(x=>x[0].toLowerCase().startsWith(n));CP.splice(s,e-s,[['tap',q('tap',84.8),0],['Join,',q('join',85.1),0],['and',q('and',85.7),0],['say',q('say',85.9),0],['hello.',q('hello',86.1),q('hello',86.1)+.4]])}
$('end').innerHTML=`<div id="e1">Crypto-Regards,</div><div id="e2">MTG <span class="e">👑</span></div><div id="e3">Your Digital Architect</div><div id="e4">Let's Get This Crypto! <span class="e">💪</span></div><div id="e5"><span class="e">ℹ️</span> mtgtribe.com</div>`;
[['e1',640,50,'#ffe3a6'],['e2',700,150,'#ffcf6b'],['e3',880,58,'#fff'],['e4',985,76,'#ffcf6b'],['e5',1640,52,'#fff']].forEach(([k,y,f,c])=>{const s=$(k).style;s.top=y+'px';s.fontSize=f+'px';s.color=c;s.fontWeight=800;s.fontFamily='"Inter Display","Noto Color Emoji"'});
const show=(k,p,o={})=>{const s=$(k).style;s.opacity=cl(p*1.6);s.transform=`${o.c||''} translateY(${(1-eo(cl(p)))*(o.y??50)}px) scale(${o.s??lp(.9,1,bk(cl(p)))})`;s.visibility=p>0?'visible':'hidden'};
function ui(t){for(const h of HL){const on=t>=h.a-.02&&t<h.b+.02;h.d.style.visibility=on?'visible':'hidden';if(!on)continue;const out=P(t,h.b-.13,.13);h.d.style.opacity=1-out;h.d.style.transform=`translateY(${-24*out}px)`;for(const x of h.w){const p=P(t,+x.dataset.t,.42);x.firstChild.style.transform=`translateY(${(1-eo(p))*115}%)`;x.style.opacity=p>0?1:0}}
 const c=cap(t);if(ui.c!==c){$('cap').innerHTML=c;ui.c=c}
 /* his photo: hello, then small on the signature */
 const h0=q('hi',3.1)-.15,h1=q("i'm",8.8)-.1,e0=VO.end+.05;let f=$('face').style,p=t>50?P(t,e0,.5):P(t,h0,.5)*(1-P(t,h1,.3)),big=t<50;f.visibility=p>0?'visible':'hidden';f.opacity=cl(p*1.5);f.top=(big?1020:420)+'px';f.transform=`translateY(${big?sin(t*1.4)*6:0}px) scale(${(big?1.02:.58)*lp(.6,1,bk(p))})`;
 show('role',P(t,q('your',4.9)-.1,.4)*(1-P(t,h1,.25)));$('role').style.top='1400px';
 const dm=t<50?.5*P(t,h0-.1,.3)*(1-P(t,h1,.3)):.55*P(t,e0-.1,.5);$('dim').style.opacity=dm;
 show('e1',P(t,e0+.25,.4));show('e2',P(t,e0+.4,.45));show('e3',P(t,e0+.65,.4));show('e4',P(t,TH-.05,.45));show('e5',P(t,e0+1.1,.4));if(t>TH)$('e4').style.transform+=` scale(${1+.03*sin((t-TH)*7)})`;
 const g0=ADR-.1,pp=t<90?P(t,g0,.45)*(1-P(t,tE-.4,.25)):P(t,e0+.9,.45),pz=1+.06*pu(t,ADE-.1,.5)+.025*Math.max(0,sin(t*4.2))*(pp>=1);const s=$('pill').style;s.visibility=pp>0?'visible':'hidden';s.opacity=cl(pp*1.6);s.transform=`translateX(-50%) scale(${lp(.5,1,bk(pp))*pz})`;s.top=(t<90?1420:1480)+'px';
 $('sh').style.opacity=t>VO.end?1-.5*P(t,VO.end,.4):1}
/* ---------- drawing ---------- */
function paint(t){const[[e,l,f],A,C0,u]=shot(t);G.begin();G.cam(e,l,f);const cx=l[0];ground(cx);hills(cx);trees(cx,t);if(Math.abs(cx-X[A])<15)SC[A](t);if(C0!=A&&Math.abs(cx-X[C0])<15)SC[C0](t);const E=mixE(ENV[A],ENV[C0],u);E.sc=[cx,0,Math.min(0,l[2])-1];E.foc=V.ln(V.sub(e,l));if(!$('acc').fast&&t>q('hi',3.1)&&t<q("i'm",8.8)){E.dof=1;E.foc=3}if(window.EV)EV(E,t);G.end(E)}
const ac=$('acc');ac.width=W;ac.height=H;const ax=ac.getContext('2d');
window.R=t=>{const c=CUTS.find(c=>Math.abs(t-c)<FL/2-.03);if(c!=null){const N=5,e0=shot(t)[0][0][0],e1=shot(t+.6/30)[0][0][0],px=Math.abs(e1-e0)/12/.42*W/N;for(let k=0;k<N;k++){paint(t+k/N*.6/30);ax.globalAlpha=1/(k+1);ax.drawImage(cv,0,0)}ac.style.visibility='visible';$('mbf').setAttribute('stdDeviation',`${Math.min(40,px*.5).toFixed(1)} 0`);ac.style.filter=px>1?'url(#mb)':''}else{paint(t);ac.style.visibility='hidden'}ui(t)};
window.QA=()=>{const o=[];for(const d of document.querySelectorAll('.hl,#cap span,#pill,#end div')){if(getComputedStyle(d).visibility=='hidden'||+getComputedStyle(d).opacity<.9)continue;for(const r of[...d.querySelectorAll('.l')].map(x=>{const g=document.createRange();g.selectNodeContents(x);return g.getBoundingClientRect()}).concat(d.className=='hl'||d.parentNode.id=='end'?[]:[d.getBoundingClientRect()]))if(r.left<24||r.right>W-24)o.push([d.textContent.slice(0,30),r.left|0,r.right|0])}return o};
window.INFO={T:TT,CUTS,tE,end:VO.end};
document.fonts.load('800 80px "Inter Display"').then(()=>Promise.all(['600 40px "Inter"','800 40px "Inter"','60px "Noto Color Emoji"'].map(f=>document.fonts.load(f,'A👑')))).then(()=>$('face').querySelector('img').decode()).then(()=>{for(const h of HL){let m0=0;for(const l of h.d.querySelectorAll('.l')){const g=document.createRange();g.selectNodeContents(l);m0=Math.max(m0,g.getBoundingClientRect().width)}const fs=Math.min(118,98*1000/m0);h.d.style.fontSize=fs+'px'}window.READY=true});
