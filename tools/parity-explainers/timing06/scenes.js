/* When Does My Money Start Working?: a bakery that works in three days. */
'use strict';
const X={A:0,B:60,C:112,D:164,E:214,F:262,G:308,H:364,Z:414};
const tEnd=(VAR=='site'?q('tap',91.3):q('see',89.3))-.12;
/* ---------- the camera ---------- */
shot(-1,q('probably',5.3)-.3,[1.0,2.3,12.6],[-.5,2.7,-1],[.2,2.2,11.6],[-.4,2.7,-1]);
shot(q('probably',5.3)+.3,q('a',8.7)-.35,[-.2,2.3,12.0],[.6,2.8,-1],[.6,2.2,11.2],[1.0,2.8,-1]);
shot(q('a',8.7)+.4,q('parity',16.2)-.2,[X.B-.8,2.5,14.2],[X.B,2.9,-1],[X.B+.2,2.4,13.6],[X.B,2.9,-1]);
shot(q('parity',16.2)+.2,q("let's",29.8)-.4,[X.B+.5,2.5,14.6],[X.B,2.9,-1],[X.B-.3,2.4,14.0],[X.B,2.9,-1]);
shot(q("let's",29.8)+.4,q('but',39.2)-.4,[X.C-1.2,2.5,13.8],[X.C-.5,2.9,0],[X.C-.2,2.4,13.0],[X.C-.5,2.9,0]);
shot(q('but',39.2)+.4,q('send',45.1)-.4,[X.D-.9,2.3,11.6],[X.D,2.8,-1],[X.D-.1,2.2,10.8],[X.D,2.8,-1]);
shot(q('send',45.1)+.4,q('not',56)-.4,[X.E-.9,2.5,14.2],[X.E-.4,2.9,0],[X.E,2.4,13.5],[X.E-.4,2.9,0]);
shot(q('not',56)+.4,q('now',61.1)-.4,[X.F-.4,2.4,14.4],[X.F+.2,2.9,0],[X.F+.5,2.3,13.8],[X.F+.2,2.9,0]);
shot(q('now',61.1)+.4,q('when',67.5)-.3,[X.G-.6,2.5,12.0],[X.G+.4,2.7,0],[X.G+.4,2.4,11.2],[X.G+.4,2.7,0]);
shot(q('when',67.5)+.3,q('and',75.6)-.4,[X.G+15.5,2.4,12.2],[X.G+15,2.8,0],[X.G+14.8,2.3,11.4],[X.G+15,2.8,0]);
shot(q('and',75.6)+.4,q('so',81.9)-.4,[X.H-.7,2.5,14.2],[X.H-.1,2.9,0],[X.H+.2,2.4,13.6],[X.H-.1,2.9,0]);
shot(q('so',81.9)+.4,tEnd+.3,[X.Z-.8,2.6,14.6],[X.Z,3.1,0],[X.Z+.3,2.5,13.6],[X.Z,3.1,0]);
shot(tEnd+1.4,TT+1,[X.Z,3.1,15.6],[X.Z,3.3,0],[X.Z,3.2,16.4],[X.Z,3.3,0]);

/* ---------- things ---------- */
const BAK={i:1,hs:0,sk:'#8f5a38',co:'#f2efe6',pt:'#22344c',sc:'#d9695a',toque:1,apron:'#2f97a6',face:'joy'};
const baker=(o)=>man({...BAK,...o});
const loaf=(s=1,c='#c9843c')=>{G.save();G.s(s);const b=m(c,{r:.6,k:.35}),l=m('#f0cd8c',{r:.8});at(0,.2,0,()=>{G.save();G.s(1.55,.92,1);G.ball(.26,b);G.restore();for(let i=-1;i<=1;i++)G.rod([i*.19-.06,.225-Math.abs(i)*.045,.09],[i*.19+.06,.235-Math.abs(i)*.045,-.09],.026,l)});G.restore()};
const dough=(s=1,t=0)=>{G.save();G.s(s*(1+.03*sin(t*2)),s*(1-.03*sin(t*2)),s);at(0,.18,0,()=>{G.save();G.s(1.35,.8,1.1);G.ball(.25,m('#f3e2c0',{r:.75}));G.restore()});G.restore()};
const oven=(t,on=1)=>{G.box(1.7,1.5,1.1,.12,m('#c46a4c',{r:.8}));at(0,.86,0,()=>G.box(1.85,.22,1.2,.06,m('#e9dcc0')));at(0,-.02,.56,()=>{G.box(1.15,.78,.05,.1,m('#2a1a16',{e:'#ff9a3c',es:on*(1.1+.25*sin(t*9)+.15*sin(t*23))}));at(0,-.2,.05,()=>{G.s(.95);loaf(1,'#b8702c')})});at(.35,1.35,0,()=>G.cyl(.16,.8,m('#8a4a38')))};
const clk=(r,h,mn,c='#1b3a50',o={})=>{G.save();G.rx(PI/2);G.cyl(r,.16,m(c,{r:.4,k:.7}),.15,44);G.restore();at(0,0,.09,()=>{G.quad(r*1.78,r*1.78,{tx:T('clk6'+(o.g||''),400,400,z=>{z.beginPath();z.arc(200,200,196,0,7);z.fillStyle='#f7f1e2';z.fill();if(o.g){z.beginPath();z.moveTo(200,200);z.arc(200,200,186,-PI/2,-PI/2+7/12*PI*2);z.closePath();z.fillStyle='#a9e6cc';z.fill()}for(let i=0;i<12;i++){const a=i/6*PI;z.lineWidth=i%3?7:14;z.strokeStyle='#0d2542';z.beginPath();z.moveTo(200+sin(a)*158,200-cos(a)*158);z.lineTo(200+sin(a)*184,200-cos(a)*184);z.stroke()}}),un:1,ns:1,c:[1,1,1]});const a=(h+mn/60)/6*PI,b=mn/30*PI,k=m('#0d2542');G.rod([0,0,.05],[sin(a)*r*.46,cos(a)*r*.46,.05],r*.05,k);G.rod([0,0,.08],[sin(b)*r*.7,cos(b)*r*.7,.08],r*.032,m('#d9524a'));at(0,0,.08,()=>G.ball(r*.07,k))})};
/* a day of the calendar: 2.7 wide */
const day=(s,c='#b8503f')=>{G.box(2.55,3.0,.16,.14,m('#f7f1e2',{e:[1,1,1],es:.18}));at(0,1.14,.06,()=>lb(s,[2.55,.7],c,'#ffffff',{es:.35,d:.14,fs:.62}))};
const ST=[['POSTED','#4fb4cc'],['TRADES','#e7a93c'],['RESULTS','#2fbf87']];
const stage=(i,t,f=1)=>{if(i==0)at(0,-.42,.3,()=>dough(1.5,t));else if(i==1)at(0,-.05,.15,()=>{G.t(0,-.2,0);G.s(.47);oven(t)});else at(0,-.42,.3,()=>loaf(1.55));at(0,-1.05,.12,()=>popIn(f,()=>lb(ST[i][0],[2.2,.54],ST[i][1],'#0d2542',{es:.45,d:.08})))};
const wall6=()=>T('w6',512,512,(x,a)=>{x.fillStyle='#17495c';x.fillRect(0,0,a,a);x.strokeStyle='rgba(120,190,205,.16)';x.lineWidth=3;for(let r=0;r<8;r++)for(let k=0;k<5;k++)x.strokeRect(k*128-(r%2)*64,r*64,128,64)});
const flr6=()=>T('f6',512,512,(x,a)=>{for(let r=0;r<2;r++)for(let k=0;k<2;k++){x.fillStyle=(r+k)%2?'#d8c7a6':'#b9a27c';x.fillRect(k*256,r*256,256,256)}});
function room(cx,t){for(let i=Math.floor((cx-20)/4);i<=Math.ceil((cx+20)/4);i++){for(const z of[-3.6,.4,4.4,8.4,12.4])at(i*4,0,z,()=>{G.rx(-PI/2);G.quad(4.01,4.01,{tx:flr6(),r:.45,k:.5})});for(const y of[2,6])at(i*4,y,-4.6,()=>G.quad(4.01,4.01,{tx:wall6(),r:.95,k:.08}));at(i*4,1.05,-4.5,()=>G.box(4.02,.12,.2,.02,m(C.wood)));at(i*4,.5,-4.52,()=>G.box(4.02,1.0,.1,.0,m('#e9dcc0',{r:.7})))}
 for(let i=Math.floor((cx-20)/6);i<=Math.ceil((cx+20)/6);i++){const k=((i%12)+12)%12;at(i*6+3,5.9,-1.5,()=>{G.rod([0,3,0],[0,.35,0],.02,m('#0d2542'));G.lathe('shd',[[.06,.36],[.14,.32],[.5,0],[.47,0],[0,.28]],m('#d9695a',{r:.5}),28);G.ball(.16,{c:'#fff3d6',e:'#ffdc96',es:1.5,ns:1})});if(k%2)at(i*6,0,-3.6,()=>{/* flour sacks */for(const[x,y,z]of[[-.45,.45,0],[.45,.45,.1],[0,1.15,0]])at(x,y,z,()=>{G.box(.8,.8,.55,.26,m('#eadfc6',{r:.95}));at(0,0,.28,()=>G.quad(.6,.3,{tx:sign('FLOUR','#eadfc6','#8a5a38',{w:300,h:150,fs:88}),r:.9}))})})}}
/* the street and the shop front; d=0 night, 1 day */
function shop(t,d,o={}){const lit=1-d*.75;for(let i=-3;i<=3;i++){at(i*8,-.02,5,()=>{G.rx(-PI/2);G.quad(8.02,14,{c:'#5f7480',r:.75,k:.2})});at(i*8,.05,-1.2,()=>G.box(8.02,.16,3.2,.03,m('#a9b6b4',{r:.8})));if(i)at(i*8+(i>0?.6:-.6),2.8,-5,()=>{G.box(6.6,5.6+rnd(i+5)*1.4,3,.1,m(['#2f6f80','#8a5a4c','#3b7a70','#b08a4c'][((i%4)+4)%4],{r:.9}));for(const x of[-1.8,0,1.8])for(const y of[-.6,1.2])at(x,y,1.52,()=>G.box(.9,1.0,.05,.03,m('#1b3a50',{e:'#ffd27a',es:rnd(i*7+x+y*3)>.72?lit*.9:.02,r:.2,k:1})))})}
 at(0,2.6,-4.4,()=>G.box(9.2,5.2,3.2,.12,m('#e6d5b4',{r:.85})));at(0,5.3,-4.3,()=>G.box(9.6,.35,3.6,.08,m('#1f5f73')));
 at(0,4.45,-2.7,()=>{G.box(5.2,.86,.16,.12,m('#1f5f73',{e:'#1f5f73',es:.15}));at(0,0,.09,()=>G.quad(4.6,.68,{tx:sign('BAKERY','#1f5f73','#ffe2a8',{w:1000,h:148,fs:118,ls:.14}),un:1,ns:1,c:[1.1,1.1,1.1]}))});
 for(let k=0;k<12;k++)at(-4.05+k*.736,3.62,-2.35,()=>{G.rx(.5);G.box(.736,.07,1.35,.03,m(k%2?'#f4ead6':'#d9695a',{r:.8}))});
 /* the window */at(-1.75,1.85,-2.76,()=>{G.box(4.4,2.5,.12,.05,m('#8a5a38'));at(0,0,.04,()=>G.box(4.1,2.2,.08,.02,m('#3a2a1c',{e:'#ffc46a',es:.12+.75*(o.li??lit)})));for(const y of[-.65,.35])at(0,y,.1,()=>{G.box(4.1,.06,.3,.01,m(C.wood));if(o.br)for(let i=0;i<5;i++)at(-1.55+i*.78,.03,.05,()=>popIn(cl(o.br*3-i*.25),()=>loaf(.85,['#c9843c','#b8702c','#d99a4e'][i%3])))});G.box(.07,2.2,.16,.01,m('#8a5a38'))});
 /* the door */at(2.7,1.5,-2.76,()=>{G.box(1.7,3.0,.14,.05,m('#1f5f73'));at(0,.45,.05,()=>G.box(1.2,1.6,.08,.03,m('#3a2a1c',{e:'#ffc46a',es:.12+.7*(o.li??lit)})));G.ball(.07,m('#e9b04a',{r:.2,k:1}));at(.62,-.25,.12,()=>G.ball(.07,m('#e9b04a',{r:.2,k:1})));if(o.sg)at(0,.55,.2,()=>o.sg())});
 for(const x of[-5.1,4.9])at(x,0,-1.0,()=>{G.cyl(.09,7,m('#1b3a50'));at(0,3.6,0,()=>{G.ball(.2,{c:'#fff3d6',e:'#ffd98a',es:.2+1.6*lit,ns:1});at(0,.24,0,()=>G.cyl(.22,.08,m('#1b3a50')))})})}

/* ---------- A: not morning yet ---------- */
function sceneA(t){const se=q('sent',.6),op=q('open',2),no=q('nothing',3.4),wr=q('wrong',4.6),pn=q('not',5.7),mo=q('morning',7);
 at(X.A,0,0,()=>{shop(t,0,{li:.35+.45*P(t,q('bakery',7.7)-.5,.6)});
  at(-3.3,0,1.6,()=>man({...GIRL,t,face:t<no-.1?'joy':t<pn-.1?'wow':'joy',head:t>pn+.6?[.7,-.15]:[.25,.12],aR:t<pn+.4?[.2,.5,.36]:t>mo-.3?[.4,.75,.15]:null,aL:t<pn+.4?[-.12,.46,.36]:null,hold:t<pn+.4?(a,b)=>at(.04,b[1]+.12,b[2]+.06,()=>{G.rx(-.4);G.box(.2,.36,.03,.02,m('#10202e',{e:'#9fe3f2',es:.5}))}):null}),.45);
  /* the dashboard */const p=P(t,op-.3,.5)*(1-P(t,mo-.7,.35));at(-.7,1.86,1.7,()=>popIn(p,()=>{G.s(.8);G.box(1.9,3.5,.16,.22,m('#10202e',{r:.3,k:.9}));at(0,0,.085,()=>G.quad(1.72,3.28,{tx:T('dsh'+(t>no-.1),440,840,(x,a,b)=>{x.fillStyle='#f4f7f8';x.fillRect(0,0,a,b);x.fillStyle='#1f5f73';x.fillRect(0,0,a,130);txt(x,'Dashboard',a/2,72,56,'#ffffff');['','',''].forEach((s,i)=>{x.fillStyle='#e3eaed';x.beginPath();x.roundRect(34,170+i*150,a-68,120,22);x.fill();x.fillStyle='#cfd9dd';x.beginPath();x.roundRect(60,205+i*150,150,24,10);x.fill()});if(t>no-.1){x.fillStyle='#fff2d2';x.beginPath();x.roundRect(34,640,a-68,130,22);x.fill();txt(x,'Nothing yet',a/2,708,52,'#8a5a12')}}),un:1,ns:1,c:[1.02,1.02,1.02]}))}));
  at(-3.0,2.75,1.8,()=>popIn(P(t,wr-.35,.4)*(1-P(t,pn-.15,.3)),()=>{G.box(.85,.85,.14,.2,m('#ffd27a',{e:'#ffbf4a',es:.4}));at(0,0,.08,()=>G.quad(.7,.7,{tx:T('qm6',160,160,x=>txt(x,'?',80,86,140,'#2b1a05')),un:1,ns:1,c:[1,1,1]}))}));
  at(-3.0,2.75,1.8,()=>tick(P(t,pn-.05,.4)*(1-P(t,mo-.7,.3)),.42));
  /* the clock over the shop: it is still night */at(.9,2.3,1.2,()=>popIn(P(t,mo-.35,.45),()=>{clk(.85,4,(t-mo)*6);at(0,-1.2,0,()=>lb('NOT MORNING YET',[2.7,.52],'#ffd27a','#2b1a05',{es:.45}))}))})}

/* ---------- B: three days in the bakery ---------- */
function sceneB(t){const td=[q('dough',11.6),q('baked',13.6),q('shelf',15.3)],dn=[q('today',10.9),q('tomorrow',12.8),q('the',14.2)],w1=[q('posted',17.8),q('trades',18.5),q('results',19.3)],w2=[q('posted',20.6),q('trades',23.5),q('results',26.6)],ap=[q('appears',21.9),q('go',25.4),q('see',28.4)];
 at(X.B,0,0,()=>{const xs=[-4.3,0,4.3];xs.forEach((x,i)=>{const p=P(t,(t<16?dn[i]:0)-.25,.4),hl=t>w2[i]-.2&&(i==2||t<w2[i+1]-.2);
   at(x,0,-1.6,()=>{if(i==0){at(0,.45,0,()=>G.box(2.9,.9,1.3,.06,m('#8a5a38')));at(0,.94,0,()=>G.box(3.1,.1,1.5,.03,m('#e9dcc0')));for(let k=0;k<3;k++)at(-.85+k*.85,.98,.15,()=>popIn(P(t,td[0]-.4+k*.15,.4),()=>dough(1.25,t+k)))}
    else if(i==1){at(0,.78,0,()=>{G.s(1.05);oven(t,.25+.75*P(t,td[1]-.4,.4))})}
    else{for(const y of[.35,1.15,1.95]){at(0,y,0,()=>G.box(3.0,.08,.9,.02,m(C.wood)));for(let k=0;k<3;k++)at(-.95+k*.95,y+.04,.1,()=>popIn(P(t,td[2]-.45+k*.1+y*.12,.4),()=>loaf(1.05,['#c9843c','#b8702c','#d99a4e'][(k+(y>1?1:0))%3])))}for(const s of[-1,1])at(s*1.5,1.05,0,()=>G.box(.1,2.1,.9,.02,m('#8a5a38')))}});
   /* the day, then the word */at(x,3.55,-.6,()=>popIn(p,()=>lb(['TODAY','TOMORROW','THE DAY AFTER'][i],[3.1,.66],'#f4f7fb','#0d2542',{es:.42})));at(x,2.78,-.55,()=>popIn(P(t,w1[i]-.2,.4),()=>{G.s(1+(hl?.07*Math.max(0,1-Math.abs(t-w2[i]-.3)*2):0));lb(ST[i][0],[2.9,.72],ST[i][1],'#0d2542',{es:hl?.65:.4})}))});
  /* the baker walks from one day to the next */const b=t<dn[1]-.5?-2.55:t<dn[2]-.5?lp(-2.55,1.75,ss(P(t,dn[1]-.6,1))):t<20?lp(1.75,2.05,ss(P(t,dn[2]-.5,.6))):2.05,mv=t>dn[1]-.6&&t<dn[1]+.4;at(b,0,.1,()=>baker({t,walk:mv?t*10:null,aR:!mv&&t<20?[.35,.72+sin(t*5)*.06,.3]:null,head:[mv?0:t<dn[1]?-.6:-.4,-.05]}),mv?PI/2-.2:0);
  /* what it means at Parity */at(-4.3,1.74,.7,()=>popIn(P(t,ap[0]-.3,.45),()=>{G.box(2.5,1.0,.1,.14,m('#10202e'));at(0,0,.06,()=>G.quad(2.36,.86,{tx:T('dep6',700,255,(x,a,b)=>{x.fillStyle='#f4f7f8';x.fillRect(0,0,a,b);txt(x,'Your deposit',40,90,64,'#0d2542',{a:'left'});x.fillStyle='#4fb4cc';x.beginPath();x.roundRect(40,150,300,76,38);x.fill();txt(x,'Posted',190,190,50,'#0d2542')}),un:1,ns:1,c:[1.03,1.03,1.03]}));at(1.2,.45,.1,()=>tick(P(t,ap[0]+.1,.35),.24))}));
  /* the funds at work */const g=P(t,ap[1]-.4,.45);if(g>0)at(0,1.0,.75,()=>{for(let i=0;i<7;i++){const a=t*1.5+i/7*PI*2;at(cos(a)*1.55,.1+sin(a)*.22,sin(a)*.5,()=>popIn(g,()=>{G.ry(sin(t*2+i)*.5);coin(.19,{e:'#ffb83a',es:.35,s:'$'})}))}});
  at(4.3,1.62,.7,()=>popIn(P(t,ap[2]-.3,.45),()=>{G.box(2.5,1.25,.1,.14,m('#f7f1e2',{e:[1,1,1],es:.2}));[.45,.7,.3,.6,.8].forEach((h,i)=>{const k=eo(P(t,ap[2]-.15+i*.08,.45))*h;at(-.8+i*.4,-.45+k/2,.1,()=>G.box(.26,Math.max(.02,k),.1,.02,m(i==2?'#d9695a':'#2fbf87',{e:i==2?'#d9695a':'#2fbf87',es:.3})))})}))})}

/* ---------- C: a deposit on Monday ---------- */
function sceneC(t){const sn=q('send',31.1),mn=q('monday',31.9),af=q('afternoon',32.2),a=[q('posted',33.5),q('trades',35.2),q('results',37.8)],d=[q('monday',34),q('tuesday',35.6),q('wednesday',36.9)];
 at(X.C,0,0,()=>{['MONDAY','TUESDAY','WEDNESDAY'].forEach((s,i)=>{const p=P(t,q('try',30)-.35+i*.14,.45);at(-1.6+i*2.85,2.15,-.4,()=>popIn(p,()=>{G.s(1+.05*pu(t,d[i],.5));day(s);const f=P(t,a[i]-.25,.45);if(f>0)popIn(f,()=>at(0,.05,.05,()=>stage(i,t,P(t,a[i],.35))))}));if(i<2)at(-1.6+i*2.85+1.425,2.15,-.15,()=>popIn(P(t,a[i+1]-.4,.35),()=>G.flat('cv6',[[-.13,-.24],[.18,0],[-.13,.24]],.08,m('#ffd27a',{e:'#ffbf4a',es:.7}))))});
  /* she sends it, the sun is still up */at(-4.9,0,1.0,()=>man({...GIRL,t,face:'joy',head:[.45,-.1],aR:t>sn-.3&&t<af+.6?[.36,.8,.28]:t>a[2]-.1?[.36,.95+sin(t*7)*.05,.05]:null,aL:t>a[2]-.1?[-.36,.95+sin(t*7)*.05,.05]:null,hop:pu(t,a[2]+.1,.5)*.25}),.35);
  at(-4.75,3.1,.3,()=>popIn(P(t,af-.45,.45),()=>{clk(.72,3,10);at(0,-1.0,0,()=>lb('3 PM',[1.3,.46],'#ffd27a','#2b1a05',{es:.45}))}));
  const u=P(t,sn-.1,1.0);if(u>0&&u<1){const z=ss(u);for(let i=0;i<4;i++){const v=cl(z*1.3-i*.1);at(lp(-4.5,-1.6,v),lp(1.1,1.9,v)+sin(v*PI)*.9,.8,()=>{if(v>0&&v<1){G.ry(t*5+i);coin(.2,{e:'#ffb83a',es:.4,s:'$'})}})}}})}

/* ---------- D: closing time ---------- */
function sceneD(t){const sv=q('seven',42.5),cl0=sv+.1,pt=q('panama',43.6);   // the door sign turns when the clock reaches seven, never before
 at(X.D,0,0,()=>{const f=P(t,cl0-.1,.6);shop(t,.0,{li:lp(.85,.3,P(t,cl0,1.2)),sg:()=>{G.rod([-.35,.3,0],[0,.62,-.05],.015,m('#d9e2e6'));G.rod([.35,.3,0],[0,.62,-.05],.015,m('#d9e2e6'));flip(f,[1.35,.62],['OPEN','#2fbf87','#06301f'],['CLOSED','#d9524a','#ffffff'],{es:.6})}});
  at(1.35,0,.2,()=>baker({t,aR:t>cl0-.6&&t<cl0+.5?[.42,.9,-.1]:null,aL:t>cl0+.55?[-.38,.85,.1]:null,head:[t<cl0+.4?.7:-.5,-.1]}),t<cl0+.5?1.1:-.1);
  /* the clock turns to seven */const h=lp(5.6,7,ss(P(t,q('bakery',39.6),sv-q('bakery',39.6)-.05)));at(-1.9,2.75,.5,()=>popIn(P(t,q('but',39.2)+.1,.5),()=>{G.s(.86+.05*pu(t,sv,.5));clk(1.3,Math.floor(h),(h%1)*60)}));
  at(-1.9,1.3,.8,()=>popIn(P(t,sv-.2,.45),()=>lb('7:00 PM',[2.5,.74],'#ffd27a','#2b1a05',{es:.5})));at(-1.9,.66,.9,()=>popIn(P(t,pt-.2,.45),()=>lb('PANAMA TIME',[2.5,.5],'#f4f7fb','#0d2542',{es:.45})))})}

/* ---------- E: after seven, everything moves one day ---------- */
function sceneE(t){const af=q('after',45.7),mv=q('normally',47.2),a=[q('posted',47.5),q('trades',49.2),q('results',50.8)],d=[q('tuesday',48),q('wednesday',49.5),q('thursday',51.2)],nl=q('nothing',52.4),ev=q('moves',54.5);
 at(X.E,0,0,()=>{const z=ss(P(t,mv-.15,.8)),x0=-4.05,w0=2.7;['MONDAY','TUESDAY','WEDNESDAY','THURSDAY'].forEach((s,i)=>at(x0+i*w0,2.35,-.4,()=>popIn(P(t,q('send',45.1)-.1+i*.08,.4),()=>{G.s(1+(i?.05*pu(t,d[i-1],.5):0));day(s,i==0&&t>af-.2?'#5b6b76':'#b8503f')})));
  /* the row of three, on a sliding tray */for(let i=0;i<3;i++){const on=t>a[i]-.15,x=x0+i*w0+z*w0;at(x,2.35+sin(z*PI)*.18,-.05,()=>{const p=P(t,q('send',45.1)+.35+i*.08,.35);popIn(p,()=>stage(i,t,t<mv?1:Math.max(.01,1)));if(on)at(.95,.62,.25,()=>tick(P(t,d[i]-.05,.35),.24))})}
  /* sent after seven */at(x0,2.55,.0,()=>popIn(P(t,mv+.35,.45),()=>{clk(.62,8,0);at(0,-1.05,0,()=>lb('SENT 8 PM',[2.1,.5],'#5b6b76','#ffffff',{es:.35}))}));
  at(-6.1,0,.5,()=>baker({t,aR:t>ev-.4?[.45,.7+sin(t*6)*.03,.15]:null,head:[.3,-.15],aL:t>nl-.2&&t<ev-.3?[-.36,.95,.05]:null}),.1);
  at(1.4,.5,1.5,()=>popIn(P(t,nl-.2,.45)*(1-P(t,ev-.5,.3)),()=>lb('NOTHING IS LOST ✔',[3.8,.62],'#2fbf87','#06301f',{es:.5})));
  at(1.4,.5,1.5,()=>popIn(P(t,ev-.2,.45),()=>{lb('EVERYTHING MOVES 1 DAY',[4.6,.62],'#ffd27a','#2b1a05',{es:.5});at(2.75+.12*sin(t*5),0,0,()=>G.flat('ar6',[[-.3,-.12],[.05,-.12],[.05,-.3],[.4,0],[.05,.3],[.05,.12],[-.3,.12]],.1,m('#ffd27a',{e:'#ffbf4a',es:.6})))}))})}

/* ---------- F: your own clock ---------- */
const CTY=[['NIGERIA',1,0,'1 AM'],['SOUTH AFRICA',2,0,'2 AM'],['INDIA',5,30,'5:30 AM']];
function sceneF(t){const sh=q('shows',58.3),ow=q('own',59.9);
 at(X.F,0,0,()=>{/* a laptop with the clock of this page */at(-2.35,0,.2,()=>{at(0,.55,0,()=>G.box(4.6,1.1,1.4,.08,m('#8a5a38')));at(0,1.14,0,()=>G.box(4.9,.1,1.6,.03,m(C.wood)));at(0,1.23,.35,()=>G.box(3.7,.08,1.0,.04,m('#c9d3d8',{r:.3,k:1})));at(0,2.42,-.12,()=>{G.rx(-.06);G.box(3.8,2.4,.09,.08,m('#10202e',{r:.3,k:.9}));at(0,0,.05,()=>G.quad(3.6,2.2,{tx:T('lp6',1080,660,(x,a,b)=>{x.fillStyle='#12353f';x.fillRect(0,0,a,b);txt(x,'Timing Is Everything',a/2,78,66,'#ffffff');[['PANAMA','#e7a93c'],['YOUR CLOCK','#4fb4cc']].forEach(([s,c],i)=>{x.fillStyle='#1d4a56';x.beginPath();x.roundRect(40+i*510,150,490,460,30);x.fill();txt(x,s,285+i*510,198,46,c)})}),un:1,ns:1,c:[1,1,1]}));at(-.85,-.34,.1,()=>clk(.56,7,0));at(.85,-.34,.1,()=>{const u=ss(P(t,sh-.5,1.5)),h=7+u*7;clk(.56*(1+.08*pu(t,ow,.5)),Math.floor(h),(h%1)*60)})})});
  CTY.forEach(([s,h,mn,l],i)=>at(1.35+i*1.95,2.75,-.3,()=>popIn(P(t,sh-.7+i*.22,.45),()=>{clk(.78,h,mn);at(0,-1.15,.05,()=>lb(s,[1.8,.44],'#f4f7fb','#0d2542',{es:.42}));at(0,-1.68,.05,()=>lb(l,[1.5,.48],'#ffd27a','#2b1a05',{es:.45}))})));
  at(3.3,4.05,-.3,()=>popIn(P(t,sh-.8,.4),()=>lb('7 PM IN PANAMA, THE NEXT MORNING HERE',[5.6,.56],'#1f5f73','#ffffff',{es:.3})));
  at(-5.75,0,.5,()=>man({...GIRL,t,face:'joy',head:[.6,-.05],aR:[.36,.72,.28]}),.5)})}

/* ---------- G: a little of today's dough ---------- */
const jar6=(h,t)=>{at(0,.62,0,()=>{G.cyl(.55,1.2,{c:'#dff4f8',r:.05,k:2,a:.25,ns:1},.12,32)});at(0,.06+h*.5,0,()=>G.cyl(.49,Math.max(.03,h),m('#f3e2c0',{r:.8}),.12,30));for(let i=0;i<8;i++){const u=(t*.45+rnd(i))%1;at(cos(i*2.4)*.34,.08+h*u,sin(i*2.4)*.34,()=>G.ball(.045*sin(u*PI)+.01,m('#fffaf0')))}at(0,1.22,0,()=>G.ring(.53,.035,m('#d9e2e6',{r:.2,k:1.1})));at(0,.6,.555,()=>G.quad(.8,.3,{tx:sign('STARTER','#f7f1e2','#8a5a38',{w:360,h:135,fs:76}),r:.8}))};
function sceneG(t){const kp=q('keeps',64.4),lt=q('little',64.8),dg=q('dough',65.4),st=q('start',66),tm=q("tomorrow's",66.3),br=q('bread',66.7);
 at(X.G,0,0,()=>{at(0,.5,-.6,()=>G.box(9,1.0,1.6,.06,m('#8a5a38')));at(0,1.05,-.6,()=>G.box(9.3,.1,1.8,.03,m('#e9dcc0')));
  at(-.55,.75,-1.75,()=>baker({t,aR:t>lt-.5&&t<dg+.4?[.4,.75,.35]:[.3,.42,.32],aL:[-.3,.4,.34],head:[t>st?.5:t>kp?.25:-.35,.05]}));
  at(-2.9,1.1,-.4,()=>dough(2.6,t));at(-2.9,2.75,-.4,()=>popIn(P(t,q('sourdough',63.9)-.35,.4),()=>lb('TODAY’S DOUGH',[2.7,.56],'#f4f7fb','#0d2542',{es:.42})));
  const u=P(t,kp-.1,1.1),z=ss(u);if(u>0&&u<1)at(lp(-2.5,1.35,z),lp(1.7,2.0,z)+sin(z*PI)*1.3,-.1,()=>dough(.8,t));
  at(1.35,1.1,-.4,()=>{jar6(.06+.32*P(t,kp+.95,.3)+.38*ss(P(t,dg+.2,2)),t)});at(1.35,2.75,-.4,()=>popIn(P(t,lt-.2,.4),()=>lb('A LITTLE KEPT',[2.15,.56],'#ffd27a','#2b1a05',{es:.45})));
  at(3.75,1.1,-.4,()=>popIn(P(t,br-.4,.5),()=>loaf(2.5)));at(3.95,2.75,-.4,()=>popIn(P(t,tm-.2,.4),()=>lb('TOMORROW’S BREAD',[2.75,.56],'#2fbf87','#06301f',{es:.45,fs:.52})));at(2.6,1.75,.2,()=>popIn(P(t,st-.2,.35),()=>G.flat('cv6b',[[-.13,-.24],[.18,0],[-.13,.24]],.08,m('#ffd27a',{e:'#ffbf4a',es:.7}))))});
 /* the same thing in your account */const pr=q('profit',67.6),po=q('posted',68.1),sm=q('same',69.4),ad=q('added',70.9),nx=q('next',71.9),au=q('automatically',72.4),co=q('compounding',74.1);
 at(X.G+15,0,0,()=>{const bowl=(n,c)=>{G.lathe('bwl',[[0,0],[.75,.04],[1.15,.45],[1.25,.85],[1.17,.85],[1.05,.47],[.7,.14],[0,.1]],m(c,{r:.35,k:.9}),36);for(let i=0;i<n;i++){const r=Math.sqrt(rnd(i+3))*.8,a=i*2.4;at(cos(a)*r,.45+Math.floor(i/9)*.17+rnd(i)*.06,sin(a)*r*.7,()=>{G.rx(-.9+rnd(i)*.5);G.rz(rnd(i+7));coin(.24,{e:'#ffb83a',es:.25,s:'$'})})}};
  for(const x of[-3.3,2.9])at(x,.4,-.3,()=>{G.box(3.6,.8,1.9,.08,m('#8a5a38'));at(0,.44,0,()=>G.box(3.8,.1,2.1,.03,m('#e9dcc0')))});
  at(-3.3,.9,-.2,()=>popIn(P(t,pr-.35,.45),()=>bowl(t<ad-.1?5:Math.max(0,5-Math.floor((t-ad+.1)/.17)),'#4fb4cc')));at(-3.3,2.75,-.2,()=>popIn(P(t,pr-.25,.45),()=>{lb('PROFIT POSTED',[3.0,.62],'#2fbf87','#06301f',{es:.45})}));
  at(2.9,.9,-.2,()=>popIn(P(t,pr-.2,.45),()=>{G.s(1+.05*pu(t,nx,.5));bowl(18+Math.min(5,Math.max(0,Math.floor((t-ad-.6)/.17))),'#e7a93c')}));at(2.9,3.0,-.2,()=>popIn(P(t,q('what',71.4)-.25,.45),()=>lb('WHAT TRADES NEXT',[3.4,.62],'#ffd27a','#2b1a05',{es:.45})));
  for(let i=0;i<5;i++){const v=ss(P(t,ad-.1+i*.17,.75));if(v>0&&v<1)at(lp(-3.3,2.9,v),lp(1.5,1.7,v)+sin(v*PI)*.85,.2,()=>{G.ry(t*5+i);coin(.26,{e:'#ffb83a',es:.45,s:'$'})})}
  at(-.2,0,.6,()=>baker({t,aR:[.4,.8+sin(t*3)*.03,.12],aL:t<ad?[-.4,.75,.15]:null,head:[t<ad?-.4:.4,-.1]}));
  at(-.2,2.35,.0,()=>popIn(P(t,au-.2,.45)*(1-P(t,co-.6,.3)),()=>lb('AUTOMATIC',[2.3,.56],'#f4f7fb','#0d2542',{es:.45})));
  at(-.2,2.45,.0,()=>popIn(P(t,co-.25,.5),()=>lb('COMPOUNDING',[2.75,.66],'#4fb4cc','#0d2542',{es:.5})))})}

/* ---------- H: not every loaf is the same ---------- */
const LV=[1.6,2.1,1.2,1.85,.85,1.5,2.25];
function sceneH(t){const br=q('bread',76),ns=q('not',76.5),up=q('up',78.9),dw=q('down',79.2),nd=q('no',79.9),gu=q('guaranteed',80.5);
 at(X.H,0,0,()=>{at(.6,.5,-.6,()=>G.box(11.2,1.0,1.5,.06,m('#8a5a38')));at(.6,1.05,-.6,()=>G.box(11.5,.1,1.7,.03,m('#e9dcc0')));
  LV.forEach((s,i)=>{const x=-4.1+i*1.57;at(x,1.1,-.5,()=>popIn(P(t,br-.5+i*.13,.45),()=>loaf(s,s<1?'#a8703c':['#c9843c','#b8702c','#d99a4e'][i%3])));at(x,.62,.18,()=>G.quad(.7,.42,{tx:sign('MTWTFSS'[i],'#8a5a38','#ffe2a8',{w:160,h:96,fs:76}),un:1,ns:1,c:[1,1,1]}));
   /* up, down */if(i){const u=LV[i]>LV[i-1],p=P(t,(u?up:dw)-.3+i*.05,.4);at(x-.78,2.75+(LV[i]+LV[i-1])*.12,-.3,()=>popIn(p*(1-P(t,nd-.35,.3)),()=>{G.rz(u?0:PI);G.flat('up6',[[-.1,-.28],[.1,-.28],[.1,.02],[.24,.02],[0,.3],[-.24,.02],[-.1,.02]],.09,m(u?'#2fbf87':'#d9695a',{e:u?'#2fbf87':'#d9695a',es:.5}))}))}});
  at(.6,3.15,-.2,()=>popIn(P(t,gu-.75,.5),()=>lb('NO DAY IS GUARANTEED',[5.4,.8],'#ffd27a','#2b1a05',{es:.5})));
  at(-6.0,0,.6,()=>baker({t,aL:t>nd?[-.34,.75,.25]:null,aR:t>nd?[.34,.75,.25]:[.36,.7,.25],head:[.45,-.05]}),.3)})}

/* ---------- Z: morning ---------- */
function sceneZ(t){const a=[q('posted',82.9),q('trades',83.5),q('results',84.3)],od=q('one',85.4),sd=q('send',88.2),bf=q('before',88.6),sv=q('seven',88.9);
 at(X.Z,0,0,()=>{shop(t,1,{br:1,li:.5,sg:()=>lb('OPEN',[1.35,.62],'#2fbf87','#06301f',{es:.5})});
  const h=P(t,q('and',86.9)-.35,.4);for(let i=0;i<3;i++)at(-2.9+i*2.9,2.35,.6,()=>{popIn(P(t,a[i]-.25,.45)*(1-h),()=>{G.box(2.5,2.6,.16,.14,m('#f7f1e2',{e:[1,1,1],es:.2}));at(0,.95,.06,()=>lb('DAY '+(i+1),[2.5,.62],'#1f5f73','#ffffff',{es:.35,d:.14,fs:.62}));at(0,.12,.05,()=>stage(i,t,P(t,a[i],.35)))});if(i<2)at(1.45,0,.2,()=>popIn(P(t,od-.2+i*.25,.35)*(1-h),()=>G.flat('cv6',[[-.13,-.24],[.18,0],[-.13,.24]],.08,m('#ffd27a',{e:'#ffbf4a',es:.7}))))});
  at(-.6,2.5,.7,()=>popIn(P(t,q('want',87.1)-.35,.45),()=>{G.s(1+.05*pu(t,sv,.5));clk(1.35,6,lp(20,45,ss(P(t,sd-.3,1))),'#1b3a50',{g:1})}));at(2.35,2.85,.9,()=>popIn(P(t,bf-.25,.45),()=>lb('BEFORE 7 PM',[3.0,.78],'#ffd27a','#2b1a05',{es:.5})));at(2.35,2.1,.9,()=>popIn(P(t,sv+.0,.45),()=>lb('PANAMA TIME',[2.5,.5],'#f4f7fb','#0d2542',{es:.45})));
  at(-4.4,0,1.4,()=>man({...GIRL,t,face:'joy',head:[.4,-.1],aR:t>sd-.2?[.36,.95+sin(t*7)*.05,.05]:null,aL:[-.12,.42,.36],hold:(a,b)=>at(-.12,a[1]+.05,a[2]+.08,()=>{G.s(.62);loaf(1)}),hop:pu(t,sv,.5)*.22}),.35);
  at(4.9,0,1.3,()=>baker({t,head:[-.35,-.08],aR:[.36,.95+sin(t*6)*.05,.05]}),-.3)})}

const NIGHT={sun:[-.4,.7,.8],sunC:'#9fc3e6',si:.75,sky:'#4f7ea6',gnd:'#3a5160',ai:.62,fogC:'#1d4a66',fog:[26,.016],rim:'#9fd0ea',sa:'#050f24',sb:'#1b4a6e',sc0:'#5f86a0',stars:1,th:1.25,bloom:.6,vig:.38,sz:14,dof:1};
const ROOM={sun:[-.45,.85,.8],sunC:'#ffe0b0',si:1.35,sky:'#c3b89c',gnd:'#7a6248',ai:.82,fogC:'#2a5a6a',fog:[26,.012],rim:'#ffe6c0',sa:'#0a2433',sb:'#1d5063',sc0:'#2f6f80',stars:0,th:1.35,bloom:.5,vig:.36,sz:14,dof:1};
const MORN={sun:[-.55,.7,.8],sunC:'#ffe2b8',si:1.55,sky:'#a6c8d8',gnd:'#7b8a86',ai:.82,fogC:'#9cc4cf',fog:[28,.014],rim:'#ffe6c8',sa:'#0f4468',sb:'#4596b8',sc0:'#ffd9a8',stars:0,th:1.4,bloom:.5,vig:.32,sz:14,dof:1};
function world(t){const{E,L,f}=camAt(t),cx=L[0],ng=near(cx,X.A,26)||near(cx,X.D,24),mo=cx>X.Z-24,e={...(ng?NIGHT:mo?MORN:ROOM)};G.begin();G.cam(E,L,f);
 if(!ng&&!mo)room(cx,t);
 if(near(cx,X.A,26))sceneA(t);if(near(cx,X.B,20))sceneB(t);if(near(cx,X.C,20))sceneC(t);if(near(cx,X.D,24))sceneD(t);if(near(cx,X.E,20))sceneE(t);if(near(cx,X.F,20))sceneF(t);if(cx>X.G-20&&cx<X.G+36)sceneG(t);if(near(cx,X.H,20))sceneH(t);if(mo)sceneZ(t);
 if(ng)G.light([cx-1.7,2.2,.2],5,'#ffc46a',1.1);else if(!mo)G.light([cx,5.4,5],12,'#ffe2a8',.42);
 if(t>tEnd-.2){const p=ss(P(t,tEnd-.15,.6));e.expo=lp(1,.27,p);e.dof=p;e.foc=lp(24,7,p)}
 G.end(e)}
