/* How Does The Compensation Plan Work?: one voice teaches ten, and a choir grows. */
'use strict';
const X={A:0,B:90,C:130,D:170,E:210,I:252,J:290,K:330,L:372,M:410};
const tEnd=(VAR=='site'?q('tap',123.5):q('see',123.5))-.12;
/* ---------- the camera ---------- */

shot(-1,q('teaches',4.5)-.3,[-.7,2.0,10.6],[0,1.75,2.6],[-.3,2.0,9.6],[0,1.75,2.6]);
shot(q('teaches',4.5)+.5,q('each',6.6)-.1,[-.3,2.7,14.4],[0,2.5,1],[.1,2.8,14.0],[0,2.5,1]);
shot(q('each',6.6)+.9,q('the',12)-.1,[.2,4.7,20.6],[0,3.9,-1],[-.5,4.6,19.8],[0,3.9,-1]);
shot(q('the',12)+.8,q('first',15.3)-.4,[-.9,3.4,16.4],[0,3.1,0],[-1.2,3.3,15.8],[0,3.1,0]);
shot(q('first',15.3)+.4,q('the',23)-.4,[X.B-.7,2.5,13.6],[X.B,2.7,0],[X.B+.4,2.4,12.8],[X.B,2.7,0]);
shot(q('the',23)+.4,q('nine',34.8)-.4,[X.C-.9,2.9,16.4],[X.C-.3,3.4,0],[X.C+.2,2.8,15.4],[X.C-.3,3.4,0]);
shot(q('nine',34.8)+.4,q('now',40.6)-.4,[X.D-.5,2.4,12.2],[X.D,2.75,0],[X.D+.3,2.3,11.6],[X.D,2.75,0]);
shot(q('now',40.6)+.4,q('level',48.8)-.4,[X.E-.7,2.4,13.0],[X.E,2.75,0],[X.E+.3,2.3,12.2],[X.E,2.75,0]);
shot(q('level',48.8)+.4,q('level',55.9)-.3,[-.6,2.8,14.4],[0,2.75,1],[.3,2.7,13.8],[0,2.75,1]);
shot(q('level',55.9)+.7,q('level',63.9)-.3,[.7,5.2,22.4],[0,4.4,-1],[-.4,5.0,21.4],[0,4.4,-1]);
shot(q('level',63.9)+1.0,q('did',73)-.4,[-1.6,11.7,42],[0,9.1,-6],[1.2,11.4,40.5],[0,9.1,-6]);
shot(q('did',73)+.4,q('add',79.1)-.4,[X.I-.7,2.6,14.0],[X.I,3.1,0],[X.I+.3,2.5,13.2],[X.I,3.1,0]);
shot(q('add',79.1)+.4,q('real',85.9)-.4,[X.J-.5,2.6,13.6],[X.J,3.15,0],[X.J+.4,2.5,13.0],[X.J,3.15,0]);
shot(q('real',85.9)+.4,q('so',93.9)-.4,[X.K-.7,2.5,13.4],[X.K,2.8,0],[X.K+.4,2.4,12.6],[X.K,2.8,0]);
shot(q('so',93.9)+.4,q('one',102.2)-.4,[X.L-.4,2.3,11.8],[X.L,2.55,0],[X.L+.3,2.2,11.2],[X.L,2.55,0]);
shot(q('one',102.2)+.4,q('so',110.2)-.4,[X.M-.6,2.5,14.0],[X.M,2.75,0],[X.M+.3,2.4,13.2],[X.M,2.75,0]);
shot(q('so',110.2)+.4,q('it',120.7)-.3,[1.8,11.7,42],[0,9.1,-6],[-.8,11.3,40],[0,9.1,-6]);
shot(q('it',120.7)+.8,tEnd+.3,[-.3,3.2,16.2],[0,3.0,0],[0,3.1,15.8],[0,3.0,0]);
shot(tEnd+1.6,TT+1,[0,6.6,25],[0,5.4,-2],[0,7.2,27],[0,5.6,-2]);

/* ---------- the choir: 1, 10, 100, 1,000 ---------- */
const L1=['#2f97a6','#3aa6b4','#26808f'],L2=['#e2a63a','#d59a2f','#efb850'],L3=['#d9695a','#c95b4d','#e57d6c'];
const cur=x=>x*x*.012,face=x=>-x*.022;
const P1=[...Array(10)].map((_,i)=>({x:(i-4.5)*.98,i}));
const P2=[...Array(10)].map((_,b)=>[...Array(10)].map((_,n)=>{const c=Math.floor(n/4),r=n%4,k=b*10+n,col=k%25,row=Math.floor(k/25);return{x:(col-12)*.78+(row%2)*.3,row,i:k*5+row}}));
const P2f=P2.flat().map(p=>({...p,y:.62+p.row*.46,z:-1.5-p.row*.98+cur(p.x),s:1,ry:face(p.x)}));
const P3=[...Array(20)].map((_,r)=>[...Array(50)].map((_,c)=>{const x=(c-24.5)*.82+(r%2)*.3;return{x,y:2.75+r*.5,z:-6.2-r*.96+cur(x),s:1,ry:face(x),i:c*3+r*7+Math.floor(rnd(c+r*50)*9)}}));
const stairs=(k,n,y0,dy,z0,dz,hw)=>G.mesh('st'+k,()=>{const b=mb(),N=Math.ceil(hw/2.2);for(let r=0;r<n;r++)for(let s=-N;s<N;s++){const x=(s+.5)*hw/N,y=y0+r*dy;addB(b,hw/N+.06,y,dz+.04,x,y/2,z0-r*dz+cur(x),-Math.atan(.024*x))}return mr(b)},m('#7d5238',{r:.8,k:.15}));
const flr7=()=>T('f7',512,512,(x,a)=>{x.fillStyle='#8a5c3c';x.fillRect(0,0,a,a);for(let i=0;i<8;i++){x.fillStyle=['#96673f','#8a5a38','#9c6d46','#855638'][i%4];x.fillRect(0,i*64+2,a,61)}});
const wood=(cx,R=24,z1=14)=>{for(let i=Math.floor((cx-R)/4);i<=Math.ceil((cx+R)/4);i++)for(let z=-3;z<z1;z+=4)at(i*4,0,z,()=>{G.rx(-PI/2);G.quad(4.01,4.01,{tx:flr7(),r:.4,k:.6})})};
const sing=(t,i)=>sin(t*5.2+i*2.1)>-.1?'wow':'joy';
const lead=(t,o={})=>man({...HERO,co:'#f4f7fb',sc:'#d9695a',t,...o});
const beat=(t,k=0)=>Math.abs(sin(t*2.6+k*.4))*.05;
/* n1,n2,n3: how much of each level is there (0..1) */
function choir(t,n1,n2,n3,o={}){wood(0,o.w||32,18);
 stairs('1',1,.2,0,.35,1.3,6.2);if(n2>0||o.st)stairs('2',4,.62,.46,-1.5,.98,11.4);if(n3>0)stairs('3',20,2.75,.5,-6.2,.96,24);
 P1.forEach((p,i)=>{const a=cl(n1*1.9-i*.09-0),e=eo(a);if(a<=0)return;const wk=a<1&&!o.pop,sd=p.x<0?-1:1;at(lp(sd*13,p.x,wk?ss(a):1),wk?(a>.9?.2*(a-.9)*10:0):.2+beat(t,i),.35+cur(p.x),()=>{const f=()=>man({t:t+i,i:i+1,hs:i%4,co:L1[i%3],face:a<1?'joy':sing(t,i),walk:wk?t*11+i:null,aL:wk?null:[-.13,.42,.36],aR:wk?null:[.13,.42,.36],hold:wk?null:(l,r)=>at(0,l[1]+.05,l[2]+.02,()=>{G.rx(-.5);G.box(.36,.27,.03,.01,m('#f7f1e2',{e:[1,1,1],es:.12}))})});f()},wk?-sd*PI/2:0)});
 if(n2>0)for(let b=0;b<10;b++){const a=cl(n2*2.2-Math.abs(b-4.5)*.22);if(a<=0)continue;const e=bk(a);at(0,beat(t,b+3)-(1-Math.min(1,e))*1.6,0,()=>folk('2'+b,P2f.filter((_,k)=>Math.floor((k%25)/2.5)==b),L2,1))}
 if(n3>0)P3.forEach((R,r)=>{const a=cl(n3*2.6-r*.08);if(a<=0)return;at(0,beat(t,r*.8)-(1-Math.min(1,bk(a)))*1.5,0,()=>folk('3'+r,R,L3,0))});
 /* lanterns on strings */for(let s=0;s<2;s++)for(let i=0;i<=12;i++){const u=i/12*2-1,x=u*(n3>0?26:15),y=(n3>0?21:9.2)-(1-u*u)*(n3>0?2.6:1.5)+s*(n3>0?2.4:1.4),z=n3>0?-26:-7;at(x,y,z,()=>G.ball(n3>0?.24:.13,{c:'#fff3d6',e:'#ffd27a',es:1.6,ns:1}))}}
const notes=(t,n,o)=>{for(let i=0;i<n;i++){const u=(t*.32+rnd(i+(o.k||0)))%1,x=(o.x||0)+(rnd(i+9)-.5)*o.w+sin(t*1.4+i)*.25,y=o.y+u*o.h;at(x,y,(o.z||0)+rnd(i+4)*.6,()=>{G.rz(sin(t*2+i)*.25);note([C.gold,'#4fb4cc','#2fbf87','#e98a78'][i%4].length==7?[C.gold,'#4fb4cc','#2fbf87','#e98a78'][i%4]:'#ffd27a',(o.s||1)*Math.min(1,sin(u*PI)*2.2))})}};
/* a row of chips over the choir */
const chips=(t,y,z,s,a)=>{const wd=a.reduce((p,c)=>p+c[1],0)+(a.length-1)*.45;let x=-wd/2;a.forEach(([tx,w0,c,f,t0])=>{const X0=x+w0/2;x+=w0+.45;at(X0*s,y,z,()=>{G.s(s);popIn(P(t,t0-.22,.42),()=>{G.s(1+.06*pu(t,t0+.05,.5));lb(tx,[w0,.78],c,f,{es:.5})})})})};
G.lbns=1;   // hanging signs throw no shadow on the curtain: it read as a dark shape behind the people
const curtain=(cx)=>{at(cx,0,-4.6,()=>{G.mesh('cur',()=>{const b=mb();for(let i=0;i<64;i++)addL(b,[[.36,0],[.33,9]],8,(i-31.5)*.52,0,(i%2)*.16,1);return mr(b)},m('#1f5f73',{r:.75,k:.25}))});wood(cx,20,14)};

/* ---------- A: one voice, ten, a hundred ---------- */
function sceneA(t){const nc=q('nice',2.6),te=q('teaches',4.5),tn=q('ten',5.5),ea=q('each',6.6),mr0=q('ten',8),bg=q('big',9.2),rm=q('remember',10.7),pl=q('plan',13.8);
 choir(t,P(t,te-.2,1.9),P(t,mr0-.75,1.5),0,{st:1});
 at(0,0,2.9,()=>lead(t,{face:sing(t,0),aR:t>te-.3?[.4,.8+sin(t*5.2)*.08,.1]:[.4,.5+sin(t*2.6)*.05,.26],aL:t>te-.3?[-.4,.8-sin(t*5.2)*.08,.1]:[-.4,.5-sin(t*2.6)*.05,.26],head:[sin(t*1.3)*.15,-.12]}));
 notes(t,t<te?4:7,{w:t<te?1.6:8,y:2.0,h:1.7,z:2.6,s:.8});
 at(-1.9,2.0,2.2,()=>popIn(P(t,nc-.6,.4)*(1-P(t,te-.4,.3)),()=>lb('1 VOICE',[1.9,.58],'#f4f7fb','#0d2542',{es:.5})));
 at(0,3.55,1.0,()=>popIn(P(t,tn-.2,.4)*(1-P(t,ea-.1,.3)),()=>lb('10 VOICES',[2.7,.68],L1[0],'#ffffff',{es:.4})));
 at(-4.6,5.7,-2.5,()=>popIn(P(t,mr0-.1,.4)*(1-P(t,q('the',12)-.2,.3)),()=>lb('10 MORE EACH',[4.2,.86],L2[0],'#2b1a05',{es:.5})));
 at(2.6,5.8,-2.5,()=>popIn(P(t,bg-.3,.5)*(1-P(t,q('the',12)-.1,.3)),()=>{G.s(1+.05*sin(t*4));lb('HOW BIG?',[3.6,1.0],'#f4f7fb','#0d2542',{es:.55})}));
 at(0,4.15,1.4,()=>popIn(P(t,pl-.5,.45),()=>{lb('PARITY’S PLAN',[4.4,.82],'#1f5f73','#ffffff',{es:.5});at(-2.55,0,.1,()=>{G.ry(sin(t)*.2);mark(.3,1,{es:.4})})}))}

/* ---------- B: optional ---------- */
function sceneB(t){const op=q('optional',16.6),us=q('use',17.7),nv=q('never',18.6),en=q('enjoy',21),br=q('bringing',21.3);
 at(X.B,0,0,()=>{curtain(0);/* singing alone, at home on a rug, and that is fine */at(-3.4,0,.2,()=>{G.cyl(2.3,.06,m('#d9695a',{r:.9}),.1,40);at(0,.045,0,()=>G.cyl(1.9,.06,m('#efe0c0',{r:.9}),.1,40));at(1.35,0,-.6,()=>{G.cyl(.28,.08,m('#22364f'));G.rod([0,0,0],[0,2.1,0],.035,m('#22364f'));at(0,2.2,0,()=>G.lathe('lsh',[[.42,-.2],[.24,.24]],m('#ffe2a8',{e:'#ffd27a',es:.9}),24))});at(-.1,.06,.3,()=>lead(t,{i:0,face:sing(t,1),head:[sin(t*1.2)*.15,-.1],aR:[.16,.38,.36],aL:[-.36,.55,.24],hold:(a,b)=>at(0,.32,.3,()=>{G.rz(.35);G.ball(.24,m('#c9843c',{r:.35,k:.8}),1,.35);at(.24,0,0,()=>G.ball(.18,m('#c9843c',{r:.35,k:.8}),1,.4));G.rod([-.2,0,.02],[-.85,0,.02],.035,m('#5a3a22'));G.ball(.06,m('#3a2414'))})}));notes(t,3,{w:1.2,y:1.9,h:1.3,s:.7});at(0,3.55,0,()=>popIn(P(t,us-.35,.45),()=>lb('JUST YOU ✔',[2.9,.72],'#2fbf87','#06301f',{es:.5})))});
  /* bringing others along */const p=P(t,q('this',20.1)-.2,.5);at(2.7,0,.2,()=>{at(-1.0,0,.6,()=>man({...GIRL,t,face:'joy',aR:p>0?[.42,.8+sin(t*6)*.08,.1]:null,head:[p>0?.5:-.3,-.05]}));for(let i=0;i<4;i++){const g=P(t,en-.6+i*.18,1.1);if(g<=0)continue;at(lp(6+i,.1+i*.72,ss(g)),0,.3+(i%2)*.5,()=>man({t:t+i,i:i+2,hs:i%4,face:'joy',walk:g<1?t*11+i:null,aL:g>=1?[-.34,.95+sin(t*7+i)*.05,.05]:null,aR:g>=1&&i%2?[.34,.95+sin(t*7+i)*.05,.05]:null}),g<1?-PI/2:0)}at(.5,3.55,0,()=>popIn(P(t,br-.2,.45),()=>lb('BRING OTHERS ✔',[3.9,.72],'#e7a93c','#2b1a05',{es:.5})))});
  at(.2,4.1,-.6,()=>popIn(P(t,op-.35,.45),()=>lb('OPTIONAL',[3.3,.72],'#f4f7fb','#0d2542',{es:.5})))})}

/* ---------- C: three levels ---------- */
const LV7=[['LEVEL 1','9%',L1,3],['LEVEL 2','4%',L2,6],['LEVEL 3','2%',L3,11]];
function sceneC(t){const a=[q('level',24.7),q('level',28.1),q('level',31.4)],b=[q('invite',26),q('invite',29.4),q('after',32.5)],pc=[q('nine',26.8),q('four',30.1),q('two',33.4)];
 at(X.C,0,0,()=>{curtain(0);
  at(-5.7,0,1.4,()=>{lead(t,{face:'joy',aR:[.38,.8,.15],head:[.5,-.12]});at(0,2.15,0,()=>lb('YOU',[1.0,.42],'#f4f7fb','#0d2542',{es:.5}))});
  LV7.forEach(([s,pt,c,n],i)=>{const y=[0,1.35,2.7][i],z=[1.0,-.5,-2.0][i],p=P(t,q('three',23.4)-.25+i*.14,.45);at(.55,0,z,()=>{at(0,y/2+.17,0,()=>G.box(10.2,y+.34,1.5,.06,m('#7d5238',{r:.8})));at(0,y+.17,.76,()=>G.box(10.2,.3,.03,.02,m(c[0],{e:c[0],es:t>a[i]-.2?.5:.05})));
    for(let k=0;k<n;k++){const u=P(t,b[i]-.55+k*.05,.4);if(u>0)at(-2.2+k*(n>9?.49:n>5?.95:1.9),y+.34+beat(t,k),-.05+(k%2)*.12,()=>popIn(u,()=>{G.s(.86);man({t:t+k,i:k+i*3,hs:(k+i)%4,co:c[k%3],face:sing(t,k),aL:[-.13,.42,.36],aR:[.13,.42,.36],hold:(l,r)=>at(0,l[1]+.05,l[2]+.02,()=>{G.rx(-.5);G.box(.36,.27,.03,.01,m('#f7f1e2',{e:[1,1,1],es:.12}))})})}))}
    at(-3.85,y+.62,.6,()=>popIn(p,()=>lb(s,[2.1,.56],c[0],i==1?'#2b1a05':'#ffffff',{es:.5,d:.06})));
    at(4.1,y+.95,.35,()=>popIn(P(t,pc[i]-.2,.42),()=>{G.s(1+.08*pu(t,pc[i],.5));lb(pt,[1.75,1.05],c[0],i==1?'#2b1a05':'#ffffff',{es:.55})}))})})})}

/* ---------- D: of what they earn, never of the deposit ---------- */
function sceneD(t){const wh=q('what',35.4),tm=q("team's",36.6),er=q('earn',37.3),nv=q('never',38.6),dp=q('deposits',39.2);
 at(X.D,0,0,()=>{curtain(0);for(const x of[-2.9,2.5])at(x,0,-.2,()=>{at(0,.45,0,()=>G.box(3.7,.9,1.7,.08,m('#7d5238')));at(0,.93,0,()=>G.box(3.9,.08,1.9,.03,m('#e9dcc0')))});
  /* the deposit, under glass */at(-2.9,.97,-.2,()=>{for(let i=0;i<5;i++)for(let k=0;k<6-Math.abs(i-2);k++)at((i-2)*.45,.05+k*.075,(i%2)*.2-.1,()=>{G.save();G.rx(-PI/2);coin(.2,{tx:0});G.restore()});G.lathe('dome',[[1.42,0],[1.42,.7],[1.2,1.25],[.7,1.6],[0,1.72]],{c:'#d9f2f8',r:.04,k:2.4,a:.2,ns:1},40);at(0,1.78,0,()=>G.ball(.09,m('#d9e2e6',{r:.2,k:1.2})));at(0,-.42,1.02,()=>lb('THEIR DEPOSIT',[3.0,.52],'#f4f7fb','#0d2542',{es:.4,d:.06}))});
  at(-2.9,3.4,.2,()=>popIn(P(t,nv-.2,.45),()=>lb('NEVER TOUCHED',[3.2,.66],'#d9524a','#ffffff',{es:.5})));
  /* what the day earned: a slice of it */at(2.5,.97,-.2,()=>{at(0,-.42,1.02,()=>lb('EARNED THAT DAY',[3.2,.52],'#ffd27a','#2b1a05',{es:.45,d:.06}));const k=P(t,tm-.3,.5);popIn(k,()=>at(0,1.3,.2,()=>{const sl=ss(P(t,er-.15,.6));for(const[f0,f1,c,o]of[[.09,1,'#e7a93c',0],[0,.09,'#2fbf87',sl]]){const am=(f0+f1)/2*PI*2,ox=sin(am)*.32*o,oy=cos(am)*.32*o;at(ox,oy,o*.12,()=>G.mesh('pie'+f0,()=>{const b=mb(),n=Math.max(3,Math.round((f1-f0)*48)),R=1.05;for(const g of[1,-1]){const o0=b.P.length/3;b.P.push(0,0,g*.12);b.N.push(0,0,g);b.T.push(0,0);for(let i=0;i<=n;i++){const a=lp(f0,f1,i/n)*PI*2;b.P.push(sin(a)*R,cos(a)*R,g*.12);b.N.push(0,0,g);b.T.push(0,0);if(i)b.I.push(o0,o0+i,o0+i+1)}}const E=[];for(let i=0;i<=n;i++){const a=lp(f0,f1,i/n)*PI*2;E.push([sin(a)*R,cos(a)*R,sin(a),cos(a)])}for(let i=0;i<n;i++){const o0=b.P.length/3;for(const e of[E[i],E[i+1]])for(const g of[1,-1]){b.P.push(e[0],e[1],g*.12);b.N.push(e[2],e[3],0);b.T.push(0,0)}b.I.push(o0,o0+1,o0+2,o0+1,o0+3,o0+2)}for(const e of[E[0],E[n]]){const o0=b.P.length/3;for(const p of[[0,0],e])for(const g of[1,-1]){b.P.push(p[0],p[1],g*.12);b.N.push(e[3],-e[2],0);b.T.push(0,0)}b.I.push(o0,o0+1,o0+2,o0+1,o0+3,o0+2)}return mr(b)},m(c,{e:c,es:o?.5:.2,r:.4,k:.7})))}}))});
  at(3.55,3.45,.3,()=>popIn(P(t,er+.05,.45),()=>lb('9% OF THIS',[2.6,.66],'#2fbf87','#06301f',{es:.5})));
  at(-.2,0,1.1,()=>lead(t,{face:'joy',head:[t<nv-.2?.5:-.5,-.1],aR:t>wh-.3&&t<nv-.2?[.38,.75,.2]:null,aL:t>nv-.2?[-.38,.75,.2]:null}))})}

/* ---------- E: one simple number ---------- */
function sceneE(t){const nb=q('numbers',41.4),ex=q('example',42.9),ev=q('every',45.2),hd=q('hundred',47.1);
 at(X.E,0,0,()=>{curtain(0);at(0,4.25,-.6,()=>popIn(P(t,ex-.4,.45),()=>lb('ONLY AN EXAMPLE',[5.0,.8],'#ffd27a','#2b1a05',{es:.5})));
  at(-5.5,0,1.5,()=>lead(t,{face:'joy',aR:[.38,.78,.18],head:[.5,-.08]}));
  for(let i=0;i<7;i++){const c=[L1,L2,L3][i%3];at(-3.75+i*1.36,.0+beat(t,i),.3+(i%2)*.35,()=>{man({t:t+i,i:i+1,hs:i%4,co:c[0],face:'joy',aR:t>hd-.35?[.38,.95,.12]:null,aL:t>hd-.35?[-.38,.95,.12]:null,head:[0,-.08]});at(0,2.1,.12,()=>popIn(P(t,ev-.15+i*.1+(hd-ev)*.55,.4),()=>{G.s(1+.08*pu(t,hd+.1,.5));lb('$100',[1.24,.62],'#2fbf87','#06301f',{es:.5,d:.08})}))})}})}

/* ---------- F, G, H: level one, two, three ---------- */
function sceneF(t){const h=t>q('level',55.9)-.4,k=t>q('level',63.9)-.4,te=[q('teach',49.8),q('teaches',57.6),q('teaches',65.9)];
 choir(t,h?1:P(t,te[0]-.35,1.5),k?1:P(t,te[1]-.2,1.4),P(t,te[2]-.4,1.7),{pop:h,st:h,w:k?44:32});
 at(0,0,2.9,()=>lead(t,{face:sing(t,0),aR:[.4,.8+sin(t*5.2)*.1,.1],aL:[-.4,.8-sin(t*5.2)*.1,.1],head:[0,-.12]}));
 if(!h){chips(t,3.6,.8,1,[['10 PEOPLE',2.9,L1[0],'#ffffff',q('ten',50.1)],['$1,000 DAY',3.3,'#f4f7fb','#0d2542',q('thousand',51.9)],['9% = $90',3.0,'#2fbf87','#06301f',q('ninety',54.3)]]);notes(t,6,{w:9,y:2.1,h:1.2,z:2,s:.7})}
 else if(!k){chips(t,6.35,-3,1.42,[['100 PEOPLE',3.2,L2[0],'#2b1a05',q('hundred',59)],['$10,000 DAY',3.5,'#f4f7fb','#0d2542',q('thousand',60.4)],['4% = $400',3.2,'#2fbf87','#06301f',q('four',62.6)]]);notes(t,9,{w:17,y:4.4,h:1.6,z:-1,s:1.0})}
 else chips(t,15.9,-21,2.7,[['1,000 PEOPLE',3.5,L3[0],'#ffffff',q('thousand',67.2)],['$100,000 DAY',3.8,'#f4f7fb','#0d2542',q('hundred',68.7)],['2% = $2,000',3.6,'#2fbf87','#06301f',q('two',71.4)]])}

/* ---------- I: the smallest percentage, the biggest number ---------- */
function sceneI(t){const sm=q('smallest',74.1),bg=q('biggest',75.3),mo=q('most',77);const D=[['9%','$90',L1,.16,1],['4%','$400',L2,.7,5],['2%','$2,000',L3,3.0,24]];
 at(X.I,0,0,()=>{curtain(0);D.forEach(([p,a,c,h,n],i)=>{const u=eo(P(t,q('did',73)-.1+i*.16,.8)),x=-3.6+i*3.7,H=Math.max(.05,h*u),hi=t>bg-.2;at(x,0,-.6,()=>{at(0,H/2,0,()=>G.box(2.3,H,1.6,.06,m(c[0],{e:c[0],es:i==2&&hi?.35:.12,r:.5})));
   at(0,H+(i==2?.52:1.0),.2,()=>popIn(P(t,q('did',73)+.3+i*.16,.4),()=>{G.s(1+(i==2?.1*pu(t,bg,.6):0));lb(a,[i==2?2.6:2.0,.76],i==2&&hi?'#2fbf87':'#f4f7fb',i==2&&hi?'#06301f':'#0d2542',{es:.5})}));
   /* the percentage: a tag in front */at(0,i==2?2.3:.42,i==2?.9:1.55,()=>popIn(P(t,q('did',73)+.1+i*.14,.4),()=>{G.s(1+(i==2?.12*pu(t,sm,.6):0));lb(p,[1.25,.62],c[0],i==1?'#2b1a05':'#ffffff',{es:.55})}))})});
  at(5.35,0,1.6,()=>{for(let i=0;i<8;i++){const u=P(t,mo-.3+i*.08,.4);if(u>0)at(-1.7+(i%4)*.62-.9,0,Math.floor(i/4)*.6-.2,()=>popIn(u,()=>{G.s(.8);man({t:t+i,i,hs:i%4,co:L3[i%3],face:sing(t,i),aR:[.3,.95,.05],aL:[-.3,.95,.05]})}))}});
  at(-6.1,0,1.2,()=>lead(t,{face:t>bg-.3?'wow':'joy',head:[.6,-.15],aR:t>bg-.3?[.36,.95,.05]:null}))})}

/* ---------- J: add it up ---------- */
function sceneJ(t){const a=[q('add',79.1),q('two',80.1),q('ninety',81.5)],ex=q('example',82.8),tn=q('ten',84.4);const D=[['LEVEL 1','$90',L1],['LEVEL 2','$400',L2],['LEVEL 3','$2,000',L3]];
 at(X.J,0,0,()=>{curtain(0);at(-.9,2.3,-.6,()=>{G.box(7.2,4.1,.2,.16,m('#122c47',{r:.45,k:.5}));D.forEach(([s,v,c],i)=>popIn(P(t,a[0]-.15+i*.2,.4),()=>{at(-1.9,1.42-i*.78,.2,()=>lb(s,[2.4,.58],c[0],i==1?'#2b1a05':'#ffffff',{es:.45,d:.08}));at(1.75,1.42-i*.78,.14,()=>G.quad(3.0,.62,{tx:T('sm7'+i,900,186,x=>txt(x,v,880,100,140,'#ffffff',{a:'right'})),un:1,ns:1,c:[1,1,1]}))}));
   popIn(P(t,a[1]-.35,.35),()=>at(0,-.72,.14,()=>G.box(6.4,.05,.03,.01,m('#ffd27a',{e:'#ffbf4a',es:.8}))));at(0,-1.35,.2,()=>popIn(P(t,a[1]-.2,.5),()=>{G.s(1+.06*pu(t,a[2],.6));const n=Math.round(2490*eo(P(t,a[1]-.2,1.5)));lb('$'+n.toLocaleString('en-US'),[5.2,.92],'#2fbf87','#06301f',{es:.55})}))});
  at(-.9,4.6,-.2,()=>popIn(P(t,ex-.5,.45),()=>lb('ON THAT EXAMPLE DAY',[4.8,.56],'#ffd27a','#2b1a05',{es:.5})));
  at(4.5,0,.9,()=>lead(t,{face:'joy',head:[t<tn-.4?-.5:0,-.12],aL:t<tn-.4?[-.38,.8,.15]:[-.36,.95+sin(t*7)*.05,.05],aR:t>tn-.4?[.36,.95+sin(t*7)*.05,.05]:null}));at(4.5,2.55,.9,()=>popIn(P(t,tn-.35,.45),()=>lb('YOU TAUGHT 10',[2.9,.6],L1[0],'#ffffff',{es:.5})))})}

/* ---------- K: real life ---------- */
function sceneK(t){const wk=q('week',88.6),nv=q('never',89.7),qt=q('quiet',91.6),lw=q('lower',93.1);
 at(X.K,0,0,()=>{curtain(0);at(0,.12,-.3,()=>G.box(12,.24,1.8,.06,m('#7d5238')));
  for(let i=0;i<9;i++){const x=-4.8+i*1.2,gone=i%4==1,sit=i%4==3,g=P(t,wk-.75+i*.06,2.2),q0=t>qt-.3;at(gone?lp(x,x+(i<5?-11:11),g):x,gone&&g>.03?0:.24,gone?lp(-.3,1.2,cl(g*5)):-.3,()=>{if(gone&&g>=1)return;man({t:t+i,i:i+1,hs:i%4,co:[L1,L2,L3][i%3][0],face:sit&&t>nv-.3?'sad':gone&&g>0?'joy':q0?'joy':sing(t,i),walk:gone&&g>0?t*10:null,aL:sit?[-.05,.3,.27]:gone&&g>0?null:[-.13,.42,.36],aR:sit?[.05,.24,.29]:gone&&g>0?null:[.13,.42,.36],head:[sit?.4:0,sit?.15:0]});if(sit)at(0,2.12,0,()=>popIn(P(t,nv-.2,.4),()=>lb('NOT YET',[1.25,.42],'#5b6b76','#ffffff',{es:.4})))},gone&&g>0?(i<5?-PI/2:PI/2):0)}
  at(-3.9,3.35,.2,()=>popIn(P(t,wk-.3,.4),()=>lb('A WEEK, THEN GONE',[3.7,.56],'#f4f7fb','#0d2542',{es:.45})));
  /* the days: quiet, lower */at(2.9,3.35,.2,()=>popIn(P(t,qt-.75,.45),()=>{G.box(4.6,1.75,.14,.12,m('#f7f1e2',{e:[1,1,1],es:.2}));const v=[.8,.55,.9,.25,.6,-.3,.7];at(0,-.3,.09,()=>G.box(4.2,.03,.02,0,m('#8fa0aa')));v.forEach((h,i)=>{const lo=i==3||i==5,k=eo(P(t,(lo?i==5?lw:qt:qt)-.45+i*.05,.4))*h;at(-1.74+i*.58,-.3+k*.45,.12,()=>G.box(.36,Math.max(.02,Math.abs(k)*.9),.1,.02,m(h<0?'#d9695a':lo?'#e7a93c':'#2fbf87',{e:h<0?'#d9695a':lo?'#e7a93c':'#2fbf87',es:.35})))})}));
  at(0,0,2.4,()=>lead(t,{face:'joy',head:[0,-.05],aR:[.36,.7,.28],aL:[-.36,.7,.28]}))})}

/* ---------- L: teach the song well ---------- */
function sceneL(t){const te=q('teach',95.5),sh=q('show',97),an=q('answer',98.9),be=q('there',100.5),st=q('stuck',101.1),ok=t>be+.1;
 at(X.L,0,0,()=>{curtain(0);at(-.95,0,1.0,()=>lead(t,{face:t>an-.2&&t<be-.3?sing(t*.8,0):'joy',head:[.55,.12],aR:[.42,.62+sin(t*2.4)*.05,.26],aL:t>be-.2?[-.3,.5,.25]:null}),.45);
  /* the shy one */at(.95,0,1.0,()=>{G.s(.86);man({t,i:4,hs:3,co:L1[0],sk:'#c98a62',face:t<te?'sad':ok?sing(t,2):'joy',head:[-.5,t<te?.2:-.05],aL:[-.13,.42,.36],aR:[.13,.42,.36],hop:ok?Math.max(0,sin(t*5))*.1:0,hold:(l,r)=>at(0,l[1]+.05,l[2]+.02,()=>{G.rx(-.5);G.box(.4,.3,.03,.01,m('#f7f1e2',{e:[1,1,1],es:.14}))})})},-.4);
  /* the song sheet, big */at(0,3.05,-.8,()=>popIn(P(t,te-.45,.5),()=>{G.box(5.4,1.7,.1,.1,m('#f7f1e2',{e:[1,1,1],es:.22,ns:1}));for(let i=0;i<5;i++)at(0,.36-i*.18,.06,()=>G.box(4.9,.018,.02,0,m('#5b6b76',{ns:1})));for(let i=0;i<9;i++){const p=P(t,te-.1+i*.16,.3);at(-2.1+i*.52,-.3+[0,.18,.36,.27,.45,.36,.54,.36,.27][i],.1,()=>popIn(p,()=>{const on=Math.floor(t*2.6)%9==i;note(on?'#e7a93c':'#1f5f73',on?1.0:.8)}))}}));
  [['SHOW',sh,'#4fb4cc',-3.1],['ANSWER',an,'#e7a93c',3.1],['BE THERE',be,'#2fbf87',0]].forEach(([s,a,c,x],i)=>at(x,i==2?.35:1.75,i==2?1.9:.6,()=>popIn(P(t,a-.2,.42),()=>lb(s,[i==2?2.2:1.9,.56],c,'#0d2542',{es:.5}))));
  if(ok)notes(t,5,{w:2.4,y:1.9,h:1.2,z:1.4,s:.6,x:.6})})}

/* ---------- M: you cannot lead without singing ---------- */
function sceneM(t){const nd=q('need',104.4),th=q('thousand',105.3),ow=q('own',106.6),ld=q('lead',108.1),si=q('singing',109);
 at(X.M,0,0,()=>{curtain(0);const p=P(t,th-.55,.6),u=eo(p),H=.95;/* the podium is your own account */at(0,H*u/2,.9,()=>{if(u>.02){G.box(3.3,H*u,1.5,.08,m('#e7a93c',{e:'#e7a93c',es:.2,r:.4,k:.7}));at(0,0,.77,()=>{G.s(1,u,1);lb('$1,000',[2.9,.74],'#ffd27a','#2b1a05',{es:.55,d:.05})})}});
  at(0,H*u,.9,()=>lead(t,{face:t>th?sing(t,0):'joy',hop:pu(t,th+.05,.5)*.2,aR:t>ld-.3?[.4,.85+sin(t*5.2)*.1,.1]:t>nd-.3?[.3,.6,.3]:null,aL:t>ld-.3?[-.4,.85-sin(t*5.2)*.1,.1]:null,head:[sin(t*1.2)*.12,-.08]}));
  at(0,3.75,.4,()=>popIn(P(t,ow-.25,.45),()=>lb('TRADING IN YOUR OWN ACCOUNT',[6.6,.66],'#f4f7fb','#0d2542',{es:.5})));
  for(let i=0;i<10;i++){const s=i<5?-1:1,k=i%5;at(s*(2.6+k*.8),0,.2-(k%2)*.7,()=>{const on=t>si-.35;man({t:t+i,i:i+1,hs:i%4,co:L1[i%3],face:on?sing(t,i):'joy',head:[-s*.4,-.1],aL:on?[-.34,.95,.05]:null,aR:on?[.34,.95,.05]:null,hop:on?Math.max(0,sin(t*5+i))*.12:0})})}
  if(t>th)notes(t,t>si-.4?10:3,{w:t>si-.4?9:2,y:2.6,h:1.2,z:1,s:.75})})}

/* ---------- Z: 1,110 voices ---------- */
function sceneZ(t){const n=q('nine',111.4),f=q('four',112),w0=q('two',112.8),th=q('thousand',118.1),te=q('ten',119.4),bn=q('it',120.7),t2=q('ten',121.1),c=t>bn-.1;
 choir(t,1,1,1,{pop:1,st:1,w:44});at(0,0,2.9,()=>lead(t,{face:sing(t,0),aR:[.4,.85+sin(t*5.2)*.1,.1],aL:[-.4,.85-sin(t*5.2)*.1,.1],head:[0,-.12]}));
 const o=1-P(t,q('and',116.2)-.3,.3);if(o>0)at(0,15.9,-21,()=>{G.s(o);[['9%',n,L1[0],'#ffffff'],['4%',f,L2[0],'#2b1a05'],['2%',w0,L3[0],'#ffffff']].forEach(([s,a,b,g],i)=>at((i-1)*6.6-0,0,0,()=>popIn(P(t,a-.2,.4),()=>{G.s(2.5);lb(s,[1.8,.95],b,g,{es:.55})})))});
 at(0,16.0,-21,()=>popIn(P(t,th-.5,.5)*(1-P(t,bn-.2,.3)),()=>{G.s(2.5+.12*pu(t,te,.6));lb('1,110 VOICES',[5.2,1.05],'#ffd27a','#2b1a05',{es:.6})}));
 at(0,3.75,1.0,()=>popIn(P(t,t2-.3,.45),()=>lb('IT BEGAN WITH 10',[4.4,.8],L1[0],'#ffffff',{es:.5})));if(c)notes(t,8,{w:10,y:2.1,h:1.3,z:2,s:.8})}

const NIGHT={sun:[.35,.75,.95],sunC:'#ffdfb0',si:1.05,sky:'#5a78a8',gnd:'#4a3a3a',ai:.6,fogC:'#14304e',fog:[60,.008],rim:'#a9c8f0',sa:'#050c20',sb:'#12345a',sc0:'#3a6a8c',stars:1,th:1.3,bloom:.6,vig:.38,sz:14,dof:1};
const HALL={...NIGHT,si:1.25,ai:.74,sky:'#7f97b0',fogC:'#12405a',fog:[26,.012],sa:'#071a2c',sb:'#12405a',sc0:'#1f5f73',stars:0};
function world(t){const{E,L,f}=camAt(t),cx=L[0],am=near(cx,0,34),e={...(am?NIGHT:HALL)};G.begin();G.cam(E,L,f);
 if(am){if(t<30){e.si=lp(.32,1.05,ss(P(t,q('teaches',4.5)-.1,3.4)));e.ai=lp(.38,.6,ss(P(t,q('teaches',4.5)-.1,3.4)));sceneA(t)}else if(t<100)sceneF(t);else sceneZ(t);const d=Math.hypot(E[0]-L[0],E[1]-L[1],E[2]-L[2]);e.sz=cl(d*.75,12,34);e.sc=[0,d>30?6:2,d>30?-10:0];if(d>27){const k=cl((d-27)/8);e.si=lp(e.si,1.7,k);e.ai=lp(e.ai,1.0,k);e.dof=1-k}G.light([0,4.2,5.2],4.5,'#ffe2b0',1.3)}
 if(near(cx,X.B,22))sceneB(t);if(near(cx,X.C,22))sceneC(t);if(near(cx,X.D,22))sceneD(t);if(near(cx,X.E,22))sceneE(t);if(near(cx,X.I,22))sceneI(t);if(near(cx,X.J,22))sceneJ(t);if(near(cx,X.K,22))sceneK(t);if(near(cx,X.L,22))sceneL(t);if(near(cx,X.M,22))sceneM(t);
 if(!am)G.light([cx,5.6,5],10,'#ffe2b0',.55);
 if(t>tEnd-.2){const p=ss(P(t,tEnd-.15,.6));e.expo=lp(1,.3,p);e.dof=p;e.foc=lp(26,7,p)}
 G.end(e)}
