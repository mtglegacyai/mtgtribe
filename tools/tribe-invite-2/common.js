/* Shared pieces of the MTG TRIBE invites: people, table, phone, key (from tribe-invite/scenes.js). q('word',second) is when he says it. */
'use strict';
const X={S:-999};
const NIGHT={sun:[-.35,.8,.7],sunC:'#ffc893',si:.85,sky:'#6a6f9a',gnd:'#4a3526',ai:.7,fogC:'#3a2638',fog:[16,.03],rim:'#f0a860',sa:'#0d1030',sb:'#3b2a55',sc0:'#d98a58',stars:.9,th:1.3,bloom:.6,vig:.36,sz:12,dof:.5};
const LATE={...NIGHT,sunC:'#ffd3a0',si:1.15,sa:'#1a2050',sb:'#7a5068',sc0:'#f0a868',stars:.4,fog:[20,.02],fogC:'#7a5058',sz:13};
const hx=(a,b,u)=>'#'+[1,3,5].map(i=>Math.round(lp(parseInt(a.slice(i,i+2),16),parseInt(b.slice(i,i+2),16),u)).toString(16).padStart(2,'0')).join('');
const mixE=(A,B,u)=>{const o={};for(const k in A){const a=A[k],b=B[k]??a;o[k]=typeof a=='string'?hx(a,b,u):Array.isArray(a)?a.map((v,i)=>lp(v,b[i],u)):lp(a,b,u)}return o};
const wood=m('#9a6238',{r:.7}),woodD=m('#5f3a20',{r:.8}),gold=m('#cf7d14',{r:.34,k:1,e:'#d97a0c',es:.16});
const P0=[{i:0,co:'#c98a2c',hs:1},{i:1,co:'#2f97a6',hs:3,sc:'#ffd27a'},{i:2,co:'#d9695a',hs:2},{i:3,co:'#6f5aa0',hs:0},{i:4,co:'#4f8f6a',hs:1,hair:'#d9d5cf'},{i:5,co:'#e7a93c',hs:2},{i:0,co:'#3f6fa8',hs:0,cap:'#d9695a'},{i:3,co:'#b0506a',hs:3},{i:1,co:'#c9a23f',hs:2},{i:5,co:'#3f8f8f',hs:0}];
const YOU={i:1,co:'#f1e4c9',sc:'#d9695a',hs:2,pt:'#22344c',sk:'#7a4a2e'},NEW={i:3,co:'#4f9fc0',sc:'#ffd27a',hs:3,pt:'#3a3040',sk:'#b97c52'},ME={...HERO,co:'#1f3358',sc:'#ffffff',hs:'x',sk:'#5e3a26',hair:'#5e3a26'};
const mtg=o=>man({...ME,...o,hold:()=>at(0,.86,.01,()=>{const h=o.head||[0,0];G.ry(h[0]);G.rx(h[1]);for(const s of[-1,1]){G.rod([.052*s,.15,.238],[.096*s,.155,.228],.0095,m('#120b08'));G.rod([.096*s,.155,.228],[.142*s,.13,.21],.0095,m('#120b08'))}})});
const mv=(t,a,d)=>io(P(t,a,d)),hopA=(t,a,d=.5,h0=.35)=>{const p=P(t,a,d);return p>0&&p<1?sin(p*PI)*h0:0},jig=(t,a,b,h0=.16)=>t>a&&t<b?Math.abs(sin((t-a)*6.2))*h0:0,L3=(a,b,u)=>[0,1,2].map(i=>lp(a[i],b[i],u));
const REST=[[-.2,.3,.42],[.2,.3,.42]],UP=[[-.66,1.06,.06],[.66,1.06,.06]];
function chair(glow=0,g=1){const c=glow?{...gold,es:.06+.1*g}:wood;for(const x of[-.3,.3])for(const z of[-.27,.27])G.rod([x,0,z],[x,z>0?1.42:.52,z],.045,c);at(0,.53,0,()=>G.box(.74,.09,.68,.04,c));at(0,1.3,.27,()=>G.box(.72,.26,.07,.05,c));at(0,.94,.27,()=>G.box(.6,.1,.05,.03,c));at(0,.61,0,()=>G.box(.62,.09,.56,.045,m('#a8322e',{r:.9})))}
const deckT=()=>T('deck',512,512,(x,a)=>{for(let r=0;r<8;r++){x.fillStyle=['#7a5d40','#705539','#816446','#6a4f35'][r%4];x.fillRect(0,r*64,a,64);x.fillStyle='#5a432d';x.fillRect(0,r*64,a,3)}});
function ground(cx){for(let i=Math.floor((cx-28)/8);i<=Math.ceil((cx+28)/8);i++)for(let k=-4;k<3;k++)at(i*8,0,k*8,()=>{G.rx(-PI/2);G.quad(8.02,8.02,{tx:deckT(),r:.8,k:.15})})}
function hills(cx){for(let i=Math.floor((cx-34)/9);i<=Math.ceil((cx+34)/9);i++){const k=((i%50)+50)%50;at(i*9,-3,-34,()=>G.ball(11+rnd(k)*4,m('#3a2f4c',{r:1,k:0,ns:1}),.55))}}
function trees(cx,t,z0=-13){for(let i=Math.floor((cx-20)/3.1);i<=Math.ceil((cx+20)/3.1);i++){const k=((i%60)+60)%60;if((window.BARE||[]).some(b=>Math.abs(i*3.1-b)<9))continue;at(i*3.1+rnd(k),0,z0-rnd(k+3)*4,()=>{G.s(1.5);tree(k,t)})}}
function bulbs(c,t,y=4.9,zs=[-1.5,-5.5,-9]){for(const z of zs){lights(c-8,c+8,y,z,t,24);for(const s of[-1,1])at(c+s*8,0,z,()=>G.rod([0,0,0],[0,y+.1,0],.06,woodD))}}
function lantern(t,i){G.cyl(.1,.03,m('#2a1a10'));const f=1+.08*sin(t*9+i*3)+.05*sin(t*14+i);at(0,.13,0,()=>G.cyl(.075,.2,{c:'#ffe2a0',e:'#ffb040',es:2*f}));at(0,.25,0,()=>G.cyl(.1,.04,m('#2a1a10')));G.light([0,.5,0],1.8,'#ffb050',1.3*f)}
function food(k){const r=k%4;if(r==0){G.cyl(.2,.09,m('#f1e4c9'),.3);at(0,.07,0,()=>{for(let i=0;i<5;i++)at(cos(i*1.3)*.09,.02,sin(i*1.3)*.09,()=>G.ball(.07,m(['#d9695a','#e7a93c','#6fae56'][i%3])))})}else if(r==1){at(0,.06,0,()=>G.ball(.17,m('#c98a4a',{r:.9}),.6,.8))}else if(r==2){G.cyl(.07,.17,m('#3f8fa3',{r:.4}),.1)}else{G.cyl(.2,.03,m('#f6efe0'));at(0,.06,0,()=>G.box(.2,.09,.14,.03,m('#e7c27a')))}}
/* somebody at the table: eats, talks, looks round; ch 0..1 cheers; lk looks at us */
function guest(k,t,ch,lk){const s=k%2?1:-1,z=-.75-(k>>1)*1.25-(s>0?.3:0);if(z>G.eye[2]+.9)return;at(s*1.3,.02,z,()=>{G.ry(-s*(PI/2-.55));at(0,0,-.05,()=>{G.ry(PI);chair()});const c=ss(cl(ch*1.4-rnd(k)*.4)),bite=Math.pow(Math.max(0,sin(t*1.1+k*2.1)),4),tk=Math.pow(Math.max(0,sin(t*.9+k*1.3+2)),6),w1=c*(.06*sin(t*11+k));
 man({...P0[k%P0.length],t:t+k*1.7,face:c>.4||k%4!=2?'joy':tk>.5?'wow':'joy',hop:c*Math.abs(sin(t*5.5+k))*.1,aL:L3([-.2,.3+tk*.35,.42],[-.66,1.04+w1,.08],c),aR:L3([.2-.1*bite,.3+.42*bite,.42],[.66,1.04-w1,.08],c),head:[lp(sin(t*.6+k*1.9)*.45,s*.55,lk),.03+.1*bite*(1-c)]})})}
function table(t,o={}){const n=6,L=n*1.25+.5;at(0,.8,-L/2,()=>G.box(1.7,.1,L,.05,wood));at(0,.855,-L/2,()=>G.box(.6,.015,L,0,m('#b8433a',{r:.95})));for(const z of[-.4,-L/2,-L+.4])for(const x of[-.7,.7])G.rod([x,0,z],[x,.78,z],.06,woodD);
 for(let k=0;k<n*2;k++)guest(k,t,o.ch||0,o.lk||0);if(!o.nf)for(let i=0;i<n*2;i++)at((i%2?.42:-.42),.86,-.6-i*.62,()=>food(i));for(let i=0;i<4;i++)at(o.nf?(i%2?.62:-.62):0,.87,-1-i*1.8,()=>lantern(t,i))}
const rr=(x,X,Y,a,b,r,c)=>{x.fillStyle=c;x.beginPath();x.roundRect(X,Y,a,b,r);x.fill()},tl=(x,s,X,Y,fs,c,w0=600)=>txt(x,s,X,Y,fs,c,{a:'left',w:w0,f:'"Inter","Noto Color Emoji"',ls:-.01});
const un=tx=>({tx,un:1,ns:1,c:[1,1,1]});
/* a big phone: its screen, then things that pop onto it. u(x,y) turns screen pixels (760 x 1560) into places */
const PH=4.5,PW=PH*.5*.92,PS=PH*.95,ux=x=>(x/760-.5)*PW,uy=y=>(.5-y/1560)*PS;
function phone(key,draw){G.box(PH*.5,PH,.18,.16,m('#101318',{r:.25,k:1.1}));G.box(PH*.4925,PH*.99,.2,.16,m('#d9a445',{r:.3,k:1.2,ns:1}));at(0,0,.106,()=>G.quad(PW,PS,un(T(key,760,1560,draw))))}
function bit(p,key,X0,Y0,a,b,draw,z=.13,k=1){if(p<=0)return;at(ux(X0+a/2),uy(Y0+b/2),z+.25*(1-eo(cl(p))),()=>{G.s(Math.max(.01,bk(cl(p))*k));G.quad(a/760*PW,b/1560*PS,un(T(key,a*1.5|0,b*1.5|0,(x)=>{x.scale(1.5,1.5);draw(x,a,b)})))})}
const bubble=(mine,who,ls,c)=>(x,a,b)=>{rr(x,0,0,a,b,30,mine?'#0f6b56':'#2a3b45');if(who)tl(x,who,30,44,32,c,700);ls.forEach((s,i)=>tl(x,s,30,(who?98:52)+i*52,38,'#eef4f6'))};
const IC={VIDEO:x=>{x.beginPath();x.moveTo(95,68);x.lineTo(200,128);x.lineTo(95,188);x.fill()},HOW:x=>{for(let i=0;i<3;i++){x.fillRect(110,64+i*52,100,22);x.beginPath();x.arc(72,75+i*52,16,0,7);x.fill()}},LIVE:x=>{x.beginPath();x.arc(128,120,58,PI,0);x.lineTo(206,186);x.lineTo(50,186);x.fill();x.beginPath();x.arc(128,204,18,0,7);x.fill()},ASK:x=>{txt(x,'?',128,128,210,'#2b1a05')}};
const tag=(s,a,b,bg,fg)=>{G.box(a,b,.07,.05,m(bg,{e:bg,es:.3}));at(0,0,.04,()=>G.quad(a*.94,b*.9,un(T('tg'+s,a*420|0,b*420|0,(x,A,B)=>{let fs=B*.62;x.font=`800 ${fs}px ${F}`;const k=x.measureText(s).width;if(k>A*.9)fs*=A*.9/k;txt(x,s,A/2,B/2,fs,fg)}))))};
function key(s){G.ry((1-s)*PI/2);at((1-s)*-.95+s*-.2,0,0,()=>{G.ring(.24,.065,gold);G.rod([.24,0,0],[1.1,0,0],.06,gold);at(.98,-.14,0,()=>G.box(.11,.26,.09,.02,gold));at(.78,-.11,0,()=>G.box(.11,.2,.09,.02,gold))})}
