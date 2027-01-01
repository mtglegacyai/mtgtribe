/* The longer film: the first film's own pictures, with the four new scenes between them. One list of pieces, in frames of 1/30 s.
   o: a piece of the first film (from, to). n: a piece of more/words.js time (from, to). film-long.html loads this after film.js. */
'use strict';
window.READYL=false;
const SEG=[{o:1,a:0,b:1414},{a:238,b:951},{o:1,a:1414,b:1830},{a:951,b:1508},{o:1,a:1830,b:3310},{o:1,a:3385,b:3789},{a:1508,b:2635},{a:2635,b:3411},{o:1,a:3789,b:Math.round(TT*30)}];
{let f=0;for(const s of SEG){s.f=f;f+=s.b-s.a;s.e=f}}const NF=SEG[SEG.length-1].e,CT=SEG[5].f/30;       // CT: where "because we learn best" was taken out of the fire scene (he says it in the respect part now)
Object.assign(PL,{Z:320,H:352,V:384,R:416});BARE.push(PL.R,PL.V,PL.H);
const RAIN=mixE(GLOOM,DAWN,.25),SUNUP={...DAY,ai:.85,si:1.5},DUSK={...LATE,si:1.1};
const NS={Z:sceneZ,H:sceneH,V:sceneV,R:sceneR},NE=(k,t)=>k=='Z'?NIGHT:k=='H'?mixE(LATE,GLOOM,win(t,r('disappoint',36.5),r('exactly',43.5)-.2,1)*.8):k=='V'?DUSK:mixE(RAIN,SUNUP,ss(P(t,r('situation',106.3)-.1,1.6)));
const KN=[[7.9,'Z',[0,2.68,11.6],[0,2.3,0],.68],[10.2,'Z',[0,2.71,11.3],[0,2.35,0],.68],[11.3,'Z',[0,2.86,11.7],[0,2.6,0],.68],[15.6,'Z',[0,2.86,11.3],[0,2.6,0],.68],[16.6,'Z',[0,2.8,11.3],[0,2.5,0],.68],[21.4,'Z',[0,2.8,10.9],[0,2.5,0],.68],[22.3,'Z',[0,2.8,11.6],[0,2.5,0],.68],[24.3,'Z',[0,2.8,11.4],[0,2.5,0],.68],[26.9,'Z',[0,2.8,11.1],[0,2.5,0],.68],[31.7,'Z',[0,2.8,11.3],[0,2.5,0],.68],[31.7,'H',[0,2.44,11.6],[0,1.9,0],.68],[34.7,'H',[0,2.35,11.2],[0,1.75,0],.68],[36.3,'H',[0,2.35,10.5],[0,1.75,0],.68],[37.5,'H',[0,2.35,10.3],[0,1.75,0],.68],[38.6,'H',[0,2.68,11.4],[0,2.3,0],.68],[40.8,'H',[0,2.68,11],[0,2.3,0],.68],[41.4,'H',[0,2.26,10.2],[0,1.6,0],.68],[43.1,'H',[0,2.26,9.9],[0,1.6,0],.68],[44,'H',[0,2.68,10.6],[0,2.3,0],.68],[46.5,'H',[0,2.68,10.3],[0,2.3,0],.68],[49.4,'H',[0,2.71,11.4],[0,2.35,0],.68],[50.3,'H',[0,2.71,11.3],[0,2.35,0],.68],[50.2,'V',[0,2.26,11.6],[0,1.6,0],.68],[52.4,'V',[0,2.26,11],[0,1.6,0],.68],[60,'V',[0,2.23,10.8],[0,1.55,0],.68],[61.2,'V',[0,2.2,10.3],[0,1.5,0],.68],[63.9,'V',[0,2.2,10.1],[0,1.5,0],.68],[65,'V',[0,2.47,11.2],[0,1.95,0],.68],[71.3,'V',[0,2.47,11],[0,1.95,0],.68],[72.5,'V',[0,2.2,10],[0,1.5,0],.68],[76.4,'V',[0,2.2,9.6],[0,1.5,0],.68],[81.3,'V',[0,2.29,11.1],[0,1.65,0],.68],[83.6,'V',[0,2.26,10.5],[0,1.6,0],.68],[87.9,'V',[0,2.32,11.4],[0,1.7,0],.68],[87.8,'R',[0.1,2.5,12],[0.1,2.0,0],.68],[91.7,'R',[0.1,2.38,11.4],[0.1,1.8,0],.68],[92.9,'R',[0.1,2.35,10.9],[0.1,1.75,0],.68],[94,'R',[0.25,2.14,9.6],[0.25,1.4,0],.68],[97.2,'R',[0.2,2.11,9.2],[0.2,1.35,0],.68],[99.5,'R',[0.05,2.23,9.8],[0.05,1.55,0],.68],[100.3,'R',[0.1,3.0,11.3],[0.1,2.85,0],.68],[101.4,'R',[0.1,2.95,11.4],[0.1,2.75,0],.68],[103.9,'R',[0.25,3.01,10.8],[0.25,2.85,0],.68],[106,'R',[0.1,3.01,11.2],[0.1,2.85,0],.68],[107.6,'R',[0.05,3.13,11.6],[0.05,3.05,0],.68],[109.4,'R',[0.35,3.22,10.4],[0.35,3.2,0],.68],[111,'R',[0.35,3.16,10.3],[0.35,3.1,0],.68],[113.7,'R',[0.05,3.1,11.4],[0.05,3.0,0],.68]];
const camN=(t,k)=>{const L=KN.filter(x=>x[1]==k);let i=0;while(i<L.length-1&&L[i+1][0]<=t)i++;const A=L[i],B=L[i+1]||A,u=B==A?0:ss(P(t,A[0],B[0]-A[0])),a=abs(A),b=abs(B);return[L3(a[0],b[0],u),L3(a[1],b[1],u),lp(a[2],b[2],u)]};
const keyN=s=>({238:'Z',951:'H',1508:'V',2635:'R'})[s.a],loc=(s,f)=>(s.a+f-s.f)/30,segAt=f=>SEG.find(s=>f<s.e)||SEG[SEG.length-1];
/* the fire scene runs a little faster where the sentence came out, so nobody jumps */
const W0=108.9,W1=113.6,warp=(s,t)=>{if(s!=SEG[4]&&s!=SEG[5])return t;const x=s==SEG[4]?t-W0:t-W1+(3310/30-W0)+(W1-3385/30),L=3310/30-W0+W1-3385/30;return x<=0||x>=L?t:lp(W0,W1,lp(x/L,ss(x/L),.35))};
const ENVO=(k,t)=>k=='B'?mixE(DAWN,GLOOM,1-ss(P(t,q('here',5.4)-.1,1.4))):ENV[k];
function stat(s,f){const t=loc(s,f);if(s.o){const w=warp(s,t),c=cam(t);return{c:c[0],k:c[1],d:()=>SC[c[1]](w,PL[c[1]]),e:ENVO(c[1],w)}}const k=keyN(s);return{c:camN(t,k),k,d:()=>NS[k](t,PL[k]),e:NE(k,t)}}
const BND=SEG.slice(1).filter((s,i)=>s!=SEG[5]).map(s=>s.f);
const hid=e=>{if(e)e.style.visibility='hidden'};
function paintL(f){const b=BND.find(b=>Math.abs(f-b)<FL*15),i=b!=null?SEG.findIndex(s=>s.f==b):-1;let c,parts,E;
 if(b!=null){const A=SEG[i-1],B=SEG[i],u=io(P(f/30,b/30-FL/2,FL)),a=stat(A,f),z=stat(B,f),ca=stat(A,b-FL*15).c,cz=stat(B,b+FL*15).c,h=sin(u*PI)*.5;c=[L3(ca[0],cz[0],u),L3(ca[1],cz[1],u),lp(ca[2],cz[2],u)];c[0][1]+=h;parts=[a,z];E=mixE(a.e,z.e,u)}else{const a=stat(segAt(f),f);c=a.c;parts=[a];E={...a.e}}
 G.begin();G.cam(...c);const cx=c[1][0];if(Math.abs(cx-PL.F)>=16){ground(cx);hills(cx);trees(cx,f/30)}for(const p of parts)if(Math.abs(cx-PL[p.k])<16)p.d();E.sc=[cx,0,Math.min(0,c[1][2])-1];E.foc=V.ln(V.sub(c[0],c[1]));const bg=faceL(f)[3];if(bg>.3){E.dof=1;E.foc=2.5}G.end(E)}
/* ---------- what is written in the new parts ---------- */
const n0=HL.length,R0=(k,x,d=.15)=>r(k,x)-d,at1=(s,k,x)=>`${s}@${r(k,x)}`;
hl("It's not just | a g:group g:chat.",R0('and',8.2),R0('we',10.2));
hl(`Live Zoom | g:presentations`,R0('we',10.2)+.1,R0('and',12.1));hl('And g:trainings, | together.',R0('and',12.1),R0('and',13.5));
hl('Missed one?',R0('and',13.5),R0('you',14.4));hl('Watch the | g:replay.',R0('you',14.4),R0('we',16.2));
hl('We g:talk.',R0('we',16.2),R0('we',17.3));hl('We g:ask g:questions.',R0('we',17.3),R0('we',18.7));hl('We help | g:each g:other.',R0('we',18.7),R0('nobody',19.9));
hl('Nobody figures | it out g:alone.',R0('nobody',19.9),R0('we',22.1));hl('Every new face, | like g:family.',R0('we',22.1),R0('we',24.5));
hl('We celebrate | g:every g:step.',R0('we',24.5),R0('no',26.1));hl('No matter | how g:small.',R0('no',26.1),R0('and',27.6));
hl(`What g:worked.@${r('worked',28.2)} | What@${r('what',29)} g:didn't.@${r("didn't",29.2)}`,R0('we',27.7),R0('so',29.9));hl('So you skip | the g:hard g:way.',R0('so',29.9),31.6);
hl('Let me be | g:honest g:with g:you.',R0('and',32),R0('because',33.3));hl('You deserve | g:the g:truth.',R0('because',33.3),R0('sometimes',35.1)-.1);
hl('Some projects will | g:disappoint us.',R0('sometimes',35.1),R0('sometimes',37.8));
hl(`A g:coin,@${r('coin',38.7)} a@${r('a',39.3)} g:token,@${r('token',39.5)} | or@${r('or',40.2)} a@${r('a',40.5)} g:stock@${r('stock',40.5)}`,R0('a',38.5),R0('will',40.8));
hl(`Can g:crash.@${r('crash',41)} | And@${r('and',41.6)} it@${r('it',41.9)} g:hurts.@${r('hurt',42.1)}`,R0('will',40.8),R0("that's",43.3));
hl('So never all our | hope in g:just g:one.',R0("that's",43.3),R0('one',46.9));
hl(`Not one g:coin.@${r('coin',47.3)} | Not@${r('one',48)} one@${r('one',48)} g:token.@${r('token',48.3)}`,R0('one',46.9),R0('or',48.9));hl('Not one g:stock.',R0('or',48.9),50.15);
hl('A tribe built | on g:respect.',R0("we're",50.6),R0('we',52.9));hl("We don't g:spam.",R0('we',52.9),R0('we',54.4));hl("We don't drop links | and g:disappear.",R0('we',54.4),R0('and',56.4));
hl('No private messages | g:nobody g:asked g:for.',R0('and',56.4),R0("that's",59.8));hl("That's how | g:scammers work.",R0("that's",59.8),R0('so',61.3));
hl(`We g:block.@${r('block',61.5)} We@${r('we',62.3)} g:ban.@${r('ban',62.4)} | We@${r('we',63.3)} g:report.@${r('report',63.4)}`,R0('so',61.3),R0('we',64.6));
hl('We never ask for | your g:password.',R0('we',64.6),R0('or',66.3));hl('Or your g:secret | recovery words.',R0('or',66.3),R0('we',68.4));
hl('No \u201cguaranteed\u201d | g:profits.',R0('we',68.4),R0('we',70.5));hl('No g:pressure.',R0('we',70.5),R0('and',71.9));
hl("We never laugh at a | g:beginner's g:question.",R0('and',71.9),R0('because',74.2));hl('Every expert was | once a g:beginner.',R0('because',74.2),R0('so',76.8)-.1);
hl('Please, take this | group g:seriously.',R0('so',76.8),R0('respect',79.3));hl(`Respect the g:tribe.@${r('tribe',79.7)} | Respect@${r('respect',80.6)} g:me.@${r('me',80.9)}`,R0('respect',79.3),R0('and',81.6)-.1);
hl('And most of all, | respect g:yourself.',R0('and',81.6),R0('then',83.9));hl('Then teach | g:others.',R0('then',83.9),R0('because',85.4));hl('We learn best when | we g:teach g:others.',R0('because',85.4),87.7);
hl('We are | g:not g:perfect.',R0('we',88.1),R0("i'm",89.5));hl(`I'm not. | g:Nobody@${r('nobody',90.8)} g:is.@${r('is',91.2)}`,R0("i'm",89.5),R0('some',92)-.1);
hl('Some days, | we will g:fall.',R0('some',92),R0('but',93.9));hl('But falling is | g:not g:failing.',R0('but',93.9),R0('staying',95.8));hl('g:Staying g:down | is.',R0('staying',95.8),R0('so',97.3));
hl('So we | g:get g:up.',R0('so',97.3),R0('we',98.2));hl('We dust | ourselves g:off.',R0('we',98.2),R0('and',99.5));hl(`And try again, | g:wiser.@${r('wiser',100.5)}`,R0('and',99.5),R0('never',102.2)-.1);
hl('Never stop believing | in g:yourself.',R0('never',102.2),R0('your',104.2));hl("Your story | g:isn't g:finished.",R0('your',104.2),R0('your',106.2));hl('Your situation | g:can g:change.',R0('your',106.2),R0('and',107.7));
hl('Your goals are | g:within g:reach.',R0('and',107.7),R0('and',109.9));hl('And when | you g:rise,',R0('and',109.9),R0('reach',110.9));hl(`Reach g:back. | g:Lift@${r('lift',112)} someone@${r('someone',112.3)} up.@${r('up',112.8)}`,R0('reach',110.9),113.5);
const HLN=HL.splice(n0);
for(const h of HL){const s=h.d.textContent;if(/learn best when/.test(s))h.b=h.a;if(/Teach/.test(s)&&/Coach/.test(s))h.b=3310/30;if(/never stop/.test(s))h.b=1830/30-.06}
const CPN=[[]];for(const x of MW){if(x[1]<7.9)continue;const g=CPN[CPN.length-1],n=g.map(k=>k[0]).join(' ').length;if(g.length&&(/[.?!]$/.test(g[g.length-1][0])||/[,:]$/.test(g[g.length-1][0])&&n>9||n+x[0].length>24||x[1]-g[g.length-1][2]>.5))CPN.push([x]);else g.push(x)}
const capN=t=>{const i=CPN.findIndex((g,i)=>t>=g[0][1]-.08&&t<Math.min(g[g.length-1][2]+.35,(CPN[i+1]||[[0,999]])[0][1]-.08));if(i<0)return'';const g=CPN[i];return'<span>'+g.map((x,k)=>t>=x[1]-.04&&t<(g[k+1]?g[k+1][1]-.04:99)?`<b>${x[0]}</b>`:x[0]).join(' ')+'</span>'};
const FCN=[[0,0],[R0('and',32,.05),1],[R0('sometimes',35.1,.45),0],[R0('so',76.8,.2),1],[R0('and',81.6,.3),0],[R0('we',88.1,.05),1],[R0('some',92,.4),0]];
function faceN(t){let i=0;while(i<FCN.length-1&&FCN[i+1][0]<=t)i++;const b=FP[FCN[i][1]],a=FP[FCN[Math.max(0,i-1)][1]],u=i?eo(P(t,FCN[i][0],.55)):1,v=i?bk(P(t,FCN[i][0],.55)):1;return[lp(a[0],b[0],u),lp(a[1],b[1],u),lp(a[2],b[2],v),lp(a==FP[0]?0:1,b==FP[0]?0:1,u),FCN[i][1]]}
const faceL=f=>{const s=segAt(f),t=loc(s,f);return s.o?face(t):faceN(t)};
function words(L,t){for(const h of L){const on=t>=h.a-.02&&t<h.b+.02;h.d.style.visibility=on?'visible':'hidden';if(!on)continue;const out=P(t,h.b-.13,.13);h.d.style.opacity=1-out;h.d.style.transform=`translateY(${-24*out}px)`;for(const x of h.w){const p=P(t,+x.dataset.t,.42);x.firstChild.style.transform=`translateY(${(1-eo(p))*115}%)`;x.style.opacity=p>0?1:0}}}
function uiN(t){HL.forEach(h=>hid(h.d));['role','pill','s1','s2','r1','r2','r3','r4','e1','e2','e3','e4','e5'].forEach(k=>hid($(k)));words(HLN,t);const[fx,fy,fs,bg]=faceN(t),c=capN(t);if(ui.c!==c){$('cap').innerHTML=c;ui.c=c}const cs=$('cap').style,sm=bg<.5;
 cs.left=sm?'340px':'0';cs.width=sm?'716px':'1080px';cs.top='1560px';cs.transform='translateY(-50%)';cs.textAlign=sm?'left':'center';cs.opacity=Math.abs(bg-.5)<.4?0:1;const f=$('face').style;f.visibility='visible';f.transform=`translate(${fx}px,${fy+sin(t*1.4)*4*bg}px) scale(${fs})`;f.zIndex=1;$('dim').style.opacity=.5*bg;$('sh').style.opacity=1}
window.R=async T=>{const f=T*30,n=Math.min(NF-1,Math.round(f));if(R.n!=n){fi.src=AV+'f'+String(n).padStart(5,'0')+'.jpg';await fi.decode();R.n=n}
 const c=BND.find(b=>Math.abs(f-b)<(FL/2-.03)*30);if(c!=null){const N=5;for(let k=0;k<N;k++){paintL(f+k/N*.6);ax.globalAlpha=1/(k+1);ax.drawImage(cv,0,0)}const x0=camX(f),x1=camX(f+.6),px=Math.abs(x1-x0)/12/.42*W/N;ac.style.visibility='visible';$('mbf').setAttribute('stdDeviation',`${Math.min(40,px*.5).toFixed(1)} 0`);ac.style.filter=px>1?'url(#mb)':''}else{paintL(f);ac.style.visibility='hidden'}
 const s=segAt(f);if(s.o){HLN.forEach(h=>hid(h.d));ui(loc(s,f))}else uiN(loc(s,f))};
const camX=f=>{const b=BND.find(b=>Math.abs(f-b)<FL*15);if(b==null)return stat(segAt(f),f).c[0][0];const i=SEG.findIndex(s=>s.f==b),u=io(P(f/30,b/30-FL/2,FL));return lp(stat(SEG[i-1],b-FL*15).c[0][0],stat(SEG[i],b+FL*15).c[0][0],u)};
window.INFO={T:NF/30,NF,SEG,BND,CT:SEG[5].f,warp:[SEG[4].e-Math.round((3310/30-W0)*30)-1,SEG[5].f+Math.round((W1-3385/30)*30)+1],HLN:HLN.map(h=>[h.d.textContent,h.a,h.b]),FCN};
document.fonts.load('800 80px "Inter Display"').then(()=>document.fonts.ready).then(()=>{for(const h of HLN){let m0=0;for(const l of h.d.querySelectorAll('.l')){const g=document.createRange();g.selectNodeContents(l);m0=Math.max(m0,g.getBoundingClientRect().width)}h.d.style.fontSize=Math.min(118,98*1000/m0)+'px'}window.READYL=true});
