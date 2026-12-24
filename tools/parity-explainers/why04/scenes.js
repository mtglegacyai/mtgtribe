/* Why Now?: a quiet road becomes a busy highway; the person who builds the bridge walks across it first. */
'use strict';
const X={R:0,V:70,B:125,D:185,P:240,J:300,W:345,M:392,T:440,S:485,C:535,L:590};
const tEnd=(VAR=='site'?q('tap',107.8):q('everything',107.9))-.12;
window.PREP=()=>new Promise((ok,no)=>{const s=document.createElement('script');s.src='../why04/jd.js';s.onerror=no;s.onload=()=>{const i=new Image();i.onload=()=>{window.JDI=i;ok()};i.onerror=no;i.src=window.JD};document.head.appendChild(s)});
/* ---------- the camera ---------- */
shot(-1,q('come',3)-.25,[1.2,3.4,13.5],[0,1.7,-6],[.8,3.6,13],[0,1.8,-6]);
shot(q('come',3)+.6,q("that's",6.8)-.2,[0,6.6,15.5],[0,2.4,-8],[0,6.9,16.2],[0,2.6,-8]);
shot(q("that's",6.8)+.4,q('in',10.1)-.35,[0,6.4,16.0],[0,3.3,-8],[0,6.0,14.8],[0,3.4,-8]);
shot(q('in',10.1)+.35,q('in',13.4)-.3,[X.V-1.6,2.3,12.0],[X.V-1.8,2.5,0],[X.V-1.8,2.3,11.4],[X.V-1.8,2.5,0]);
shot(q('in',13.4)+.4,q('what',18.3)-.35,[X.V+.6,2.7,14.4],[X.V+.4,3.0,0],[X.V+.2,2.8,14.0],[X.V+.3,3.0,0]);
shot(q('what',18.3)+.45,q('it',24.4)-.3,[X.B,3.2,15.2],[X.B,3.3,0],[X.B+.6,3.0,14.2],[X.B,3.2,0]);
shot(q('it',24.4)+.3,q('trading',26.8)-.3,[X.B+.6,3.0,11.6],[X.B+.1,3.1,0],[X.B-.2,2.9,11.0],[X.B,3.05,0]);
shot(q('trading',26.8)+.3,q('and',29.1)-.35,[X.B,3.1,14.6],[X.B,3.3,0],[X.B,3.1,14.0],[X.B,3.3,0]);
shot(q('and',29.1)+.4,q('traders',31.5)-.4,[X.D-14,8.4,12.5],[X.D-14,.9,-.4],[X.D-14,7.9,12.0],[X.D-14,.9,-.4]);
shot(q('traders',31.5)+.35,q('why',38.4)-.35,[X.D+8,2.6,13.8],[X.D+8,2.6,0],[X.D+8,2.5,12.9],[X.D+8,2.6,0]);
shot(q('why',38.4)+.4,q('and',43.8)-.3,[X.P-1.0,2.8,15.0],[X.P,2.9,0],[X.P+.6,2.7,14.4],[X.P,2.9,0]);
shot(q('and',43.8)+.3,q('so',46.7)-.35,[X.P,3.0,14.2],[X.P,3.3,0],[X.P,3.0,13.6],[X.P,3.3,0]);
shot(q('so',46.7)+.4,q("there's",56.9)-.4,[X.J+.8,2.5,12.9],[X.J,3.15,0],[X.J-.3,2.4,11.9],[X.J,3.1,0]);
shot(q("there's",56.9)+.4,q('parity',62.1)-.3,[X.W+.6,2.9,12.6],[X.W,2.75,0],[X.W-.2,2.8,11.6],[X.W,2.75,0]);
shot(q('parity',62.1)+.3,q('in',65.4)-.2,[X.M-.6,2.9,14.8],[X.M,2.85,0],[X.M-.4,2.8,14.4],[X.M,2.85,0]);
shot(q('in',65.4)+.2,q('and',71.1)-.4,[X.M-.2,2.7,14.4],[X.M,2.85,0],[X.M+.5,2.7,14.0],[X.M,2.85,0]);
shot(q('and',71.1)+.4,q('today',80.2)-.35,[X.T-.7,2.6,13.0],[X.T,2.8,0],[X.T+.6,2.5,12.0],[X.T,2.8,0]);
shot(q('today',80.2)+.35,q('parity',83.3)-.25,[X.S-2.6,2.0,10.2],[X.S-2.6,1.85,0],[X.S-2.7,1.9,9.6],[X.S-2.6,1.85,0]);
shot(q('parity',83.3)+.45,q('next',88.1)-.35,[X.S+.7,2.9,14.0],[X.S+.4,3.0,0],[X.S+.4,2.8,13.6],[X.S+.4,3.0,0]);
shot(q('next',88.1)+.4,q('and',92.9)-.35,[X.C-.5,2.7,13.0],[X.C,3.1,0],[X.C+.3,2.6,12.4],[X.C,3.1,0]);
shot(q('and',92.9)+.4,q('so',96.2)-.3,[X.L-.5,2.7,14.4],[X.L,3.3,0],[X.L+.2,2.6,13.6],[X.L,3.3,0]);
shot(q('so',96.2)+.4,q('the',98.9)-.35,[0,6.2,15.6],[0,3.0,-8],[0,5.9,14.6],[0,3.1,-8]);
shot(q('the',98.9)+.4,tEnd+.3,[X.M-.4,2.8,13.8],[X.M,2.9,0],[X.M+.4,2.7,12.8],[X.M,2.9,0]);
shot(tEnd+1.4,TT+1,[X.M,3.3,15.6],[X.M,3.2,0],[X.M,3.5,16.6],[X.M,3.2,0]);

/* ---------- the open road in the morning ---------- */
const road=()=>T('road4',256,256,(x,a)=>{x.fillStyle='#3a4856';x.fillRect(0,0,a,a);for(let i=0;i<900;i++){x.fillStyle=['#414f5e','#34414e','#3e4c59'][i%3];x.fillRect(rnd(i)*a,rnd(i+.5)*a,4,3)}});
const strip=(cx,z,wd,o={})=>{for(let i=Math.floor((cx-28)/8);i<=Math.ceil((cx+28)/8);i++)at(i*8,.012,z,()=>{G.rx(-PI/2);G.quad(8.02,wd,{tx:road(),r:.8,k:.1})});for(const s of[-1,1])at(cx,.02,z+s*(wd/2-.12),()=>G.box(56,.012,.09,0,m('#f3efe2')));for(let k=1;k<(o.n||2);k++)for(let i=Math.floor((cx-26)/1.6);i<=Math.ceil((cx+26)/1.6);i++)at(i*1.6,.022,z-wd/2+k*wd/(o.n||2),()=>G.box(.8,.012,.08,0,m('#f3efe2')))};
const post=(s,bg,fg,a=[2.2,.62],h=1.7,o={})=>{for(const u of(a[0]>2.6?[-a[0]*.36,a[0]*.36]:[0]))G.rod([u,0,-.1],[u,h,-.1],.06,m('#c9d3d8',{r:.3,k:.8}));at(0,h+a[1]/2-.1,0,()=>lb(s,a,bg,fg,{es:.35,...o}))};
const month=(s,p,o={})=>popIn(p,()=>{G.box(1.9,1.35,.16,.1,m('#f7f1e2',{e:'#ffffff',es:.2}));at(0,.42,.05,()=>lb(s,[1.9,.52],o.bg||'#d9695a','#ffffff',{es:.35,fs:.62}));for(let i=0;i<10;i++)at(-.68+(i%5)*.34,-.06-Math.floor(i/5)*.34,.09,()=>G.box(.24,.24,.02,.03,m('#c3cdd1')))});

/* ---------- R: two lanes become six (27 to 79.5 is 2.9 times: two lanes, then six) ---------- */
function sceneR(t){const nn=q('nine',3.5),wd=q('wide',5),bz=q('busy',5.6),pm=q('prediction',7.6),yr=q('twenty',8.4),back=t>90;const g=back?1:ss(P(t,nn-.1,wd-nn+.35)),lw=1.7,L=lp(2,6,g)*lw/2;
 /* the road, away from us */for(let i=0;i<9;i++)at(0,.012,8-i*9,()=>{G.rx(-PI/2);G.quad(L*2,9.02,{tx:road(),r:.8,k:.1})});for(const s of[-1,1])at(s*(L-.12),.02,-30,()=>G.box(.09,.012,86,0,m('#f3efe2')));
 for(let k=-2;k<=2;k++){const a=Math.abs(k)==0?1:cl((L-Math.abs(k)*lw-.3)*3);if(a>0)for(let i=0;i<22;i++)at(k*lw,.022,11-i*2.6,()=>G.box(.09,.012,1.3,0,m(k==0?'#ffd27a':'#f3efe2',{a:a<1?a:undefined})))}
 /* cars: one, then a stream in every lane */const go=(ln,z,i)=>at(ln,.36,z,()=>car(i),ln<0?PI/2+PI:PI/2);
 const flow=(ln,i0,n,sp,p)=>{for(let i=0;i<n;i++){const u=((i/n+rnd(i0)*.7+t*sp/62)%1),z=ln<0?-50+u*62:12-u*62;if(rnd(i0*9+i)<p)go(ln,z,i0*5+i)}};
 if(g<.9)go(lw/2,7.5-(t+1)*2.6,1);const f=back?1:P(t,wd-.5,1.3);if(f>0){const lanes=[.5,-.5,1.5,-1.5,2.5,-2.5];lanes.forEach((l,k)=>{if(L>Math.abs(l)*lw+.6||back)flow(l*lw,k+1,9,5.2+(k%3)*.9,f)})}
 /* the month at the roadside */const sx=lp(3.2,7.5,g);at(sx,0,lp(1.5,-3.5,g),()=>{G.rod([0,0,-.1],[0,1.6,-.1],.06,m('#c9d3d8'));at(0,2.1,0,()=>{const k=P(t,q('months',3.8)-.3,.5);if(k<1&&!back){G.rx(ss(k)*PI/2);month('JANUARY',P(t,q('quiet',.8)-.8,.4))}else{G.rx(-(1-ss(P(t,q('months',3.8)+.2,.4)))*PI/2);month('SEPTEMBER',1,{bg:'#3f9fb6'})}})});
 /* the sign over the road */const s0=back?1:P(t,pm-.35,.6);if(s0>0)at(0,lp(9,0,eo(s0)),-3,()=>{for(const s of[-1,1])G.rod([s*6.0,0,0],[s*6.0,6.2,0],.12,m('#c9d3d8',{r:.3,k:.8}));G.rod([-6,6.1,-.1],[6,6.1,-.1],.1,m('#c9d3d8',{r:.3,k:.8}));at(0,5.5,.1,()=>lb('PREDICTION MARKETS',[7.6,1.05],'#1f7a5c','#ffffff',{es:.4,d:.16}));const y=back?P(t,q('growing',97.8)-.3,.45):P(t,yr-.1,.45);at(0,4.35,.1,()=>popIn(y,()=>lb(back?'STILL GROWING':'2026',[back?4.2:2.4,.85],'#e7a93c','#2b1a05',{es:.45})))});
 for(let i=0;i<9;i++)for(const s of[-1,1])at(s*(lp(5,8.6,g)+(s>0&&i<3?3.4*g:0)+rnd(i+s*3+5)*2.2),0,3-i*6,()=>tree(i+(s>0?9:0),t))}

/* ---------- V: one car is one billion dollars ---------- */
const VC=(i,p,t)=>{if(p<=0)return;const r=Math.floor(i/9),k=i%9;at((k-4)*.52,.3+r*.44+(1-bnc(p))*2.4,0,()=>{G.s(.5);car(i*3+r,1)},-PI/2)};
function sceneV(t){const j=q('january',10.3),tw=q('twenty',11.1),s=q('september',13.5),sv=q('seventy',14.3),hf=q('half',15.3),sg=q('single',16.6);
 at(X.V,0,0,()=>{strip(X.V-X.V,-3.6,2.6);
  const park=(x,n,a,d,nm,c,cap,pc)=>at(x,0,-.5,()=>{const fl=Math.ceil(n/9);const p=P(t,a-1.2,.5);if(p<=0)return;at(0,.06,0,()=>G.box(5.2,.12,1.5,.03,m('#b8c2c6')));for(let r=0;r<fl;r++){const q0=P(t,a-.1+r*d*9,.3);if(r&&q0>0)at(0,.1+r*.44,0,()=>G.box(5.0,.05,1.2,.02,m('#dfe6e8',{r:.6})))}if(P(t,a+n*d,.1)>0||1)for(const u of[-2.52,2.52])G.rod([u,0,-.45],[u,Math.max(.3,.1+fl*.44*cl(P(t,a,n*d))),-.45],.05,m('#dfe6e8'));for(let i=0;i<Math.floor(n);i++)VC(i,P(t,a+i*d,.4),t);if(n%1)at((Math.floor(n)%9-4)*.52,.3+Math.floor(n/9)*.44,0,()=>popIn(P(t,hf-.15,.4),()=>{G.s(.27);car(3,1)}),-PI/2);
   at(0,.24,1.05,()=>popIn(P(t,a-1.0,.4),()=>lb(nm,[2.2,.46],c,'#ffffff',{es:.35,d:.08})));at(0,fl*.44+.75,.2,()=>popIn(P(t,pc,.45),()=>lb(cap,[2.9,.8],'#e7a93c','#2b1a05',{es:.45})))});
  park(-3.6,27,tw-.35,.028,'JANUARY','#d9695a','$27 BILLION',q('seven',11.4)-.1);park(3.5,79.5,sv-.35,.0145,'SEPTEMBER','#3f9fb6','$79.5 BILLION',hf-.1);
  at(-3.6,3.35,.4,()=>popIn(P(t,q('dollars',12.3)-.2,.4)*(1-P(t,s-.4,.3)),()=>lb('1 CAR = $1 BILLION',[3.0,.5],'#f4f7fb','#0d2542',{es:.4})));
  at(-3.6,3.3,.4,()=>popIn(P(t,sg-.2,.45),()=>lb('ONE MONTH EACH',[2.7,.52],'#f4f7fb','#0d2542',{es:.4})));
  at(-.2,0,2.0,()=>man({...GIRL,t,face:t>sv?'wow':'joy',head:[t>s-.3?.7:-.6,-.2],aR:t>s?[.45,.8,.1]:null,aL:t>s?null:[-.45,.75,.1],hop:pu(t,hf,.5)*.2}));
  for(let i=0;i<4;i++){const u=((t*.09+i*.25)%1)*50-25;at(u,.34,-4.1+(i%2)*1.0,()=>car(i+2))}})}   // the road runs behind the car parks: nothing passes in front of the month signs

/* ---------- B: the bridge counter ---------- */
function river(x,wd=11){for(const z of[-24,-14,-4,6,14])at(x,.03,z,()=>{G.rx(-PI/2);G.quad(wd,10.02,{c:'#3d8fae',r:.12,k:1.3})});for(let i=0;i<22;i++)at(x+(rnd(i)-.5)*wd*.8,.05,12-i*1.5,()=>G.box(.9,.01,.05,0,{c:'#bfe6f0',e:'#bfe6f0',es:.3,a:.55}));for(const s of[-1,1])for(let i=0;i<9;i++)at(x+s*(wd/2+.1),.02,12-i*3.4,()=>G.ball(.9+rnd(i)*.5,m('#4c8d66'),.3))}
const BY=1.35;
function deck(t,o={}){const c=m(o.c||'#c96a55',{r:.4,k:.6}),W0=o.w||2.2;at(0,BY-.12,0,()=>G.box(26,.22,W0,.05,m('#8fa0a8',{r:.7})));at(0,BY+.0,0,()=>G.box(26,.02,W0-.3,0,m('#3a4856')));for(const x of[-4.6,4.6])for(const s of[-1,1])at(x,2.5,s*W0/2,()=>G.box(.4,5.0,.3,.08,c));for(const x of[-4.6,4.6])for(const y of[2.2,4.8])at(x,y+.0,0,()=>G.box(.34,.28,W0,.06,c));for(const s of[-1,1]){const cb=x=>{const u=Math.abs(x)<4.6?x/4.6:1+(Math.abs(x)-4.6)/6;return Math.abs(x)<4.6?BY+.6+(4.9-BY-.6)*u*u:lp(4.9,BY+.1,Math.min(1,(Math.abs(x)-4.6)/6))};let p=null;for(let x=-11;x<=11.01;x+=.7){const a=[x,cb(x),s*W0/2];if(p)G.rod(p,a,.05,c);if(Math.abs(x)<10.4)G.rod(a,[x,BY,s*W0/2],.018,m('#e6d8c8'));p=a}G.rod([-13,BY+.42,s*W0/2],[13,BY+.42,s*W0/2],.025,m('#e6d8c8'))}}
function sceneB(t){const nm=q('number',18.6),ct=q('counting',19.9),bs=q('busy',23),nt=q('tell',24.6),mo=q('money',25.2),tv=q('volume',27),sm=q('same',27.7);
 at(X.B,0,0,()=>{river(0,12);deck(t);const v=3.4,gp=2.05,t0=ct-1.4;let n=0;for(let i=0;i<26;i++){const x=-13+(t-t0-i*gp/v)*v;if(x>1.4)n++;if(x>-14&&x<14)at(x,BY+.36,.1,()=>{car(i);const pq=P(t,mo-.5,.4)*(1-P(t,q('trading',26.8)-.3,.3));if(pq>0&&x>-1&&x<6.6)at(0,.95+sin(t*4+i)*.04,0,()=>popIn(pq,()=>{G.s(.95);lb('$ ?',[.95,.56],'#f4f7fb','#0d2542',{es:.4})}))})}
  /* the counter */at(0,4.35,.6,()=>{const f=P(t,tv-.3,.5);G.s(1+.05*pu(t,bs,.5));flip(f,[4.4,.95],['CARS: '+String(Math.max(0,n)).padStart(3,'0'),'#122c47','#ffd27a'],['TRADING VOLUME','#122c47','#8fe0f0'],{es:.8,fs:.62})});
  at(0,3.45,.6,()=>popIn(P(t,bs-.3,.4)*(1-P(t,nt-.2,.3))+P(t,sm-.25,.4),()=>lb('HOW BUSY? ✔',[2.7,.56],'#2fbf87','#06301f',{es:.45})));
  at(0,3.45,.65,()=>popIn(P(t,nt-.1,.4)*(1-P(t,q('trading',26.8)-.35,.3)),()=>lb('HOW MUCH MONEY? ✘',[3.7,.56],'#d9695a','#ffffff',{es:.45})));
  /* the person who counts, on the bank */at(-6.9,.05,3.4,()=>{at(0,.35,-.1,()=>G.box(1.3,.7,1.1,.06,m(C.wood)));at(0,.7,0,()=>man({...DAD,t,face:'joy',head:[.6+sin(t*2)*.12,.0],aL:[-.12,.62,.42],aR:[.2,.6+.05*Math.max(0,sin(t*v/gp*PI*2)),.42],hold:(a,b)=>at(b[0]-.08,b[1]+.06,b[2]+.04,()=>{G.cyl(.09,.12,m('#d9e2e6',{r:.2,k:1.2}));at(0,.09,0,()=>G.cyl(.03,.06,m(C.red)))})}),.2)});
  at(6.8,.05,3.2,()=>man({...GIRL,t,face:'joy',head:[-.6,-.1],aL:t>nt-.3&&t<tv?[-.4,.85,.1]:[-.28,.4,.2]}),-.2)})}

/* ---------- D: a crossing from above, busy in every direction; then one person becomes ten ---------- */
function sceneD(t){const ed=q('every',30.1),x0=X.D-14;at(x0,0,0,()=>{for(const ry of[0,PI/2]){G.save();G.ry(ry);for(let i=-1;i<=1;i++)at(i*6.6,ry?.012:1.72,0,()=>{G.rx(-PI/2);G.quad(6.62,3.6,{tx:road(),r:.8,k:.1})});if(!ry){at(0,1.58,0,()=>G.box(19.8,.24,3.9,.04,m('#b8c2c6')));for(const s of[-1,1]){at(0,1.95,s*1.9,()=>G.box(19.8,.3,.12,.03,m('#e6eceb')));for(let i=-2;i<=1;i++)at(i*5+2.5,.75,s*1.2,()=>G.box(.5,1.5,.5,.06,m('#a9b5ba')))}}for(let i=-5;i<=5;i++)at(i*1.7,ry?.03:1.74,0,()=>G.box(.8,.012,.08,0,m('#ffd27a')));G.restore()}
   for(let k=0;k<4;k++){G.save();G.ry(k*PI/2);const n=lp(2,6,P(t,ed-1.6,1));for(let i=0;i<n;i++){const u=((t*4.6+i*5.1+k*2.55)%30)-15;if(Math.abs(u)<9.2)at(u,k%2?.36:2.06,.88,()=>car(i+k*3))}at((k%2?4.6:4.4)+sin(t*4)*.12,.06,k%2?2.6:3.1,()=>popIn(P(t,ed-.2+k*.12,.4),()=>{G.rx(-PI/2);G.flat('arr4',[[-.8,-.22],[.3,-.22],[.3,-.55],[1.1,0],[.3,.55],[.3,.22],[-.8,.22]],.12,m('#ffd27a',{e:'#ffbf4a',es:.6}))}));G.restore()}
   for(const[a,b]of[[-5,-5],[5,-5],[-5.6,4.2],[5.6,4.2],[-9,-6],[9,-6]])at(a,0,b,()=>tree(a+20,t))});
 const sx=q('six',32.1),mi=q('million',34.5),pr=q('person',35.7),tn=q('ten',36.8);at(X.D+8,0,0,()=>{for(const n of[0,1]){const x=n?2.6:-4.4,wd=n?6.2:2.6,p=P(t,n?q('to',33.7)-.2:q('traders',31.5)-.2,.45);at(x,.1,0,()=>popIn(p,()=>{G.box(wd,.2,3.0,.08,m(n?'#3f9fb6':'#d9695a',{r:.6}));at(0,-.0,1.55,()=>lb(n?'SEPTEMBER':'JANUARY',[2.0,.38],n?'#1f5f73':'#8f3f33','#ffffff',{es:.35,d:.08}));at(0,3.7,-.6,()=>popIn(P(t,n?q('six',33.9)-.2:sx-.2,.45),()=>lb(n?'6.8 MILLION':'660,000',[n?3.7:2.5,.85],'#e7a93c','#2b1a05',{es:.45})));at(0,2.95,-.6,()=>popIn(P(t,n?mi:sx+.6,.4),()=>lb('TRADERS',[1.7,.42],'#f4f7fb','#0d2542',{es:.4})))}))}
   at(-4.4,.2,.1,()=>popIn(P(t,sx-.2,.45),()=>man({...GIRL,t,face:'joy',aR:t>pr-.3?[.42,.95+sin(t*8)*.05,.1]:null,hop:pu(t,pr,.5)*.25})));
   for(let i=0;i<10;i++){const r=i<5?0:1,p=P(t,tn-.35+i*.07,.4);at(.4+(i%5)*1.12+r*.5-.3,.2,.75-r*1.25,()=>popIn(p,()=>man({t:t+i*.4,i:i,hs:i%4,co:['#2f97a6','#c98a2c','#a8574a','#5a6f9a','#6f8f6a'][i%5],face:'joy',aR:i%2?[.34,.95+sin(t*7+i)*.05,.05]:null,aL:i%3==0?[-.34,.95+sin(t*7+i)*.05,.05]:null,hop:t>tn+.5?Math.max(0,sin(t*4.4+i))*.16:pu(t,tn-.3+i*.07,.5)*.3})))}})}

/* ---------- P: more people, more filling stations, more prices, more gaps ---------- */
const PST=[[-4.3,43,2.2],[-.7,47,3.0],[2.9,44,2.4],[6.5,49,3.35]];
function sceneP(t){const mp=q('people',40.3),pf=q('platforms',41.3),pc=q('prices',42.6),gp=q('gaps',45.1),pz=q('parity',39.1);
 at(X.P,0,0,()=>{strip(0,3.4,3.4);PST.forEach(([x,c,h],i)=>{const p=P(t,i<1?q('why',38.4)-.6:pf-.5+i*.17,.5),cc=['#4fb4cc','#e7a93c','#2fbf87','#d9695a'][i];at(x,0,-1.4,()=>popIn(p,()=>{at(.9,.05,-.6,()=>G.box(3.2,.1,2.4,.03,m('#b8c2c6')));for(const s of[-1,1])G.rod([.9+s*1.1,0,-.6],[.9+s*1.1,2.0,-.6],.07,m('#e9eef0'));at(.9,2.05,-.5,()=>{G.box(3.0,.3,2.1,.08,m('#f4f6f5'));at(0,0,1.06,()=>G.box(3.0,.14,.03,.01,m(cc,{e:cc,es:.5})))});at(.9,.55,-.5,()=>{G.box(.5,.9,.4,.08,m(cc,{r:.5}));at(0,.2,.21,()=>G.box(.32,.22,.02,.02,m('#dff4f8',{e:'#bfeaf5',es:.5}))) });
    /* the price on its mast */G.rod([-1.1,0,.2],[-1.1,h+.9,.2],.09,m('#e9eef0'));at(-1.1,h+1.25,.3,()=>{lb('PLATFORM '+'ABCD'[i],[1.75,.36],cc,'#0d2542',{es:.4,d:.16});at(0,-.56,0,()=>{const on=P(t,(i<1?q('means',42.2):pc)-.35+i*.13,.4);G.s(1+.1*pu(t,gp-.3+i*.1,.4));lb(on>0?'YES '+c+'¢':'YES ?',[1.75,.72],'#122c47',on>0?'#ffd27a':'#6f8596',{es:.6,d:.16})})})}))});
   for(let i=0;i<3;i++){const[a,,ha]=PST[i],[b,,hb]=PST[i+1],g=P(t,gp-.35+i*.2,.45),y0=ha+.69,y1=hb+.69,mx=(a+b)/2-1.1,d=Math.abs(PST[i][1]-PST[i+1][1]);if(g<=0)continue;const mt={c:'#ffd27a',e:'#ffbf4a',es:1.1,ns:1},hi=Math.max(y0,y1),lo=Math.min(y0,y1);for(const[y,s]of[[y0,a-1.1+.95],[y1,b-1.1-.95]])G.rod([s,y,-1.05],[lp(s,mx,g),y,-1.05],.03,mt);G.rod([mx,lp(y0,Math.min(y0,y1),1),-1.05],[mx,lp(lo,hi,g),-1.05],.05,mt);at(mx,hi+.55,-.95,()=>popIn(g,()=>lb('GAP '+d+'¢',[1.35,.5],'#ffd27a','#2b1a05',{es:.6})))}
   /* people and cars arrive */const n=lp(3,13,P(t,mp-1.4,2));for(let i=0;i<n;i++){const s=i%2?1:-1,x=((t*1.0+i*3.1)%22)-11;at(s*x,0,1.0+(i%3)*.42-.4,()=>man({t,i:i+1,hs:i%4,walk:t*7+i,face:'joy'}),s*PI/2)}for(let i=0;i<lp(1,7,P(t,mp-.6,2));i++){const k=i%2,u=((t*3.6+i*5.3)%36)-18;at(k?u:-u,.36,2.7+k*1.6,()=>car(i+1),k?0:PI)}
   at(0,3.9,-.4,()=>popIn(P(t,pz-.6,.4)*(1-P(t,mp-.3,.3)),()=>{G.ry(sin(t*2)*.2);mark(.62,1,{es:.35})}))})}

/* ---------- J: who is building this ---------- */
const jdT=()=>T('jdp',512,512,(x,a)=>{x.fillStyle='#12324a';x.fillRect(0,0,a,a);const i=window.JDI;x.drawImage(i,0,0,a,a)});
function sceneJ(t){const wh=q('who',47.1),nm=q('name',48.6),jd=q('j',49),fo=q('founder',50.9),ce=q('c',51.6),me=q('mechanical',53.8),te=q('technology',55);
 at(X.J,0,0,()=>{strip(0,4.4,2.6);for(const x of[-3.4,3.4])for(const s of[-.5,.5])G.rod([x+s*.4,0,-1.2],[x,1.4,-1.0],.09,m('#8fa0a8',{r:.4,k:.7}));
  at(0,2.8,-1,()=>{G.box(9.4,3.7,.3,.16,m('#183a50',{r:.5,k:.4}));at(0,0,.12,()=>G.box(9.0,3.3,.12,.1,m('#10293c',{r:.6})));for(let i=0;i<9;i++)at(-4+i,1.98,.45,()=>{G.rod([0,0,-.4],[0,.1,0],.03,m('#c9d3d8'));G.ball(.09,{c:'#fff0c8',e:'#ffd98a',es:1.6,ns:1})});
   /* a question mark, then his real photo */const f=P(t,nm-.35,.6);at(-2.75,0,.32,()=>{const x=ss(f)*PI,b=x>PI/2;G.save();G.ry(b?x-PI:x);G.save();G.rx(PI/2);G.cyl(1.42,.16,m('#e7a93c',{r:.3,k:1,e:'#e7a93c',es:.25}),.1,64);G.restore();at(0,0,.09,()=>{if(b)G.quad(2.6,2.6,{tx:T('jdr',512,512,(x,a)=>{x.clearRect(0,0,a,a);x.save();x.beginPath();x.arc(a/2,a/2,a/2-3,0,7);x.clip();x.drawImage(window.JDI,0,0,a,a);x.restore()}),un:1,ns:1,c:[1,1,1],a:.999});else G.quad(2.2,2.2,{tx:T('jq',300,300,x=>txt(x,'?',150,150,250,'#ffd27a')),un:1,ns:1,c:[1,1,1],a:.999})});G.restore()});
   const wr=(s,y,h,fs,col,p,wdt=5.0)=>{if(p>0)at(1.65,y,.22,()=>{G.s(lp(.9,1,eo(p)));G.quad(wdt,h,{tx:T('j|'+s,1000,Math.round(1000*h/wdt),(x,a,b)=>txt(x,s,10,b/2,fs*b,col,{a:'left'})),un:1,ns:1,c:[1,1,1],a:Math.min(.999,p)})})};
   wr('JD Osorio',.86,.95,.95,'#ffffff',P(t,jd-.1,.4));wr('Founder & CEO, Parity Arbitrage',.12,.44,.68,'#ffd27a',P(t,fo-.15,.4));
   at(.28,-.72,.26,()=>popIn(P(t,me-.2,.4),()=>lb('Mechanical engineer',[2.45,.5],'#4fb4cc','#0d2542',{es:.4,d:.08})));at(3.0,-.72,.26,()=>popIn(P(t,te-.2,.4),()=>lb('Tech entrepreneur',[2.35,.5],'#2fbf87','#06301f',{es:.4,d:.08})));
   at(-2.75,1.32,.55,()=>{});G.light([-2,1.5,2.4],4,'#ffe2b0',1.0)});
  /* people look up at it */for(let i=0;i<5;i++)at(-4+i*1.9+(i>1?.6:0),0,2.0+(i%2)*.4,()=>kid({t,i:i+1,hs:i%4,aR:i==3&&t>nm?[.3,.9,-.2]:null},i%2?.8:1),PI+(i-2)*-.1);
  /* the site behind: a crane */at(7.4,0,-7,()=>{const c=m('#e7a93c',{r:.4});G.rod([0,0,0],[0,8.4,0],.16,c);G.rod([-3,7.6,0],[5,7.6,0],.12,c);G.rod([0,8.4,0],[5,7.6,0],.04,c);G.rod([0,8.4,0],[-3,7.6,0],.04,c);G.rod([-3.0,7.6,0],[-3.0,5.4+sin(t*.8)*.3,0],.03,c);at(-3,5.2+sin(t*.8)*.3,0,()=>G.box(1.4,.3,.4,.03,m('#d9695a')))})})}

/* ---------- W: the old picture: an engineer walks across his own bridge first ---------- */
function arch(c,W0=1.7,o={}){/* a stone arch from -5 to 5 */const st=m(c,{r:.9}),n=17;for(let i=0;i<n;i++){const a=PI*(i+.5)/n;at(cos(a)*3.1,.15+sin(a)*1.55,0,()=>{G.rz(Math.atan2(sin(a)*1.55/1.55*1,cos(a)*.5)-PI/2+0);G.box(.62,.42,W0+.1,.05,m(i%2?c:o.c2||'#d8c7a4',{r:.9}))})}for(let i=-10;i<=10;i++){const x=i*.55,top=AY(x);if(Math.abs(x)>3.25)at(x,top/2-.1,0,()=>G.box(.56,top,W0,.02,st));else{const lo=.15+Math.sqrt(Math.max(0,1-(x/3.35)**2))*1.72;if(top-lo>.05)at(x,(top+lo)/2-.05,0,()=>G.box(.56,top-lo,W0,.02,st))}at(x,top,0,()=>{G.rz(Math.atan((AY(x+.1)-AY(x-.1))/.2));G.box(.6,.1,W0+.16,.02,m(o.c3||'#e7dbc0',{r:.9}))});for(const s of[-1,1])if(i%2==0)at(x,top+.22,s*W0/2,()=>G.box(.16,.4,.12,.03,m(o.c3||'#e7dbc0')))}for(const s of[-1,1]){let p=null;for(let i=-10;i<=10;i++){const x=i*.55,a=[x,AY(x)+.44,s*W0/2];if(p)G.rod(p,a,.05,m(o.c3||'#e7dbc0'));p=a}}}
const AY=x=>1.05+1.05*Math.exp(-(x*x)/9);
function sceneW(t){const en=q('engineer',57.8),wk=q('walks',58.4),br=q('bridge',59.4),lt=q('lets',60.3),us=q('use',61.1),pi=q('picture',57.3);
 at(X.W,0,0,()=>{river(0,7);arch('#c9b48c');
  const u=P(t,wk-.75,us+.2-wk+.5),x=lp(-4.9,4.4,u),mv=u>0&&u<1;at(x,AY(x)+.05,.1,()=>eng2({t,co:'#2f7f96',walk:mv?t*8.5:null,face:'joy',aR:mv&&t>br?[.36,.95,.1]:null}),mv?PI/2-.35:.2);
  /* the others wait behind the rope */const op=t>us+.35;for(let i=0;i<4;i++)at(-6.6-i*.85,0.05,.5+(i%2)*.7,()=>man({t,i:i+1,hs:i%4,face:'joy',head:[.8,-.1],aL:null,hop:t>lt?Math.max(0,sin(t*4+i))*.1:0}),.6);for(const z of[-.5,1.4])G.rod([-5.75,0,z],[-5.75,1.15,z],.05,m('#8a5a34'));if(!op){let p=null;for(let i=0;i<=8;i++){const a=[-5.75,1.05-sin(i/8*PI)*.25,lp(-.5,1.4,i/8)];if(p)G.rod(p,a,.035,m(C.red));p=a}}at(-5.75,1.55,.5,()=>popIn(P(t,lt-.25,.4),()=>lb('NOT YET',[1.35,.42],'#d9695a','#ffffff',{es:.4})));
  at(3.0,3.55,.6,()=>popIn(P(t,wk+.1,.45),()=>lb('FIRST ACROSS',[2.5,.56],'#e7a93c','#2b1a05',{es:.45})));
  /* it is an old picture: a frame around it */const f=P(t,pi-.55,.6),k=camAt(t),z=5.2,hw=(k.E[2]-z)*Math.tan(k.f/2)*W/H,hh=(k.E[2]-z)*Math.tan(k.f/2),cx=lp(k.E[0],k.L[0],(k.E[2]-z)/k.E[2])-X.W,cy=lp(k.E[1],k.L[1],(k.E[2]-z)/k.E[2]);if(f>0&&WIDE){const q0=lp(1.25,.985,ss(f)),c=m('#a87532',{r:.35,k:.9,e:'#7a4d16',es:.3,ns:1});for(const s of[-1,1]){at(cx+s*hw*q0,cy,z,()=>G.box(.2,hh*2.2,.16,.05,c));at(cx,cy+s*hh*q0,z,()=>G.box(hw*2.2,.2,.16,.05,c))}}})}
const eng2=o=>man({i:0,co:'#c98a2c',sk:'#b97c52',hs:0,hair:'#2a1a10',sc:'#f1e4c9',pt:'#3a3040',cap:'#f0b83c',...o});

/* ---------- M: Parity's bridge: March, August, October ---------- */
function sceneM(t){const mr=q('march',64.3),bg=q('began',63.9),au=q('august',65.4),tm=q('team',66.1),ow=q('own',66.9),fi=q('first',67.3),oc=q('october',68.3),dr=q('doors',69.1),op=q('opened',69.4),me=q('members',69.8),rec=t>90,u1=rec?q('used',99.9):0,d2=rec?q('doors',102.3):0;
 at(X.M,0,0,()=>{river(0,8);const bd=rec?1:P(t,q('did',62.4)-.5,2.7);/* planks go down one by one */const n=22;const c=m('#2f97a6',{r:.35,k:.8});for(let i=0;i<n;i++){const x=-5.25+i*.5,p=rec?1:P(t,q('did',62.4)-.4+i*.095,.35);if(p>0)at(x,BY-.1+(1-bnc(p))*1.6,0,()=>G.box(.46,.16,2.2,.03,m(i%2?'#e7c98f':'#d8b678',{r:.8})))}
  const G1=ss(bd);for(const s of[-1,1]){for(const x of[-4.2,4.2])at(x,1.35+.95*1,s*1.2,()=>{G.s(1);G.box(.26,lp(.4,3.7,G1),.26,.05,c)});let p=null;for(let i=0;i<=20;i++){const x=lp(-4.2,4.2,i/20),y=BY+.55+(4.0-BY-.55)*(x/4.2)**2,a=[x,y,s*1.2];if(p&&i/20<=G1+.02){G.rod(p,a,.05,c);if(i%2)G.rod(a,[x,BY,s*1.2],.02,m('#e6eef0'))}p=a}}
  for(const s of[-1,1])at(s*7.0,BY/2-.02,0,()=>G.box(3.4,BY-.1,3.0,.08,m('#9fb0a8')));
  at(0,4.5,-.6,()=>popIn(rec?1:P(t,q('did',62.4)-.2,.5),()=>{mark(.42,1,{es:.35})}));
  /* the gate: PARITY's doors on the left bank */const o=rec?(t>d2-.3?ss(P(t,d2-.1,.5)):t>u1-2?0:0):ss(P(t,op-.35,.6));at(-5.6,BY,0,()=>{for(const s of[-1,1])at(0,1.2,s*1.25,()=>G.box(.24,2.4,.24,.04,m('#1b3a50')));at(0,2.45,0,()=>G.box(.3,.26,2.8,.05,m('#1b3a50')));for(const s of[-1,1])at(0,.95,s*1.15,()=>{G.ry(s*o*1.4);at(0,0,-s*.55,()=>{G.box(.1,1.8,1.06,.04,m('#e7a93c',{r:.45,k:.5}));at(.07,0,-s*.35,()=>G.ball(.06,m('#ffffff')))})})});
  /* the month */const mo=rec?null:t<au-.35?['MARCH','#d9695a',P(t,bg-.5,.45)]:t<oc-.35?['AUGUST','#c98a2c',P(t,au-.3,.45)]:['OCTOBER','#3f9fb6',P(t,oc-.3,.45)];if(mo)at(5.2,3.2,1.0,()=>{G.rod([0,-3.2,-.1],[0,-.6,-.1],.06,m('#c9d3d8'));month(mo[0],mo[2],{bg:mo[1]})});
  /* builders in March */if(!rec&&t<au+.2)for(let i=0;i<3;i++){const x=lp(-5.0,[-1.8,1.0,3.4][i],G1);at(x,BY,.75,()=>eng2({t:t+i,i:i+1,co:'#2f97a6',cap:'#f0b83c',face:'joy',aR:[.24,.45+.3*Math.abs(sin(t*7+i)),.38],hold:(a,b)=>at(b[0],b[1],b[2],()=>{G.rod([0,-.05,0],[0,.32,0],.025,m(C.wood));at(0,.34,0,()=>G.box(.12,.12,.26,.02,m('#8fa0aa',{r:.3,k:1})))})}),.3)}
  /* the team crosses first with its own money */const tA=rec?u1-1.0:tm-.55,ut=P(t,tA,rec?3.0:2.6);if((rec||t>au-.3))for(let i=0;i<4;i++){const x=lp(-4.7,3.6,ut)-(3-i)*-.0-i*.95+.9,X2=Math.max(-5.1,x),mv=ut>0&&ut<1;at(rec&&ut>=1?3.6-i*.95+.9:X2,BY,.15+(i%2)*.5,()=>man({t:t+i*.2,i:i+1,hs:i%4,co:'#2f97a6',sc:'#ffd27a',face:'joy',walk:mv?t*8.5+i:null,aL:[-.12,.58,.36],aR:[.12,.58,.36],hop:!mv&&t>fi?Math.max(0,sin(t*4+i))*.08:0,hold:()=>at(0,.6,.46,()=>{G.s(1.25);stackC(3,t);at(0,.17,0,()=>{G.rx(.2);coin(.17,{e:'#ffb83a',es:.3})})})}),mv?PI/2-.4:.15)}
  at(.2,3.35,1.2,()=>popIn((rec?P(t,q('own',101.2)-.6,.45):P(t,ow-.35,.45)*(1-P(t,oc-.4,.3)))*(rec?1-P(t,q('and',102.2)-.3,.3):1),()=>lb('THE TEAM’S OWN MONEY FIRST',[4.9,.58],'#e7a93c','#2b1a05',{es:.45})));
  /* then the members */const m0=rec?d2+.2:dr-.25;if(t>m0-2)for(let i=0;i<(rec?8:7);i++){const x=-7.4-i*.8+Math.max(0,t-m0)*3.3,sx=rec&&t>tEnd?x:x,X3=Math.min(x,(rec?1.8:2.6)-i*.95),mv=t>m0&&X3==x;if(X3>-9.5)at(X3,X3<-5.3||1?BY:0,-.45+(i%3)*.5,()=>man({t:t+i*.3,i:i,hs:i%4,co:['#d9695a','#e7a93c','#6f86b0','#8a5f86','#6f8f6a'][i%5],face:'joy',walk:mv?t*9+i:null,aR:i%2?[.34,.95+sin(t*8+i)*.05,.05]:null,hop:!mv&&t>m0?Math.max(0,sin(t*4.4+i*1.3))*.12:0}),mv?PI/2-.35:.2)}
  at(-3.6,4.35,1.6,()=>popIn(rec?P(t,q('open',102.7)-.3,.45):P(t,op-.15,.45),()=>lb(rec?'DOORS OPEN':'OPEN TO MEMBERS',[rec?2.6:3.2,.58],'#2fbf87','#06301f',{es:.45})))})}

/* ---------- T: running, while the team polishes ---------- */
const gear=(r,a,c)=>{G.save();G.rz(a);G.rx(PI/2);G.cyl(r,.3,m(c,{r:.35,k:.8}),.1,36);G.restore();for(let i=0;i<10;i++){const g=a+i/10*PI*2;at(cos(g)*r*1.08,sin(g)*r*1.08,0,()=>{G.rz(g);G.box(r*.3,r*.3,.26,.03,m(c,{r:.35,k:.8}))})}at(0,0,.17,()=>{G.save();G.rx(PI/2);G.cyl(r*.3,.1,m('#f1e4c9'),.1,20);G.restore()})};
function sceneT(t){const td=q('today',71.9),pl=q('prelaunch',73.7),ru=q('running',75.5),po=q('polishes',76.5),bo=q('back',77),on=q('onboarding',78),rp=q('reporting',79);
 at(X.T,0,0,()=>{at(0,.02,0,()=>G.box(15,.04,6.5,.02,m('#b3beb9')));at(0,2.0,-1.9,()=>{G.box(12.2,4.0,.7,.14,m('#1d4458',{r:.5,k:.4}));at(0,2.05,0,()=>G.box(12.6,.26,1.0,.08,m('#2f97a6')));
   const a=t*(.9);at(-4.7,.35,.55,()=>gear(.85,a,'#e7a93c'));at(-3.35,-.45,.55,()=>gear(.55,-a*1.55+.2,'#4fb4cc'));at(-5.75,-.9,.55,()=>gear(.45,-a*1.9,'#d9695a'));
   const r=P(t,ru-.25,.4);at(-4.4,1.55,.45,()=>{lb(r>0?'RUNNING':'STARTING',[2.3,.48],'#122c47',r>0?'#6ff0b4':'#8aa0b0',{es:.8});at(-1.4,0,0,()=>G.ball(.13,{c:'#2fbf87',e:r>0?'#3dffb0':'#33506a',es:1.4+.7*sin(t*8)}))});
   [['BACK OFFICE',bo],['ONBOARDING',on],['REPORTING',rp]].forEach(([s,k],i)=>{const p=P(t,q('team',76.2)-.9+i*.15,.45),g=P(t,k+.05,.6);at(-.75+i*2.55,1.22,.5,()=>popIn(p,()=>{lb(s,[2.35,1.25],g>.5?'#f4f7fb':'#9fb3bd',g>.5?'#0d2542':'#4b6474',{es:.15+.4*g,fs:.24});const u=P(t,k-.05,.7);if(u>0&&u<1)at(lp(-1.0,1.0,u),0,.1,()=>{G.rz(-.35);G.box(.2,1.15,.02,.0,{c:'#ffffff',e:[1,1,1],es:.8,a:.6,ns:1})});if(g>.6)at(.95,.52,.14,()=>tick(P(t,k+.5,.3),.17))}))})});
  /* three polishers */[bo,on,rp].forEach((k,i)=>{const p=P(t,q('team',76.2)-1.2+i*.12,.5),u=t>k-.5,g=t*9+i*2;at(-.75+i*2.55+(1-eo(p))*7,.0,-.55,()=>{if(p>0){at(0,.25,0,()=>G.box(.9,.5,.6,.05,m(C.wood)));at(0,.5,0,()=>man({t,i:i+1,hs:i%4,co:'#2f97a6',sc:'#ffd27a',aR:u&&t<k+1?[.28+.14*sin(g),.82+.1*cos(g),.3]:[.2,.6,.3],hold:(a,b)=>at(b[0],b[1],b[2]+.05,()=>G.box(.2,.2,.06,.05,m('#ffd27a')))}),PI)}})});
  at(1.8,4.55,-1.3,()=>popIn(P(t,pl-.3,.45),()=>lb('PRE-LAUNCH',[3.4,.7],'#e7a93c','#2b1a05',{es:.5})));
  at(-4.6,0,1.1,()=>eng2({t,cap:null,hs:3,i:1,co:'#c98a2c',face:'joy',aR:[.4,.85,-.1],head:[-.2+PI*0,-.1]}),.2)})}

/* ---------- S: a small step today; a bigger one is expected (heights to scale: 1, 5, 10) ---------- */
function sceneS(t){const st=q('start',81.2),th=q('thousand',82),ex=q('expects',83.7),rs=q('rise',84.8),fv=q('five',85.9),tn=q('ten',86.5),u=.3;
 at(X.S,0,0,()=>{strip(0,4.2,2.4);const stp=(x,h,c,s,p,wd,sc='#2b1a05')=>popIn(p>0?1:0,()=>{at(x,h*eo(p)/2,0,()=>G.box(wd,Math.max(.02,h*eo(p)),2.2,.05,m(c,{r:.6})));at(x,Math.max(.62,h*eo(p)*.62),1.18,()=>popIn(P(p,.5,.5),()=>lb(s,[2.1,.62],'#e7a93c',sc,{es:.45})))});
  at(-2.6,u/2,0,()=>G.box(2.5,u,2.2,.05,m('#2fbf87',{r:.6})));at(-2.6,.0,1.65,()=>popIn(P(t,th-.45,.45),()=>at(0,.36,0,()=>{G.s(1+.08*pu(t,th+.1,.5));lb('$1,000',[1.9,.62],'#e7a93c','#2b1a05',{es:.5})})));at(-2.6,3.0,-.5,()=>popIn(P(t,q('today',80.2)-.2,.45),()=>lb('TODAY',[1.9,.6],'#2fbf87','#06301f',{es:.45})));
  /* someone steps up, easily */const g=P(t,st-.7,1.3),x=lp(-5.2,-2.6,ss(cl(g*1.05))),y=x>-4.0?u*ss(cl((x+4.05)/.35)):0;at(x,y,.1,()=>man({...GIRL,t,walk:g>0&&g<.95?t*9:null,face:'joy',aL:t>th?[-.36,.95+sin(t*7)*.04,.05]:null,aR:t>th?[.36,.95+sin(t*7)*.04,.05]:null,hop:pu(t,th+.1,.5)*.25,head:[t>rs?.7:0,t>rs?-.2:0]}),g>0&&g<.95?PI/2-.3:.1);
  stp(1.5,u*5,'#4fb4cc','$5,000',P(t,fv-.35,.6),2.5);stp(4.5,u*10,'#3f86a0','$10,000',P(t,tn-.35,.7),2.5);
  at(3.0,4.0,-.3,()=>popIn(P(t,ex-.2,.45),()=>lb('EXPECTED LATER',[3.4,.6],'#f4f7fb','#0d2542',{es:.4})));const a=P(t,rs-.3,.5);at(.0,2.2+sin(t*4)*.08,.2,()=>popIn(a*(1-P(t,fv+.4,.3)*0),()=>{const q0=m('#e7a93c',{e:'#ffbf4a',es:.6});G.rz(-.75);G.rod([0,-.5,0],[0,.35,0],.09,q0);at(0,.35,0,()=>G.lathe('arw',[[0,.5],[.34,0],[0,0]],q0,20))}))})}

/* ---------- C: Panama; L: the launch ---------- */
function sceneC(t){const sm=q('summit',89.1),pn=q('panama',89.6),ja=q('january',90.7),ql=q('qualifying',91.5);
 at(X.C,0,0,()=>{strip(0,4.6,2.6);at(0,.03,-9,()=>{G.rx(-PI/2);G.quad(60,9,{c:'#3d9fbe',r:.12,k:1.2})});/* the city over the water */for(let i=0;i<15;i++){const h=2.6+rnd(i+3)*4.6;at(-11+i*1.55,h/2,-13.5-rnd(i)*2,()=>{G.box(1.15,h,1.1,.06,m(['#dbe6e8','#9fc3cd','#c9d8da','#7fb0bf'][i%4],{r:.3,k:.8}));for(let k=1;k<h/.55;k++)at(0,-h/2+k*.55,.56,()=>G.box(.95,.1,.01,0,m('#5f94a8',{e:'#ffe6b0',es:(i*7+k*3)%5==0?.8:.0})))})}
  for(const[x,z]of[[-6.6,-1.5],[-5.2,-3.4],[6.4,-1.8],[5.1,-3.6]])at(x,0,z,()=>{G.s(1.25);palm(t,x)});
  at(0,0,-.8,()=>{for(const s of[-1,1])G.rod([s*3.1,0,-.1],[s*3.1,3.6,-.1],.1,m('#e9eef0'));at(0,3.75,0,()=>popIn(P(t,q('leaders',88.7)-.3,.45),()=>lb('LEADERS SUMMIT',[6.4,.95],'#1f7a5c','#ffffff',{es:.4})));at(-1.35,2.86,0,()=>popIn(P(t,pn-.2,.45),()=>lb('PANAMA CITY',[3.2,.68],'#3f9fb6','#ffffff',{es:.4})));at(1.95,2.86,0,()=>popIn(P(t,ja-.2,.45),()=>lb('JANUARY',[2.4,.68],'#d9695a','#ffffff',{es:.4})))});
  at(0,2.2,-.6,()=>popIn(P(t,ql-.25,.4),()=>lb('FOR QUALIFYING MEMBERS',[4.2,.52],'#e7a93c','#2b1a05',{es:.45})));
  for(let i=0;i<8;i++){const p=P(t,sm-1.0+i*.12,1.1),s=i%2?1:-1;at(lp(s*9,(i-3.5)*1.05,ss(p)),0,1.1+(i%2)*.7,()=>man({t:t+i*.3,i:i,hs:i%4,co:['#2f97a6','#c98a2c','#a8574a','#5a6f9a'][i%4],face:'joy',walk:p<1?t*9+i:null,aR:p>=1&&i%2?[.34,.95+sin(t*7+i)*.05,.05]:null,hop:p>=1?Math.max(0,sin(t*4+i))*.12:0,hold:i%3==0?((a,b)=>at(a[0]-.05,a[1]-.18,a[2],()=>G.box(.16,.42,.5,.05,m('#8a5a34')))):null}),p<1?-s*PI/2:.0)}})}
function sceneL(t){const of=q('official',93.1),ln=q('launch',93.4),ex=q('expected',93.9),fb=q('february',94.9);
 at(X.L,0,0,()=>{strip(0,4.6,2.6);at(0,0,-1,()=>{for(const s of[-1,1])at(s*4.0,2.2,0,()=>{G.box(.6,4.4,.6,.1,m('#1f5f73'));for(let i=0;i<7;i++)at(0,-1.9+i*.64,.0,()=>G.ball(.42,m(['#e7a93c','#4fb4cc','#f1e4c9'][(i+(s>0?1:0))%3],{r:.35,k:.8})))});for(let i=0;i<=16;i++){const a=PI*i/16;at(cos(a)*4.0,4.4+sin(a)*.9,0,()=>G.ball(.42,m(['#e7a93c','#4fb4cc','#f1e4c9'][i%3],{r:.35,k:.8})))}
   at(0,4.05,.4,()=>popIn(P(t,of-.25,.45),()=>lb('OFFICIAL LAUNCH',[5.6,.9],'#1f7a5c','#ffffff',{es:.45})));at(0,3.0,.4,()=>popIn(P(t,fb-.55,.45),()=>lb('MID FEBRUARY',[3.9,.72],'#3f9fb6','#ffffff',{es:.45})));at(0,2.32,.4,()=>popIn(P(t,ex-.2,.45),()=>lb('EXPECTED',[1.9,.44],'#e7a93c','#2b1a05',{es:.45})))});
  let p=null;for(let i=0;i<=12;i++){const a=[lp(-4,4,i/12),1.0-sin(i/12*PI)*.25,-.6];if(p)G.rod(p,a,.05,m('#d9695a',{e:'#d9695a',es:.3}));p=a}at(0,.78,-.5,()=>{for(const s of[-1,1])at(s*.22,0,0,()=>G.ball(.2,m('#d9695a'),.7,.5));G.ball(.1,m('#b84c3e'))});
  for(let i=0;i<9;i++)at((i-4)*1.15,0,1.4+(i%2)*.7,()=>man({t:t+i*.3,i:i,hs:i%4,co:['#2f97a6','#c98a2c','#a8574a','#5a6f9a','#6f8f6a'][i%5],aR:i%2?[.34,.95+sin(t*7+i)*.05,-.05]:null,aL:i%2?null:[-.34,.95+sin(t*7+i)*.05,-.05],hop:Math.max(0,sin(t*4.4+i*1.7))*.12}),PI+(4-i)*.05);
  for(const s of[-1,1])for(let k=0;k<4;k++){const y=2.6+k*.5;at(s*(5.6+rnd(k)*.9),y+sin(t*1.5+k)*.1,-1.5,()=>{G.ball(.34,m(CARC[k],{r:.25,k:1}),1.15);G.rod([0,-.38,0],[0,-1.6,0],.01,m('#f1e4c9',{ns:1}))})}})}

const ENV={sun:[.55,.85,.7],sunC:'#ffe9c6',si:1.75,sky:'#8fbdd4',gnd:'#5a7458',ai:.78,fogC:'#9cc4cf',fog:[24,.02],rim:'#bfe0ea',sa:'#0a2f52',sb:'#2f7ba6',sc0:'#d6e3d8',stars:0,th:1.4,bloom:.45,vig:.3,sz:15,dof:1};
function world(t){const{E,L,f}=camAt(t),cx=L[0],e={...ENV};G.begin();G.cam(E,L,f);
 land(cx,t,{nt:near(cx,X.R,24)||near(cx,X.C,20)||near(cx,X.D-14,14)});
 if(near(cx,X.R,24))sceneR(t);if(near(cx,X.V,22))sceneV(t);if(near(cx,X.B,22))sceneB(t);if(cx>X.D-30&&cx<X.D+22)sceneD(t);if(near(cx,X.P,22))sceneP(t);if(near(cx,X.J,22))sceneJ(t);if(near(cx,X.W,22))sceneW(t);if(near(cx,X.M,22))sceneM(t);if(near(cx,X.T,21))sceneT(t);if(near(cx,X.S,21))sceneS(t);if(near(cx,X.C,22))sceneC(t);if(near(cx,X.L,22))sceneL(t);
 if(near(cx,X.R,10)){e.sz=17;e.foc=16;e.sc=[0,1,-2]}if(near(cx,X.D-14,8))e.dof=.4;
 if(near(cx,X.W,9)){e.sunC='#ffd9a0';e.si=1.6;e.sa='#3a2c22';e.sb='#8a6a48';e.sc0='#ecd3a4';e.sky='#c9ab80';e.fogC='#c9ab80'}
 if(t>tEnd-.2){const p=ss(P(t,tEnd-.15,.6));e.expo=lp(1,.27,p);e.dof=p;e.foc=lp(26,7,p)}
 G.end(e)}
