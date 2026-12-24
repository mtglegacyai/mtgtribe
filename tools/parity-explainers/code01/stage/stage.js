/* Parity, code only: every frame is drawn from the time t, so any frame can be made on its own. S(x) turns a second of the narrator's
   original recording (Parity's own 2:18 explainer) into a second of this video. */
'use strict';
const $=i=>document.getElementById(i), W=1920,H=1080;
const SEG=[[34.8,69.75,.30],[74.05,77.55,35.75],[98.38,108.05,39.75],[127.18,132.5,49.95]];   // from, to, plays at
const S=x=>{for(const[a,b,o]of SEG)if(x>=a-.3&&x<=b+.3)return x-a+o;throw Error('no '+x)};
const T=58.2; window.TL={fps:30,T,SEG};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), P=(t,a,d)=>cl((t-a)/d), eo=x=>x>=1?1:1-Math.pow(2,-10*x), io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,
 bk=x=>1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2), lp=(a,b,x)=>a+(b-a)*x, rnd=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const noise=(x,k)=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lp(rnd(i+k*91),rnd(i+1+k*91),u)*2-1};
const G='#e7bc65',GL='#fbdc9a',TL_='#5d9aa8',TLL='#8fd0de',RD='#f3625f',GR='#3ad59b';
/* words: "text|time|class" */
const HL={};
function hl(id,ws,out,host){let e=$(id);if(!e){e=document.createElement('div');e.className='hl';e.id=id;(host||$('hD')).appendChild(e)}
 e.innerHTML=ws.map(w=>{const[x,,c]=w;return`<span class="w ${c||''}"><i>${x}</i></span>`}).join(' ');HL[id]={ws,out,is:[...e.querySelectorAll('i')],e}}
function hlR(t){for(const k in HL){const h=HL[k];let on=t<(h.out||99)+.35&&t>=h.ws[0][1]-.05;h.e.style.visibility=on?'inherit':'hidden';if(!on)continue;
 h.is.forEach((i,n)=>{const a=eo(P(t,h.ws[n][1],.62)),b=h.out?io(P(t,h.out+n*.012,.26)):0;i.style.transform=`translateY(${(1-a)*112-b*112}%) rotate(${(1-a)*4}deg)`})}}
const CK='<svg viewBox="0 0 24 24"><path d="M5 12.6l4.6 4.6L19.4 7.2"/></svg>';
const pop=(e,p,x='')=>{e.style.opacity=cl(p*3);e.style.transform=`${x} scale(${p<=0?.6:lp(.6,1,bk(p))})`};
/* Parity's mark, four tiles */
const TILE=[[29,32,'#0d2542','40 40 78 40'],[206,32,'#5d9aa8','40 40 40 12'],[29,206,'#9ab69d','40 12 40 40'],[206,206,'#e7bc65','78 40 40 40']];
function mark(size,dark){const k=size/343;return TILE.map(([x,y,c,r],i)=>`<div class="abs tl" style="left:${(x-29)*k}px;top:${(y-32)*k}px;width:${166*k}px;height:${164*k}px;background:${dark&&!i?'#1d4068':c};border-radius:${r.split(' ').map(v=>v*k+'px').join(' ')};${dark?'box-shadow:0 18px 50px rgba(0,0,0,.45),inset 0 2px 0 rgba(255,255,255,.18)':''}"></div>`).join('')}

/* ---------- background, frame, ticker ---------- */
const dust=[...Array(70)].map((_,i)=>({x:rnd(i)*W,y:rnd(i+200)*H,s:.6+rnd(i+400)*1.7,v:6+rnd(i+600)*16}));
const TINT=[[0,'58,120,170','60,110,90'],[S(39.1),'150,115,55','40,90,120'],[S(42.1),'50,110,150','120,95,50'],[S(47.3),'45,95,140','130,100,48'],[S(54.4),'45,95,140','120,60,60'],[S(58),'140,105,50','40,95,120'],[S(74),'140,55,55','40,80,110'],[S(98.4),'40,110,130','60,120,90']];
function bg(t){const c=$('bg').getContext('2d');c.fillStyle='#030a18';c.fillRect(0,0,W,H);let i=TINT.length-1;while(TINT[i][0]>t)i--;const m=i?P(t,TINT[i][0],.9):1;
 const gl=(x,y,r,col,a)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(.55,`rgba(${col},${a*.35})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(0,0,W,H)};
 const x1=420+260*Math.sin(t*.21),y1=330+120*Math.cos(t*.27),x2=1480+220*Math.cos(t*.19),y2=820+100*Math.sin(t*.23);
 gl(960,430,1250,'16,42,88',.75);
 for(const[k,a]of i?[[i-1,1-m],[i,m]]:[[0,1]])if(a>0){gl(x1,y1,820,TINT[k][1],.36*a);gl(x2,y2,760,TINT[k][2],.32*a)}
 c.fillStyle='rgba(150,180,225,.075)';const ox=-(t*5)%60;for(let x=ox;x<W+60;x+=60)for(let y=30;y<H;y+=60)c.fillRect(x,y,2,2);
 for(const d of dust){const y=(d.y-d.v*t%H+H)%H;c.fillStyle=`rgba(251,220,154,${.12+.22*(.5+.5*Math.sin(t*1.4+d.x))})`;c.beginPath();c.arc(d.x+18*Math.sin(t*.4+d.y),y,d.s,0,7);c.fill()}
 const v=c.createRadialGradient(960,520,560,960,540,1180);v.addColorStop(0,'rgba(1,4,12,0)');v.addColorStop(1,'rgba(1,4,12,.82)');c.fillStyle=v;c.fillRect(0,0,W,H)}
const CH=[[0,'01','THE SAME EVENT'],[S(39.15),'02','THE IDEA'],[S(47.35),'03','A SIMPLE EXAMPLE'],[S(74),'04','THE SPEED'],[S(98.4),'05','THE CHECKS']];
const TK=[['WILL IT SNOW IN ROME','23','u','0.8'],['RATE CUT IN SPRING','62','d','1.1'],['NEW SPEED RECORD','37','u','1.6'],['FINAL TO PENALTIES','41','u','0.4'],['BEST PICTURE: DRAMA','58','d','0.7'],['ROCKET LAUNCH ON TIME','71','u','2.1'],['ALBUM OF THE YEAR','34','u','0.9'],['TURNOUT ABOVE 60%','55','d','0.5']];
const TKS=TK.map(([n,p,d,v])=>`${n}<b>${p}¢</b><span class="${d}">${d=='u'?'▲':'▼'}${v}</span><s>•</s>`).join('');$('tk').innerHTML=TKS+TKS+TKS;let tw=0;
function hud(t){let i=CH.length-1;while(CH[i][0]>t)i--;const p=i?eo(P(t,CH[i][0],.5)):1;$('chap').innerHTML=`<div style="transform:translateY(${(1-p)*110}%)"><b>${CH[i][1]}</b>${CH[i][2]}</div>`;
 const c=t+32;$('clk').innerHTML=`<u style="opacity:${t%1<.6?1:.25}"></u>EXAMPLE PRICES&nbsp;&nbsp;00:${String(Math.floor(t)).padStart(2,'0')}.${String(Math.floor((t+.004)%1*100)).padStart(2,'0')}`;
 tw=tw||$('tk').scrollWidth/3;$('tk').style.transform=`translateX(${-(t*95%tw)}px)`}

/* ---------- A: one event, two prices ---------- */
hl('hA',[['Same',-1],['event.',-1],['Two',-1,'g'],['prices.',-1,'g']]);
$('pA').innerHTML=['A','B'].map((n,i)=>`<div class="card" id="s${n}" style="left:${i?1236:124}px;top:404px;width:560px;height:432px;--e1:${i?'rgba(231,188,101,.75)':'rgba(143,208,222,.8)'}">
 <div class="lab abs" style="left:38px;top:36px;font-size:29px;color:#c5d1e8">PLATFORM ${n}</div><span class="pill py abs" style="right:34px;top:28px">YES</span>
 <div class="big abs ${i?'gold':'white'}" id="n${n}" style="left:32px;top:98px;font-size:196px;padding-right:20px">${i?46:41}¢</div><canvas id="g${n}" class="abs" width="500" height="112" style="left:30px;top:296px;width:500px;height:112px"></canvas></div>`).join('');
/* the ball: a real truncated icosahedron, turned and lit */
const phi=(1+Math.sqrt(5))/2,ICO=[];for(const a of[-1,1])for(const b of[-phi,phi])ICO.push([0,a,b],[a,b,0],[b,0,a]);
const nr=v=>{const l=Math.hypot(...v);return v.map(x=>x/l)},d2=(a,b)=>a.reduce((s,x,i)=>s+(x-b[i])**2,0);
const NB=ICO.map(v=>ICO.filter(w=>Math.abs(d2(v,w)-4)<.01));
function ball(c,x,y,r,ax,ay){const rot=v=>{let[a,b,d]=v;const c1=Math.cos(ax),s1=Math.sin(ax);[b,d]=[b*c1-d*s1,b*s1+d*c1];const c2=Math.cos(ay),s2=Math.sin(ay);[a,b]=[a*c2-b*s2,a*s2+b*c2];return[a,b,d]};
 c.save();c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(x,y+r*1.0,r*1.05,r*.22,0,0,7);c.fill();
 const g=c.createRadialGradient(x-r*.35,y-r*.45,r*.1,x,y,r*1.05);g.addColorStop(0,'#fff');g.addColorStop(.55,'#dbe5f4');g.addColorStop(1,'#6f86a8');c.fillStyle=g;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.clip();
 c.lineCap='round';c.strokeStyle='rgba(20,38,66,.62)';c.lineWidth=r*.035;
 const arc=(p,q)=>{c.beginPath();let on=0;for(let k=0;k<=6;k++){const m=nr(p.map((v,i)=>lp(v,q[i],k/6)));if(m[2]>0){const X=x+m[0]*r,Y=y-m[1]*r;on?c.lineTo(X,Y):c.moveTo(X,Y);on=1}}c.stroke()};
 ICO.forEach((v,i)=>NB[i].forEach(w=>{const j=ICO.indexOf(w);if(j>i)arc(rot(v.map((a,k)=>(2*a+w[k])/3)),rot(v.map((a,k)=>(a+2*w[k])/3)))}));
 ICO.forEach((v,i)=>{const n=nr(rot(v));if(n[2]<-.15)return;const ps=NB[i].map(w=>rot(v.map((a,k)=>(2*a+w[k])/3)));const u=nr(ps[0].map((a,k)=>a-n[k]*ps[0].reduce((s,b,m)=>s+b*n[m],0))),z=[n[1]*u[2]-n[2]*u[1],n[2]*u[0]-n[0]*u[2],n[0]*u[1]-n[1]*u[0]];
  ps.sort((p,q)=>Math.atan2(p.reduce((s,a,k)=>s+a*z[k],0),p.reduce((s,a,k)=>s+a*u[k],0))-Math.atan2(q.reduce((s,a,k)=>s+a*z[k],0),q.reduce((s,a,k)=>s+a*u[k],0)));
  c.beginPath();for(let e=0;e<5;e++)for(let k=0;k<6;k++){const m=nr(ps[e].map((a,h)=>lp(a,ps[(e+1)%5][h],k/6)));const X=x+m[0]*r,Y=y-m[1]*r;(e+k)?c.lineTo(X,Y):c.moveTo(X,Y)}c.closePath();c.fillStyle='#14294a';c.fill()});
 const s=c.createRadialGradient(x-r*.4,y-r*.5,0,x,y,r);s.addColorStop(0,'rgba(255,255,255,.38)');s.addColorStop(.5,'rgba(255,255,255,0)');s.addColorStop(1,'rgba(3,10,24,.5)');c.fillStyle=s;c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
function spark(id,t,col,seed,base){const c=$(id).getContext('2d');c.clearRect(0,0,500,112);const y=i=>56-34*noise(i*.16+t*1.1,seed)-14*noise(i*.5+t*1.1*3,seed+5);
 c.beginPath();for(let i=0;i<=94;i++)c.lineTo(i*5,y(i));const g=c.createLinearGradient(0,0,0,112);g.addColorStop(0,col+'55');g.addColorStop(1,col+'00');c.strokeStyle=col;c.lineWidth=5;c.lineJoin='round';c.stroke();c.lineTo(470,112);c.lineTo(0,112);c.fillStyle=g;c.fill();
 c.fillStyle=col+'44';c.beginPath();c.arc(470,y(94),15,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(470,y(94),7,0,7);c.fill()}
function scA(t){const c=$('cA').getContext('2d');c.clearRect(0,0,W,H);
 /* the pitch in perspective */
 const pr=(x,z)=>{const k=1/(1+z*1.15);return[960+x*1500*k,470+640*k]};const ln=(pts,w,a)=>{c.beginPath();pts.forEach(p=>c.lineTo(...pr(...p)));c.strokeStyle=`rgba(143,208,222,${a})`;c.lineWidth=w;c.stroke()};
 for(let i=0;i<10;i++){const a=-1+i*.2;c.beginPath();[[a,0],[a+.2,0],[a+.2,2.6],[a,2.6]].forEach(p=>c.lineTo(...pr(...p)));c.fillStyle=i%2?'rgba(38,112,104,.22)':'rgba(38,112,104,.12)';c.fill()}
 ln([[-1,.02],[-1,2.6],[1,2.6],[1,.02]],4,.5);ln([[-1,.62],[1,.62]],4,.55);const ci=[];for(let i=0;i<=60;i++)ci.push([.24*Math.cos(i/60*6.2832),.62+.42*Math.sin(i/60*6.2832)]);ln(ci,4,.55);
 ln([[-.3,2.6],[-.3,2.1],[.3,2.1],[.3,2.6]],3,.45);
 for(const s of[-1,1])for(let k=0;k<3;k++){const x=960+s*(560+k*170),g=c.createLinearGradient(0,60,0,900);g.addColorStop(0,'rgba(214,236,255,0)');g.addColorStop(.45,`rgba(214,236,255,${.075+.025*Math.sin(t*2+k)})`);g.addColorStop(1,'rgba(214,236,255,0)');c.fillStyle=g;c.beginPath();c.moveTo(x-30,60);c.lineTo(x+30,60);c.lineTo(960+s*(20+k*120)+150,930);c.lineTo(960+s*(20+k*120)-170,930);c.fill()}
 const by=822-Math.abs(Math.sin(t*2.6))*46;ball(c,960+34*Math.sin(t*1.3),by,104,t*1.5,.4+t*.5);
 /* the beam that joins the two prices */
 const bp=io(P(t,S(37.15),.75));if(bp>0){const Y=600;c.save();c.shadowColor=G;c.shadowBlur=26;c.strokeStyle=GL;c.lineWidth=6;c.beginPath();for(let i=0;i<=40*bp;i++){const u=i/40;c.lineTo(lp(690,1230,u),Y-70*Math.sin(u*Math.PI))}c.stroke();
  for(let k=0;k<3;k++){const u=(t*.9+k/3)%1;if(u<bp){c.fillStyle='#fff';c.beginPath();c.arc(lp(690,1230,u),Y-70*Math.sin(u*Math.PI),7,0,7);c.fill()}}c.restore()}
 const z=1+.045*P(t,0,4.6);$('pA').style.transform=`scale(${z})`;
 [['A',1,S(36.3)],['B',-1,S(36.62)]].forEach(([n,s,w])=>{const g=eo(P(t,w,.6)),pu=Math.sin(Math.PI*P(t,w,.45));$('s'+n).style.transform=`translateY(${8*Math.sin(t*1.5+(s>0?0:2))}px) rotateY(${s*(17-6*g)}deg) rotateX(3deg) scale(${1+.05*pu})`;
  $('n'+n).style.transform=`scale(${1+.09*pu})`;$('n'+n).style.transformOrigin='0 60%';spark('g'+n,t,s>0?TLL:G,s>0?1:7)});
 pop($('apA'),P(t,S(37.6),.5));$('qA').style.transform=`scale(${1+.03*Math.sin(Math.PI*P(t,S(35.45),.4))})`}

/* ---------- B: the idea ---------- */
$('mkB').innerHTML=mark(300,1);hl('hB1',[["That's",S(39.25)],['the',S(39.56)],['idea',S(39.72)],['behind',S(40.05)]]);hl('hB2',[['Parity',S(40.42),'g'],['Arbitrage',S(40.96),'g']]);
function scB(t){const c=$('cB').getContext('2d');c.clearRect(0,0,W,H);const a=S(38.85),k=S(40.4);
 [...$('mkB').children].forEach((e,i)=>{const p=io(P(t,a+i*.07,.85)),dx=[-1,1,-1,1][i]*700*(1-p),dy=[-1,-1,1,1][i]*420*(1-p),b=Math.sin(Math.PI*P(t,k,.5))*-14;e.style.transform=`translate(${dx+[1,-1,1,-1][i]*b}px,${dy+[1,1,-1,-1][i]*b}px) rotate(${(1-p)*[-160,140,120,-130][i]}deg) scale(${lp(1.6,1,p)})`;e.style.opacity=cl(p*2.5)});
 const g=P(t,k-.1,.4);const h=c.createRadialGradient(960,340,0,960,340,420);h.addColorStop(0,`rgba(231,188,101,${.34*g})`);h.addColorStop(1,'rgba(231,188,101,0)');c.fillStyle=h;c.fillRect(0,0,W,H);
 for(let i=0;i<3;i++){const p=P(t,k+i*.16,1.5);if(p>0&&p<1){c.strokeStyle=`rgba(251,220,154,${.5*(1-p)})`;c.lineWidth=3;c.beginPath();c.arc(960,340,200+640*eo(p),0,7);c.stroke()}}
 for(let i=0;i<46;i++){const p=P(t,k,1.3+rnd(i)*.8);if(p>0&&p<1){const an=i*2.4,r=170+(260+500*rnd(i+50))*eo(p);c.fillStyle=`rgba(251,220,154,${1-p})`;c.beginPath();c.arc(960+Math.cos(an)*r,340+Math.sin(an)*r*.75,2+3*rnd(i+9),0,7);c.fill()}}}

/* ---------- C: not the future, the gap ---------- */
hl('hC1',[['It',S(42.28)],["doesn't",S(42.42),'r'],['try',S(42.62)],['to',S(42.84)],['predict.',S(43.02)]],S(44.4));
hl('hC2',[['It',S(44.66)],['looks',S(44.78)],['for',S(45.0)],['the',S(45.18),'g'],['gap.',S(45.42),'g']]);
function scC(t){const c=$('cC').getContext('2d');c.clearRect(0,0,W,H);const x0=230,x1=1640,ym=640,m=io(P(t,S(44.35),.75)),N=15,dr=eo(P(t,S(41.95),1.9));
 const yy=(i,u)=>{const f=(i/(N-1)-.5),A=ym+f*620*Math.pow(u,1.15)+44*noise(u*5+i*3,i+20)*u,hi=i<N/2,B=(hi?500:760)+16*noise(u*7+t*.9,hi?3:4);return lp(A,B,m)};
 /* the gap fills, then is measured */
 const gp=io(P(t,S(45.15),.95));if(gp>0){c.save();c.beginPath();c.rect(x0,0,(x1-x0)*gp,H);c.clip();c.beginPath();for(let k=0;k<=80;k++)c.lineTo(lp(x0,x1,k/80),yy(0,k/80));for(let k=80;k>=0;k--)c.lineTo(lp(x0,x1,k/80),yy(N-1,k/80));const g=c.createLinearGradient(0,500,0,760);g.addColorStop(0,'rgba(231,188,101,.42)');g.addColorStop(.5,'rgba(231,188,101,.16)');g.addColorStop(1,'rgba(231,188,101,.42)');c.fillStyle=g;c.fill();
  c.strokeStyle='rgba(251,220,154,.13)';c.lineWidth=2;for(let x=x0-300;x<x1;x+=34){c.beginPath();c.moveTo(x+(t*40%34),760);c.lineTo(x+260+(t*40%34),500);c.stroke()}c.restore()}
 for(let i=0;i<N;i++){const edge=i==0||i==N-1,hi=i<N/2,a=edge?1:lp(.5,0,m);if(a<.01)continue;c.save();c.beginPath();const n=80*dr;for(let k=0;k<=n;k++)c.lineTo(lp(x0,x1,k/80),yy(i,k/80));
  c.globalAlpha=lp(.62,a,m);const col=m>.5?(hi?G:TLL):'#8fb4d8';c.strokeStyle=m>.02&&edge?(hi?G:TLL):col;c.lineWidth=lp(3,edge?8:3,m);if(edge&&m>.3){c.shadowColor=c.strokeStyle;c.shadowBlur=22*m}c.stroke();
  if(dr>.97&&m<.6&&i%2==0){c.shadowBlur=0;c.globalAlpha=(1-m*1.7)*P(t,S(43.35)+i*.03,.3);c.fillStyle='#b8cbe6';c.font='800 44px "Inter Display"';c.fillText('?',x1+22,yy(i,1)+15)}c.restore()}
 const d=1-m;if(d>0){c.globalAlpha=d*P(t,S(41.85),.25);c.fillStyle=G+'40';c.beginPath();c.arc(x0,ym,30+7*Math.sin(t*6),0,7);c.fill();c.fillStyle=GL;c.beginPath();c.arc(x0,ym,14,0,7);c.fill();c.font='800 28px Inter';c.textAlign='center';c.fillText('NOW',x0,ym+70);c.textAlign='left';c.globalAlpha=1}
 if(m>.6){c.globalAlpha=P(m,.6,.4);c.font='800 34px Inter';c.fillStyle=GL;c.fillText('PRICE ON PLATFORM B',x0+10,446);c.fillStyle=TLL;c.fillText('PRICE ON PLATFORM A',x0+10,836);c.globalAlpha=1}
 const q=P(t,S(45.55),.55);if(q>0){const X=960,b=bk(q),h1=lp(630,502,cl(b,0,1.04)),h2=lp(630,758,cl(b,0,1.04));c.save();c.strokeStyle='#fff';c.lineWidth=7;c.shadowColor=G;c.shadowBlur=24;c.beginPath();c.moveTo(X-60,h1);c.lineTo(X+60,h1);c.moveTo(X-60,h2);c.lineTo(X+60,h2);c.moveTo(X,h1);c.lineTo(X,562);c.moveTo(X,698);c.lineTo(X,h2);c.stroke();
  c.shadowBlur=0;c.globalAlpha=cl(q*3);c.fillStyle='#17233f';c.beginPath();c.roundRect(X-200,572,400,116,58);c.fill();c.strokeStyle=G;c.lineWidth=3;c.stroke();c.fillStyle=GL;c.font='800 66px "Inter Display"';c.textAlign='center';c.fillText('THE GAP',X,653);c.restore()}}

/* ---------- D: one dollar, a hundred cents ---------- */
const X0=160,CW=16,CY=628,CHh=176, D=$('dD');
[['hD0',[['A',S(47.72)],['simple',S(47.9),'g'],['example',S(48.1),'g']],S(48.85)],['hD1',[['On',S(49.08)],['one',S(49.24)],['platform:',S(49.5)],['YES',S(50.5),'t'],['at',S(51.75),'t'],['41¢',S(52.0),'t']],S(53.2)],
 ['hD2',[['On',S(53.56)],['another:',S(53.75)],['the',S(54.42)],['matching',S(54.56)],['NO',S(54.95),'g'],['at',S(56.25),'g'],['55¢',S(56.5),'g']],S(57.65)],['hD3',[['The',S(58.02)],['combined',S(58.15)],['cost',S(58.55)],['is',S(58.95)],['96¢',S(59.2),'g']],S(60.6)],
 ['hD4',[['If',S(61.0)],['both',S(61.15)],['sides',S(61.4)],['fill',S(62.05),'t'],['and',S(62.6)],['settle',S(62.86),'t'],['alike',S(63.15),'t']],S(64.0)],['hD5',[['One',S(64.27)],['contract',S(64.52)],['pays',S(64.96)],['$1.00',S(65.26),'g']],S(65.85)],['hD6',[['A',S(66.3)],['potential',S(66.5)],['4¢',S(66.98),'g'],['spread',S(67.6),'g']],S(69.62)],
 ['hD7',[['Gaps',S(74.3)],['can',S(75.3)],['disappear',S(75.55),'r'],['in',S(76.15)],['milliseconds',S(76.42),'r']]]].forEach(([i,w,o])=>{hl(i,w,o);$(i).style.top='122px';$(i).style.fontSize='88px'});
const cardD=(id,x,w,n,p,y,cls,e)=>`<div class="card" id="${id}" style="left:${x}px;top:262px;width:${w}px;height:266px;--e1:${e}"><div class="lab abs" style="left:36px;top:34px;font-size:29px;color:#c5d1e8">PLATFORM ${n}</div><span class="pill ${y=='YES'?'py':'pn'} abs" style="right:32px;top:26px;font-size:30px">${y}</span><div class="big abs ${cls}" id="${id}n" style="left:32px;top:92px;font-size:158px;padding-right:20px">${p}¢</div><div class="abs ck" id="${id}c" style="right:36px;bottom:34px;width:84px;height:84px">${CK}</div><div class="abs lab" id="${id}l" style="right:140px;bottom:62px;font-size:28px;letter-spacing:.08em;color:#8ff0c8">FILLED</div></div>`;
D.innerHTML=`<div class="abs card" id="ev" style="left:460px;top:276px;width:1000px;height:236px;text-align:center;--e1:${G}"><div class="lab" style="margin-top:40px;font-size:28px;color:#e9d3a4">ONE EVENT, YES OR NO</div><div style="font-size:58px;font-weight:800;letter-spacing:-.03em;margin-top:26px">Will the final go to penalties?</div></div>`+cardD('dA',X0,656-14,'A',41,'YES','white','rgba(143,208,222,.8)')+cardD('dB',X0+656+14,880-14,'B',55,'NO','gold','rgba(231,188,101,.8)')
 +`<div class="abs card" id="sum" style="left:690px;top:884px;width:540px;height:112px;display:flex;align-items:center;justify-content:center;gap:26px;--e1:${G}"><span style="font-size:36px;font-weight:700;color:#c5d1e8">41¢ + 55¢ =</span><span class="big gold" style="font-size:88px;padding-right:12px">96¢</span></div>
 <div class="abs card" id="sp" style="left:1290px;top:262px;width:470px;height:266px;--e1:${GL};text-align:center"><div class="big gold" id="spn" style="font-size:176px;margin-top:22px;padding-right:14px">4¢</div><div class="lab" style="font-size:27px;color:#e9d3a4;letter-spacing:.1em;margin-top:6px">POTENTIAL SPREAD</div></div>
 <div class="abs" id="bt" style="left:560px;width:800px;top:902px;text-align:center"><span class="pill pg" style="font-size:37px;padding:16px 40px">BEFORE TRADING COSTS</span></div>
 <div class="abs card" id="pay" style="left:${X0}px;top:262px;width:1080px;height:266px;--e1:${TLL}"><div class="lab abs" style="left:40px;top:38px;font-size:29px;color:#c5d1e8">WHEN IT SETTLES</div><div class="big abs white" style="left:36px;top:92px;font-size:158px;padding-right:20px">$1.00</div><div class="abs" style="right:44px;top:104px;text-align:right;font-size:40px;line-height:1.35;font-weight:700;color:#c5d1e8">if both settle by<br>the same rules</div></div>
 <div class="abs mono" id="ms" style="left:0;width:1920px;top:282px;text-align:center;font-size:196px;font-weight:800;letter-spacing:-.03em"></div><div class="abs" id="gone" style="left:560px;width:800px;top:898px;text-align:center"><span class="pill pn" style="font-size:42px;padding:16px 46px;letter-spacing:.12em">GAP CLOSED</span></div>`;
function scD(t){const c=$('cD').getContext('2d');c.clearRect(0,0,W,H);const a=S(47.2),f1=S(51.15),f2=S(55.45),pay=S(64.6),sp=S(66.75),ms=S(75.5),mE=S(77.1);
 const on=eo(P(t,a,.8));
 /* the empty dollar */
 c.save();c.globalAlpha=on;c.fillStyle='rgba(120,155,210,.07)';c.strokeStyle='rgba(150,180,225,.35)';c.lineWidth=2;c.beginPath();c.roundRect(X0-16,CY-18,CW*100+30,CHh+36,22);c.fill();c.stroke();c.restore();
 const vis=[];for(let i=0;i<100;i++){const x=X0+i*CW,ap=P(t,a+i*.006,.35);let col='rgba(150,180,225,.13)',dy=0,al=ap,glow=0,sc=1;
  const s=i<41?f1+i*.017:i<96?f2+(i-41)*.0145:99;if(t>s-.02){const p=P(t,s,.42);dy=-250*(1-eo(p));col=i<41?'T':'G';al=cl(p*4)}
  if(i>=96){const g=P(t,S(59.35),.4),q=P(t,sp+(i-96)*.05,.5);if(q>0){col='Y';dy=-26*bk(q);glow=26;sc=1+.12*q}else if(g>0){glow=0;col='E';al=.55+.45*Math.sin(t*7)**2*g}
   if(t>=ms){const k=P(t,ms+(i-96)*.42,.3);dy-=k*170;al=1-k;if(k>=1)col='rgba(243,98,95,.2)',al=1,dy=0,glow=0}}
  c.save();c.globalAlpha=al;const h=CHh*sc,y=CY+dy-(h-CHh);if(glow){c.shadowColor=G;c.shadowBlur=glow}
  if(col=='E'){c.strokeStyle=GL;c.lineWidth=2.5;c.beginPath();c.roundRect(x+2.5,y+1,CW-5,h-2,5);c.stroke()}else{
   if(col.length==1){const g=c.createLinearGradient(0,y,0,y+h);const[k1,k2]=col=='T'?['#a9e2ee','#3f7f90']:col=='G'?['#f2cc83','#9a7433']:['#fff3cf','#f0b849'];g.addColorStop(0,k1);g.addColorStop(1,k2);col=g}
   c.fillStyle=col;c.beginPath();c.roundRect(x+1.5,y,CW-3,h,5);c.fill()}c.restore()}
 /* ruler */
 c.save();c.globalAlpha=on*(1-P(t,S(57.9),.3))*(t<S(57.9)?1:1);c.font='700 30px "JetBrains Mono"';c.fillStyle='#a9b8d2';c.textAlign='center';[['0¢',0],['25¢',25],['50¢',50],['75¢',75],['$1.00',100]].forEach(([l,k])=>c.fillText(l,X0+k*CW-(k==100?8:0),CY+CHh+66));c.restore();
 /* the brace under 96 */
 const b=io(P(t,S(58.1),.7)),bo=1-P(t,S(64.1),.3);if(b>0&&bo>0){c.save();c.globalAlpha=bo;c.strokeStyle=GL;c.lineWidth=5;c.beginPath();c.moveTo(X0,CY+CHh+30);c.lineTo(X0,CY+CHh+48);c.lineTo(X0+96*CW*b,CY+CHh+48);if(b>.98)c.lineTo(X0+96*CW,CY+CHh+30);c.stroke();c.restore()}
 /* the sweep: a whole dollar */
 const w=P(t,pay,.8);if(w>0&&t<ms){c.save();c.beginPath();c.rect(0,0,X0-18+(CW*100+36)*io(w),H);c.clip();c.strokeStyle='#fff';c.lineWidth=6;c.shadowColor=TLL;c.shadowBlur=30;c.beginPath();c.roundRect(X0-18,CY-20,CW*100+34,CHh+40,24);c.stroke();c.restore()}
 const ev=P(t,S(47.22),.6),eo2=io(P(t,S(48.95),.35));$('ev').style.opacity=cl(ev*3)*(1-eo2);$('ev').style.transform=`translateY(${(1-bk(ev))*80-eo2*90}px)`;
 const o1=P(t,S(49.3),.55),o2=P(t,S(53.9),.55),out=io(P(t,S(64.05),.4));
 [['dA',o1,S(51.75),41,S(62.1),S(62.9)],['dB',o2,S(56.0),55,S(62.3),S(63.0)]].forEach(([i,o,n,v,f,r])=>{const e=$(i);e.style.opacity=cl(o*3)*(1-out);e.style.transform=`translateY(${(1-bk(o))*90-out*70}px)`;const k=eo(P(t,n,.75));$(i+'n').textContent=Math.round(v*k)+'¢';$(i+'n').style.opacity=cl(P(t,n,.15));
  pop($(i+'c'),P(t,f,.45));const L=$(i+'l');L.style.opacity=P(t,f+.05,.25);L.textContent=t<r?'FILLED':'SAME RULES'});
 const s=P(t,S(59.0),.5),so=P(t,S(64.1),.3);$('sum').style.opacity=cl(s*3)*(1-so);$('sum').style.transform=`scale(${lp(.6,1,bk(s))})`;
 const y=P(t,S(64.3),.55),yo=io(P(t,S(74.0),.4));$('pay').style.opacity=cl(y*3)*(1-yo);$('pay').style.transform=`translateY(${(1-bk(y))*80-yo*90}px)`;
 const q=P(t,sp+.12,.55);$('sp').style.opacity=cl(q*3)*(1-yo);$('sp').style.transform=`translateY(${(1-bk(q))*160-yo*90}px) scale(${lp(.5,1,bk(q))})`;
 const k=P(t,S(68.35),.45);$('bt').style.opacity=cl(k*3)*(1-yo);$('bt').style.transform=`scale(${lp(.7,1,bk(k))})`;
 const z=P(t,S(74.35),.35);$('ms').style.opacity=z;const el=cl(t-S(74.5),0,mE-S(74.5));$('ms').innerHTML=`<span class="white">00:00</span><span style="color:${t>mE?RD:GL}">.${String(Math.floor(el*247)).padStart(3,'0')}</span>`;$('ms').style.transform=`scale(${lp(1.25,1,eo(z))})`;
 pop($('gone'),P(t,mE-.05,.4))}

/* ---------- E: four checks ---------- */
hl('hE1',[['Every',S(98.44)],['opportunity',S(98.75)],['must',S(99.4)],['be',S(99.8)],['checked',S(100.0),'g']],S(106.1));hl('hE2',[['Before',S(106.28)],['capital',S(106.7)],['is',S(107.12)],['deployed',S(107.3),'g']]);
const IC=['<circle cx="8" cy="8" r="2.4"/><circle cx="16" cy="16" r="2.4"/><path d="M18 6L6 18"/>','<path d="M12 3.5c3.4 4 5.6 6.9 5.6 9.9A5.6 5.6 0 0112 19.2a5.6 5.6 0 01-5.6-5.8c0-3 2.200-5.900 5.600-9.900z"/><path d="M9.300 13.800a2.800 2.800 0 002.700 2.700"/>','<path d="M7 3.500h7l4 4v13H7z"/><path d="M14 3.500v4h4M10 12h5M10 15.500h5"/>','<path d="M4.500 17a7.700 7.700 0 1115 0"/><path d="M12 16.500l3.600-5.200"/><circle cx="12" cy="16.700" r="1.300"/>'];
const GX=[200,590,980,1370],GT=[S(101.3),S(102.4),S(103.75),S(105.1)];
$('gE').innerHTML=['Transaction<br>costs','Available<br>liquidity','Settlement<br>conditions','Execution<br>risk'].map((n,i)=>`<div class="card gate" id="g${i}" style="left:${GX[i]+10}px"><div class="ic"><svg viewBox="0 0 24 24">${IC[i]}</svg></div><div class="nm">${n}</div><div class="ck" id="k${i}">${CK}</div></div>`).join('')+`<div class="abs" id="clr" style="left:560px;width:800px;top:898px;text-align:center"><span class="pill py" style="font-size:40px;padding:16px 46px;letter-spacing:.08em">ALL FOUR CHECKS PASSED</span></div>`;
const coins=[...Array(34)].map((_,i)=>({s:S(98.1)+i*.2-1.2,f:Math.floor(rnd(i+31)*4),y:(rnd(i+70)-.5)*74,v:360+rnd(i+90)*90}));
function scE(t){const c=$('cE').getContext('2d');c.clearRect(0,0,W,H);const Y=764;
 /* the track */
 c.save();c.strokeStyle='rgba(150,180,225,.28)';c.lineWidth=3;for(const d of[-78,78]){c.beginPath();c.moveTo(0,Y+d);c.lineTo(W,Y+d);c.stroke()}c.setLineDash([26,26]);c.lineDashOffset=-t*180;c.strokeStyle='rgba(231,188,101,.3)';c.beginPath();c.moveTo(0,Y);c.lineTo(W,Y);c.stroke();c.restore();
 GX.forEach((x,i)=>{const L=P(t,GT[i],.35),X=x+175,g=c.createLinearGradient(X-150,0,X+150,0),q=L>0?'58,213,155':'143,180,222';g.addColorStop(0,`rgba(${q},0)`);g.addColorStop(.5,`rgba(${q},${.12+.22*L})`);g.addColorStop(1,`rgba(${q},0)`);c.fillStyle=g;c.fillRect(X-150,630,300,214);c.fillStyle=`rgba(${q},${.5+.5*L})`;c.fillRect(X-2,630,4,214)});
 const coin=(x,y,r,a,bad)=>{c.save();c.globalAlpha=a;c.shadowColor=bad?RD:G;c.shadowBlur=r*.7;const g=c.createLinearGradient(x-r,y-r,x+r,y+r);if(bad){g.addColorStop(0,'#ff9b95');g.addColorStop(1,'#a83434')}else{g.addColorStop(0,'#fff0c4');g.addColorStop(1,'#c98f34')}c.fillStyle=g;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.shadowBlur=0;c.strokeStyle='rgba(60,36,6,.45)';c.lineWidth=r*.1;c.beginPath();c.arc(x,y,r*.74,0,7);c.stroke();c.restore()};
 for(const k of coins){const x=-40+(t-k.s)*k.v;if(x<-40)continue;const gx=GX[k.f]+175;if(x<gx)coin(x,Y+k.y*.6,17,.9);else{const u=(x-gx)/k.v;if(u<.9)coin(gx+u*90,Y+k.y*.6+620*u*u+30*u,17,1-u/.9,1)}}
 /* the one that passes */
 const pts=[[S(98.7),-90],...GX.flatMap((x,i)=>[[GT[i]-.22,x+75],[GT[i]+.1,x+175]]),[S(106.0),1800],[S(106.3),1860]];let x=-90;for(let i=0;i<pts.length-1;i++)if(t>=pts[i][0])x=lp(pts[i][1],pts[i+1][1],io(P(t,pts[i][0],pts[i+1][0]-pts[i][0])));
 const back=io(P(t,S(106.2),.8));x=lp(x,960,back);const r=lp(50,74,back);const hum=5*Math.sin(t*4);coin(x,Y+hum,r,1);c.save();c.fillStyle='#5b3b08';c.font=`800 ${r*.92}px "Inter Display"`;c.textAlign='center';c.fillText('4¢',x,Y+hum+r*.33);c.restore();
 for(let i=0;i<2;i++){const p=P(t,S(106.75)+i*.2,1);if(p>0&&p<1){c.strokeStyle=`rgba(58,213,155,${.8*(1-p)})`;c.lineWidth=4;c.beginPath();c.arc(960,Y,80+330*eo(p),0,7);c.stroke()}}
 GX.forEach((_,i)=>{const o=P(t,S(98.12)+i*.09,.6),L=P(t,GT[i],.4),e=$('g'+i);e.style.opacity=cl(o*3);const pu=Math.sin(Math.PI*P(t,GT[i],.4));e.style.transform=`translateY(${(1-bk(o))*110}px) scale(${1+.05*pu})`;e.style.setProperty('--e1',L>0?'#3ad59b':'rgba(150,180,225,.55)');e.style.setProperty('--e2',L>0?'rgba(58,213,155,.6)':'rgba(150,180,225,.3)');pop($('k'+i),P(t,GT[i]+.08,.45))});
 pop($('clr'),P(t,S(106.75),.5))}

/* ---------- F: the close, on Parity's cream ---------- */
$('F').insertAdjacentHTML('beforeend',`<div class="abs" id="mkF" style="left:822px;top:126px;width:276px;height:276px">${mark(276)}</div><div class="hl" id="hF" style="top:430px;font-size:132px"></div>
 <div class="abs" id="tmF" style="left:0;width:1920px;top:612px;display:flex;justify-content:center;align-items:center;gap:44px;font-size:43px;font-weight:800;letter-spacing:.1em">${['TECHNOLOGY','METHODOLOGY','STRATEGY'].map((w,i)=>(i?'<s style="width:12px;height:12px;border-radius:9px;background:#c08a2e"></s>':'')+`<span style="color:${i==1?'#a8741d':'#0d2542'}">${w}</span>`).join('')}</div>
 <div class="abs" id="btF" style="left:610px;top:738px;width:700px;height:138px;border-radius:99px;background:linear-gradient(180deg,#ffdf97,#e3a93f);box-shadow:0 24px 60px rgba(160,110,20,.38),inset 0 3px 0 rgba(255,255,255,.6);display:flex;align-items:center;justify-content:center;font-size:56px;font-weight:900;letter-spacing:.01em;color:#10233f">JOIN PARITY NOW</div>
 <div class="abs" id="rk" style="left:0;width:1920px;top:930px;text-align:center;font-size:34px;font-weight:600;color:#44546c;line-height:1.5"><b style="color:#0d2542;font-weight:800">Learn first, then decide.</b> Arbitrage involves execution, liquidity and settlement risks.</div>`);
hl('hF',[['Parity',S(127.45)],['Arbitrage',S(127.6)]]);HL.hF.is.forEach(i=>{i.style.background='none';i.style.color='#0d2542'});
function scF(t){const c=$('cF').getContext('2d');c.clearRect(0,0,W,H);c.strokeStyle='rgba(13,37,66,.045)';c.lineWidth=2;const o=(t*8)%120;for(let x=-o;x<W;x+=120){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke()}for(let y=0;y<H;y+=120){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke()}
 const a=S(127.25);[...$('mkF').children].forEach((e,i)=>{const p=P(t,a+i*.09,.7);e.style.opacity=cl(p*4);e.style.transform=`translate(${[-1,1,-1,1][i]*120*(1-eo(p))}px,${[-1,-1,1,1][i]*120*(1-eo(p))}px) scale(${lp(.4,1,bk(p))})`});
 const w=[S(127.9),0,S(128.9),0,S(130.2)],ch=[...$('tmF').children];ch.forEach((e,i)=>{const p=i%2?P(t,w[i+1]-.1,.3):P(t,w[i],.5);e.style.opacity=cl(p*2.5);e.style.transform=`translateY(${(1-bk(p))*40}px)`});
 const b=P(t,S(131.05),.6);$('btF').style.opacity=cl(b*3);const pl=b>=1?1+.022*Math.sin((t-S(131.65))*4.2):lp(.6,1,bk(b));$('btF').style.transform=`scale(${pl})`;$('rk').style.opacity=P(t,S(131.9),.5)}

/* ---------- the cut: whip pans and one iris ---------- */
const WH=.42, CUT=[['A','B',S(39.0)],['B','C',S(42.0)],['C','D',S(47.22)],['D','E',S(98.1)]], IR=[S(108.0),.75];
window.WHIP=CUT.map(c=>[c[2]-WH/2,c[2]+WH/2]);
const DRAW={A:scA,B:scB,C:scC,D:scD,E:scE,F:scF};
window.R=t=>{const pos={};let cur='A';for(const[a,b,at]of CUT){const p=P(t,at-WH/2,WH);if(p<=0)break;cur=b;const e=io(p);if(p<1){pos[a]=[-W*1.02*e,1-.04*Math.sin(Math.PI*e)];pos[b]=[W*1.02*(1-e),1-.04*Math.sin(Math.PI*e)]}}
 if(!Object.keys(pos).length)pos[cur]=[0,1];const ir=P(t,IR[0],IR[1]);if(ir>0){pos.F=[0,1];if(ir>=1)delete pos.E}
 bg(t);hud(t);hlR(t);for(const k in DRAW){const e=$(k),p=pos[k];e.style.visibility=p?'visible':'hidden';if(p){e.style.transform=p[0]||p[1]!=1?`translateX(${p[0]}px) scale(${p[1]})`:'none';DRAW[k](t)}}
 $('F').style.clipPath=ir<1?`circle(${1250*io(ir)}px at 960px 764px)`:'none';$('hud').style.visibility=ir>=1?'hidden':'visible';
 let f=0;for(const[a,g]of[[S(40.42),.34],[S(65.3),.2],[S(52.05),.1],[S(56.55),.1]]){const d=t-a;if(d>=0&&d<.5)f=Math.max(f,g*Math.pow(1-d/.5,2))}$('fl').style.opacity=f};
/* text that leaves the frame or its card */
window.QA=()=>{const o=[];document.querySelectorAll('.hl,.pill,.nm,.big,.lab,#rk,#btF').forEach(e=>{if(getComputedStyle(e).visibility=='hidden')return;let a=1;for(let n=e;n&&n.style;n=n.parentElement)a*=+getComputedStyle(n).opacity;if(a<.2)return;const s=e.scrollWidth-e.clientWidth;const r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect();if(b.width&&(b.left<40||b.right>1880||b.bottom>1030||s>2))o.push([e.id||e.className,e.textContent.slice(0,24),Math.round(b.left),Math.round(b.right),s])});return o};
document.fonts.ready.then(async()=>{await Promise.all(['800 40px "Inter Display"','700 40px Inter','800 40px "JetBrains Mono"'].map(f=>document.fonts.load(f)));window.R(0);window.READY=true});
