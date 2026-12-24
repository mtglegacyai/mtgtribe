/* Inside The Gap: the drawing kit. Everything is drawn from the time t. Three shapes: ?s=16x9 | 9x16 | 4x5, two endings: ?v=site | mtg */
'use strict';
const Q=new URLSearchParams(location.search), SH=Q.get('s')||'16x9', VAR=Q.get('v')||'site', $=i=>document.getElementById(i);
const [W,H]={'16x9':[1920,1080],'9x16':[1080,1920],'4x5':[1080,1350]}[SH], WIDE=W>H, TALL=SH=='9x16';
const U=WIDE?1:TALL?.84:.76;                       // size of the things drawn
const SY=WIDE?770:TALL?1240:900, DW=WIDE?540:352;  // the sea, the width of a harbour
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), P=(t,a,d)=>cl((t-a)/d), eo=x=>x>=1?1:1-Math.pow(2,-10*x), io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, ss=x=>x*x*(3-2*x),
 bk=x=>x<=0?0:x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2), lp=(a,b,x)=>a+(b-a)*x, rnd=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const G='#e7bc65',GL='#fbdc9a',TE='#5d9aa8',TLL='#8fd0de',RD='#f3625f',GR='#3ad59b',NV='#0d2542',CR='#f3ead7';
const cv=$('cv');cv.width=W;cv.height=H;$('stage').style.cssText=`width:${W}px;height:${H}px`;const c=cv.getContext('2d');
/* The voice is Parity's narrator himself: whole sentences cut out of the hero video (0 credits). [from, to in the hero video, plays at] */
const SEG=[[47.38,48.8,3.15],[30.0,31.95,9.2],[69.8,71.2,35.75],[0,7.85,38.3],[17.75,27.7,46.35],[31.95,34.6,56.25],[34.6,38.95,59.2],[48.82,69.75,68.35],[39.05,47.1,90.1],[71.18,73.8,98.35],[98.2,108.1,101.2],[73.85,77.6,113.15],[126.95,132.55,118.5]];
const VEND=124.05, T=Math.round((VEND+2.75)*30)/30; window.TL={T,SEG,W,H};
const S=x=>{for(const[a,b,o]of SEG)if(x>=a-.02&&x<=b+.02)return x-a+o;throw Error('not in the cut '+x)};
const nz=s=>s.toLowerCase().replace(/[^a-z']/g,'');
/* every cue of the pictures: seconds of this cut, or S(second of the hero video) when it sits on a spoken word */
const CUE={bale:3.3,ocean:3.95,two:4.65,it:3.0,in2:6.35,
 sold:6.75,new:7.0,york:7.1,sold2:8.0,again:8.2,liverpool:8.4,same:9.3,cotton3:9.5,two2:9.95,different:10.35,but:11.35,nobody:11.45,could:11.6,see:11.75,both:11.95,
 news:12.95,days:15.6,by2:16.0,the6:16.0,arrived:16.4,already:17.0,old:17.25,news2:17.4,the3:16.0,then:18.35,
 summer:18.5,eighteen2:18.75,a5:19.55,telegraph:19.6,laid:19.85,floor:20.2,joined:21.95,news3:22.6,ten2:22.7,days2:22.85,now:23.5,almost:23.5,no:23.6,time2:23.75,
 traders:25.0,finally:25.15,see2:25.3,gap:25.5,people:26.9,see3:26.95,gap2:27.2,act:27.4,on:27.5,average:29.0,shrank:29.2,by3:29.4,about2:29.7,third:29.6,
 that4:31.2,arbitrage:32.2,thing:33.35,moment:34.0,two4:34.35,and5:35.35,space:35.55,gap3:36.05,
 now2:38.2,today:38.2,prediction:S(1.78),people2:S(2.9),trade:S(21.06),event1:S(18.06),every:S(32.24),platform:S(32.6),sets:S(32.8),prices5:S(33.66),so:S(34.84),same4:S(35.16),event:S(35.42),one2:S(37.2),different4:S(38.2),
 no3:63.45,ships:63.65,no4:64.2,ocean3:64.4,just:65.2,screens:65.45,
 and6:66.2,"here's":66.1,you:66.95,"don't":67.05,move:67.35,you2:68.2,hold:S(49.2),both2:S(49.4),sides:S(49.6),yes2:S(50.42),no5:S(54.78),when2:S(57.95),together:S(58.52),dollar:S(65.3),the27:S(66.1),gap4:S(66.6),before:S(68.2),
 "that's":89.95,parity:S(40.44),not:S(42.3),wins:S(43.0),not2:S(43.34),next:S(43.85),only:S(44.6),gap5:S(45.32),its2:98.2,
 but2:113.0,'the26':111.55,long:111.8,gone:112.3,idea3:113.1,left:S(75.58),just2:S(75.6)};
const at=(w,n=1)=>{const k=w+(n>1?n:'');if(CUE[k]==null)throw Error('no cue '+k);return CUE[k]};
/* the spoken words in this cut, for the captions */
const WD=[];for(const[a,b,o]of SEG)for(const[w,x,y]of WORDS)if(x>=a-.45&&y<=b+.2)WD.push([w,Math.max(o,x-a+o),y-a+o]);
/* ---- words that rise out of a mask ---- */
const HL=[];
function hl(ws,out,o={}){const e=document.createElement('div');e.className='hl';const fs=(o.fs||(WIDE?84:TALL?84:72));e.style.cssText=`top:${o.y??(WIDE?118:TALL?262:118)}px;font-size:${fs}px;width:${W-(WIDE?200:96)}px`;
 e.innerHTML=ws.map(([x,,k])=>x=='|'?'<br>':`<span class="w ${k||''}"><i>${x}</i></span>`).join(' ');$('hs').appendChild(e);const w2=ws.filter(w=>w[0]!='|');HL.push({ws:w2,out,e,is:[...e.querySelectorAll('i')]})}
function hlR(t){for(const h of HL){const on=t<h.out+.4&&t>=h.ws[0][1]-.03;h.e.style.visibility=on?'visible':'hidden';if(!on)continue;h.is.forEach((i,n)=>{const a=eo(P(t,h.ws[n][1]-.04,.6)),b=io(P(t,h.out+n*.012,.26));i.style.transform=`translateY(${(1-a)*114-b*114}%) rotate(${(1-a)*4}deg)`})}}
/* ---- small tools ---- */
const rr=(x,y,w,h,r)=>{c.beginPath();c.roundRect(x,y,w,h,r)};
const tx=(s,x,y,fs,col='#fff',o={})=>{c.font=`${o.w||800} ${fs}px ${o.f||'"Inter Display"'}`;c.textAlign=o.a||'center';c.textBaseline=o.b||'middle';c.letterSpacing=(o.ls??-.02)*fs+'px';if(o.g){const g=c.createLinearGradient(0,y-fs*.45,0,y+fs*.4);g.addColorStop(0,o.g[0]);g.addColorStop(1,o.g[1]);col=g}c.fillStyle=col;c.fillText(s,x,y);const m=c.measureText(s).width;c.letterSpacing='0px';return m};
const WHI=['#ffffff','#cfdaf0'],GOL=['#ffe6ae','#e0a94b'],TEA=['#c8eef6','#66afc0'];
const pop=(x,y,p,f,r=0)=>{if(p<=0)return;const k=lp(.5,1,bk(p));c.save();c.globalAlpha*=cl(p*3);c.translate(x,y);c.rotate(r);c.scale(k,k);f();c.restore()};
function card(x,y,w,h,r,e='rgba(150,180,225,.55)',e2='rgba(231,188,101,.4)'){c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=44;c.shadowOffsetY=20;const g=c.createLinearGradient(0,y,0,y+h);g.addColorStop(0,'#2c3d60');g.addColorStop(.55,'#101d38');g.addColorStop(1,'#0b162d');c.fillStyle=g;rr(x,y,w,h,r);c.fill();c.restore();
 const s=c.createLinearGradient(x,y,x+w*.5,y+h);s.addColorStop(0,e);s.addColorStop(.5,'rgba(120,150,200,.14)');s.addColorStop(1,e2);c.strokeStyle=s;c.lineWidth=2.5;rr(x+1,y+1,w-2,h-2,r);c.stroke()}
function pill(s,x,y,fs,col,o={}){c.font=`800 ${fs}px "Inter"`;c.letterSpacing=.05*fs+'px';const w=c.measureText(s).width+fs*1.6;c.letterSpacing='0px';rr(x-w/2,y-fs*.92,w,fs*1.84,fs);c.fillStyle=o.bg||'#14233f';c.fill();c.strokeStyle=col;c.lineWidth=2.5;c.stroke();tx(s,x+.025*fs,y+fs*.05,fs,col,{f:'"Inter"',ls:.05});return w}
const glow=(x,y,r,col,a)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(.5,`rgba(${col},${a*.35})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)};
/* ---- people: small, alive ---- */
const SK=['#8a5a3b','#e8b890','#5f3c28','#c98f63','#f0c8a4'];
function man(x,y,h,o={}){const k=h/100,d=o.d||1,ph=o.walk,sw=ph==null?0:Math.sin(ph),bob=ph==null?Math.sin((o.t||0)*2.2+x)*.6:Math.abs(Math.cos(ph))*2.6,hop=o.hop||0,sk=o.sk||SK[(o.i||0)%5],co=o.co||['#33527a','#6d4a3a','#3d6470','#70603a','#54406a'][(o.i||0)%5];
 c.save();c.translate(x,y);c.fillStyle='rgba(0,0,0,.32)';c.beginPath();c.ellipse(0,1,19*k*(1-hop*.008),4*k,0,0,7);c.fill();c.scale(d*k,k);c.translate(0,-hop-bob);if(o.lean)c.rotate(o.lean);c.lineCap='round';c.lineJoin='round';
 const leg=(a,dx)=>{c.strokeStyle='#182338';c.lineWidth=8.4;c.beginPath();c.moveTo(dx,-36);const kx=dx+Math.sin(a)*17,ky=-36+Math.cos(a)*17;c.lineTo(kx,ky);const b=a-Math.max(0,-Math.sin(a))*.0+(a<0?.0:-.25*Math.abs(sw));c.lineTo(kx+Math.sin(b)*17,ky+Math.cos(b)*17);c.stroke();c.strokeStyle='#0b1220';c.lineWidth=7;c.beginPath();c.moveTo(kx+Math.sin(b)*17,ky+Math.cos(b)*17);c.lineTo(kx+Math.sin(b)*17+6,ky+Math.cos(b)*17);c.stroke()};
 const arm=(a,b,z)=>{const X=z*9.5,Y=-65,ex=X+Math.sin(a)*15,ey=Y+Math.cos(a)*15,hx=ex+Math.sin(b)*15,hy=ey+Math.cos(b)*15;c.strokeStyle=co;c.lineWidth=7.6;c.beginPath();c.moveTo(X,Y);c.lineTo(ex,ey);c.lineTo(hx,hy);c.stroke();c.fillStyle=sk;c.beginPath();c.arc(hx,hy,4.6,0,7);c.fill();return[hx,hy]};
 const aB=o.aB||[-sw*.7,-sw*.7+.3],aF=o.aF||[sw*.7,sw*.7+.4];
 arm(aB[0],aB[1],-1);leg(-sw*.62,-4);leg(sw*.62,4);
 const g=c.createLinearGradient(-14,0,14,0);g.addColorStop(0,co);g.addColorStop(1,'rgba(255,255,255,.16)');c.fillStyle=co;c.beginPath();c.moveTo(-11,-70);c.quadraticCurveTo(0,-76,11,-70);c.lineTo(14,-32);c.quadraticCurveTo(0,-27,-14,-32);c.closePath();c.fill();c.fillStyle=g;c.fill();
 c.fillStyle='#f1ead9';c.beginPath();c.moveTo(1,-72);c.lineTo(8,-71);c.lineTo(5,-58);c.closePath();c.fill();
 c.fillStyle=sk;c.beginPath();c.arc(1,-83,11.6,0,7);c.fill();const bl=((o.t||0)*.6+rnd(x|0)*3)%3<.12;c.fillStyle='#1a1410';for(const e of[1.5,8]){c.beginPath();c.ellipse(e,-84,1.5,bl?.4:2.1,0,0,7);c.fill()}
 c.strokeStyle='#1a1410';c.lineWidth=1.5;c.beginPath();o.sad?c.arc(5,-74,3.4,Math.PI*1.15,Math.PI*1.85):c.arc(5,-79.4,o.joy?4.4:3.4,.3,Math.PI-.3);c.stroke();
 const ht=o.hat??(o.i||0)%3;if(ht!==-1){c.fillStyle=['#1b2436','#3a2a20','#22384a'][ht%3];if(ht%3==0){c.beginPath();c.arc(1,-90,10,Math.PI,0);c.fill();rr(-13,-91.5,28,3.6,2);c.fill()}else if(ht%3==1){c.beginPath();c.ellipse(1,-92,12.5,6,-.08,0,7);c.fill();rr(5,-92,14,3.4,2);c.fill()}else{rr(-8,-108,18,18,2);c.fill();rr(-13,-92.5,28,3.8,2);c.fill();c.fillStyle=G;c.fillRect(-8,-95.5,18,3)}}
 else{c.fillStyle=o.hair||'#1d1512';c.beginPath();c.arc(0,-87,11.6,Math.PI*.92,Math.PI*2.02);c.fill()}
 const hF=arm(aF[0],aF[1],1);if(o.hold)o.hold(hF[0],hF[1]);c.restore()}
/* ---- a bale of cotton ---- */
function bale(x,y,s,r=0){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=16;c.shadowOffsetY=8;const g=c.createLinearGradient(0,-46,0,46);g.addColorStop(0,'#fffaf0');g.addColorStop(.6,'#eadfc8');g.addColorStop(1,'#b8a888');c.fillStyle=g;c.beginPath();
 for(let i=0;i<=40;i++){const a=i/40*Math.PI*2,q=Math.pow(Math.abs(Math.cos(a)),.32)*Math.sign(Math.cos(a)),w=Math.pow(Math.abs(Math.sin(a)),.32)*Math.sign(Math.sin(a)),n=1+.045*Math.sin(i*2.7);c.lineTo(q*70*n,w*44*n)}c.fill();c.shadowColor='transparent';
 c.fillStyle='rgba(255,255,255,.75)';for(let i=0;i<16;i++){c.beginPath();c.arc(-60+rnd(i+3)*120,-34+rnd(i+40)*62,4+rnd(i+9)*6,0,7);c.fill()}c.strokeStyle='#8a6b45';c.lineWidth=5;for(const q of[-36,0,36]){c.beginPath();c.moveTo(q,-44);c.quadraticCurveTo(q+4,0,q,44);c.stroke()}c.restore()}
/* ---- a price board whose number turns over ---- */
function board(x,y,s,name,o){const w=290*s,h=(o.name===0?150:200)*s;c.save();c.translate(x,y);if(o.pulse)c.scale(1+.07*o.pulse,1+.07*o.pulse);if(o.glow){c.shadowColor=o.col;c.shadowBlur=60*o.glow}
 c.fillStyle='#3a2a1c';rr(-w/2-9*s,-h/2-9*s,w+18*s,h+18*s,20*s);c.fill();c.shadowColor='transparent';const g=c.createLinearGradient(0,-h/2,0,h/2);g.addColorStop(0,'#1f3150');g.addColorStop(1,'#0c1730');c.fillStyle=g;rr(-w/2,-h/2,w,h,14*s);c.fill();c.strokeStyle=o.col;c.lineWidth=3*s;c.stroke();
 tx(name,0,-h/2+36*s,27*s,'#c9d6ec',{f:'"Inter"',ls:.1});const f=o.f??1,ny=26*s;c.save();c.beginPath();c.rect(-w/2,-h/2+58*s,w,h-62*s);c.clip();c.translate(0,ny);
 if(f<1){tx(o.from,0,-f*120*s,112*s,'',{g:o.g})}tx(o.to,0,(1-f)*120*s,112*s,'',{g:o.g});c.restore();c.restore()}
/* ---- sky, sea, ships ---- */
const ST=[...Array(150)].map((_,i)=>[rnd(i)*W,rnd(i+300),.6+rnd(i+500)*1.6,rnd(i+800)*6]);
function sky(t,o={}){const h=o.h??SY,g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,o.a||'#040b1c');g.addColorStop(.55,o.b||'#0c2246');g.addColorStop(1,o.c||'#27506f');c.fillStyle=g;c.fillRect(-W*.1,-H,W*1.2,H+Math.max(h,0)+60);
 for(const[x,y,r,p]of ST){const Y=y*h*.92;if(Y<0)continue;c.fillStyle=`rgba(236,240,255,${(.25+.35*(.5+.5*Math.sin(t*1.7+p)))*(1-y*.6)*(o.st??1)})`;c.beginPath();c.arc(x,Y,r,0,7);c.fill()}}
const wv=(x,t,l)=>Math.sin(x*.0052/U+t*(1.1-l*.12)+l*1.9)*9*U+Math.sin(x*.0127/U-t*1.4+l)*4.5*U;
function sea(t,y,bot=H,o={}){for(let l=0;l<5;l++){const y0=y+(l*l*7+l*14)*U;if(y0>bot+20)break;const g=c.createLinearGradient(0,y0,0,y0+420*U);g.addColorStop(0,['#2f6b86','#235a76','#1a4865','#123853','#0c2a43'][l]);g.addColorStop(1,l==4?'#050f22':'#0a2038');c.fillStyle=g;c.globalAlpha=(o.al??1)*(l?1:.96);c.beginPath();c.moveTo(-60,bot+20);for(let x=-60;x<=W+60;x+=16)c.lineTo(x,y0+wv(x,t,l));c.lineTo(W+60,bot+20);c.fill();
  c.strokeStyle=`rgba(190,232,242,${.34-.06*l})`;c.lineWidth=2.2;c.beginPath();for(let x=-60;x<=W+60;x+=16)c.lineTo(x,y0+wv(x,t,l));c.stroke()}
 for(let i=0;i<34;i++){const x=((rnd(i)*W*1.1+t*14*(i%2?1:-1))%(W*1.1)+W*1.1)%(W*1.1)-W*.05,yy=y+(16+rnd(i+60)*170)*U;if(yy>bot)continue;c.fillStyle=`rgba(251,220,154,${.05+.22*Math.max(0,Math.sin(t*2+i*1.7))})`;rr(x,yy,(24+rnd(i+90)*44)*U,2.6,2);c.fill()}c.globalAlpha=1}
function ship(x,y,s,t,o={}){const d=o.d||1,n=o.fun||2;c.save();c.translate(x,y+Math.sin(t*1.5)*4*s);c.rotate(Math.sin(t*1.15)*.018);
 for(let f=0;f<n;f++)for(let i=0;i<9;i++){const a=(t*.62+i/9+f*.23)%1,fx=(n==2?[-24,44][f]:-96+f*62)*s;c.fillStyle=`rgba(214,224,238,${.34*(1-a)*Math.min(1,a*6)})`;c.beginPath();c.arc(d*fx-d*a*190*s+Math.sin(i*3+a*4)*8*s,-138*s-a*96*s,(8+a*38)*s,0,7);c.fill()}
 c.scale(d*s,s);const L=n>2?200:150;c.strokeStyle='#c7b48b';c.lineWidth=4;for(const m of n>2?[-150,-66,60,146]:[-92,96]){c.beginPath();c.moveTo(m,-46);c.lineTo(m,-172);c.stroke();c.strokeStyle='rgba(199,180,139,.4)';c.lineWidth=1.6;c.beginPath();c.moveTo(m,-170);c.lineTo(m-44,-42);c.moveTo(m,-170);c.lineTo(m+44,-42);c.stroke();c.strokeStyle='#c7b48b';c.lineWidth=4}
 for(let f=0;f<n;f++){const fx=n==2?[-24,44][f]:-96+f*62;c.fillStyle='#d8a24a';rr(fx-11,-128,22,84,4);c.fill();c.fillStyle='#141d2e';rr(fx-12,-134,24,20,4);c.fill()}
 c.fillStyle='#e9ddc2';rr(-L*.62,-64,L*1.24,26,6);c.fill();c.fillStyle='#fbdc9a';for(let i=0;i<9;i++){c.globalAlpha=.7+.3*Math.sin(t*3+i);rr(-L*.55+i*L*.13,-57,9,11,2);c.fill()}c.globalAlpha=1;
 const g=c.createLinearGradient(0,-42,0,20);g.addColorStop(0,'#243a5c');g.addColorStop(.62,'#101d35');g.addColorStop(.63,'#8c3a34');g.addColorStop(1,'#5d2420');c.fillStyle=g;c.beginPath();c.moveTo(-L-16,-46);c.lineTo(L+44,-50);c.quadraticCurveTo(L+16,-10,L-6,20);c.lineTo(-L+14,20);c.quadraticCurveTo(-L-10,-10,-L-16,-46);c.fill();c.strokeStyle=G;c.lineWidth=3;c.beginPath();c.moveTo(-L-14,-38);c.lineTo(L+36,-41);c.stroke();
 c.save();c.translate(8,-14);c.fillStyle='#0c1629';c.beginPath();c.arc(0,0,43,Math.PI,0);c.fill();c.rotate(t*4.4);c.strokeStyle='#cfa65a';c.lineWidth=5;for(let i=0;i<8;i++){c.rotate(Math.PI/4);c.beginPath();c.moveTo(0,8);c.lineTo(0,36);c.stroke()}c.lineWidth=4;c.beginPath();c.arc(0,0,32,0,7);c.stroke();c.restore();
 c.fillStyle='rgba(230,246,250,.8)';for(let i=0;i<7;i++){const a=(t*1.6+i/7)%1;c.globalAlpha=(1-a)*.8;c.beginPath();c.arc(8-a*70,14-Math.sin(a*3)*14,5+a*7,0,7);c.fill()}c.globalAlpha=1;c.restore()}
/* ---- a harbour: warehouses, lamps, a pier with people on it ---- */
const DY=SY-64*U;
function port(side,t,lit,dy=0){const L=side<0;c.save();if(!L){c.translate(W,0);c.scale(-1,1)}c.translate(0,dy);const D=DW,y=DY;
 const bl=[[-10,.26,190],[.25*D,.24,262],[.5*D,.2,168]];bl.forEach(([x,w,h],i)=>{const ww=w*D+8,hh=h*U;const g=c.createLinearGradient(0,y-hh,0,y);g.addColorStop(0,L?'#1b2f50':'#2b2a44');g.addColorStop(1,'#0d1930');c.fillStyle=g;c.beginPath();c.moveTo(x,y);c.lineTo(x,y-hh);c.lineTo(x+ww/2,y-hh-44*U);c.lineTo(x+ww,y-hh);c.lineTo(x+ww,y);c.fill();
  const nx=Math.max(2,Math.floor(ww/(38*U))),ny=Math.floor(hh/(48*U));for(let a=0;a<nx;a++)for(let b=0;b<ny;b++){const on=lit*(rnd(a*7+b*13+i*31+(L?0:99))>.32?1:.12)*(.86+.14*Math.sin(t*2.4+a+b*3));c.fillStyle=`rgba(${L?'251,214,140':'255,196,120'},${.07+.85*on})`;rr(x+(a+.5)*ww/nx-8*U,y-hh+(b*46+22)*U,16*U,23*U,3);c.fill()}});
 c.fillStyle='#4a3727';c.fillRect(-20,y,D+20,17*U);c.fillStyle='#6d5239';c.fillRect(-20,y,D+20,6*U);c.fillStyle='#33261a';for(let x=16;x<D;x+=62*U)c.fillRect(x,y+15*U,14*U,120*U);
 const lx=D-26*U;c.strokeStyle='#0b1426';c.lineWidth=6*U;c.beginPath();c.moveTo(lx,y);c.lineTo(lx,y-132*U);c.stroke();if(lit>0)glow(lx,y-140*U,120*U,'251,214,140',.55*lit);c.fillStyle=lit>.4?'#ffe9b8':'#3b4a66';c.beginPath();c.arc(lx,y-140*U,11*U,0,7);c.fill();
 c.restore()}
/* Parity's mark */
const TILE=[[29,32,'#1d4068','40 40 78 40'],[206,32,'#5d9aa8','40 40 40 12'],[29,206,'#9ab69d','40 12 40 40'],[206,206,'#e7bc65','78 40 40 40']];
function mark(x,y,size,p){const k=size/343;TILE.forEach(([a,b,co,r],i)=>{const q=bk(cl(p*1.6-i*.14));if(q<=0)return;c.save();c.globalAlpha=cl(q*2);c.translate(x+(a+83-200)*k+(i%2?1:-1)*(1-q)*260,y+(b+82-203)*k+(i<2?-1:1)*(1-q)*200);c.rotate((1-q)*1.2);c.fillStyle=co;const R=r.split(' ').map(v=>v*k);c.beginPath();c.roundRect(-83*k,-82*k,166*k,164*k,R);c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=30;c.fill();c.restore()})}
function markHTML(size){const k=size/343;return TILE.map(([x,y,co,r],i)=>`<i style="position:absolute;left:${(x-29)*k}px;top:${(y-32)*k}px;width:${166*k}px;height:${164*k}px;background:${i?co:NV};border-radius:${r.split(' ').map(v=>v*k+'px').join(' ')}"></i>`).join('')}
