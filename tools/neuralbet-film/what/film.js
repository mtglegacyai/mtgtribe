/* Page 1, What Is Neural Bet? One night on black water, one camera, every move on the word it belongs to (times: neuralbet/_build/voice/what.json).
   Her subtitles lie on the lowest fifth of the picture: nothing important goes there. */
const TX=wd(4.7,2.85),TZ=-1.7,PX=[wd(-3.4,-1.85),0,wd(3.3,3.4)],PS=1.72,CX=[wd(3.5,1.95),0,wd(2.6,2.7)],CS=wd(1,.84),GX=[13,0,0],TR=[0,1.62,4.6],LEN=wd(6.2,3.9),Q=[0,9.7,-2],GAPX=(-.5+.495)*LEN;
/* the shots: [when it leaves the last one, how long the flight takes, where the eye is, what it looks at, how wide, how far it creeps in while it stays] */
const SH=[[0,0,[.5,2.3,6.9],[0,2.15,3.4],.5,0],
 [1.32,1.15,wd([-2.6,2.6,11.3],[-1.9,2.7,12.6]),[0,2.62,0],wd(.5,.62),.05],
 [4.15,1.25,wd([1.6,4.0,16.6],[1.0,4.3,18.2]),wd([0,2.5,0],[0,2.95,0]),wd(.5,.62),.10],
 [11.05,1.05,wd([1.0,2.7,12.6],[.5,3.0,13.6]),wd([-1.7,1.95,1.6],[-.98,2.05,1.6]),wd(.5,.62),.05],
 [14.75,1.15,wd([-1.6,8.7,8.9],[-1.2,8.9,9.6]),wd([0,9.05,-2],[0,8.95,-2]),wd(.52,.64),.05],
 [18.9,1.15,wd([-1.6,3.5,11.6],[-1.9,3.8,12.6]),wd([-TX+.55,2.78,TZ+1.2],[-TX+.1,2.75,TZ+.8]),wd(.5,.62),.05],
 [28.4,1.15,wd([1.6,3.5,11.6],[1.9,3.8,12.6]),wd([TX-.55,2.78,TZ+1.2],[TX-.1,2.75,TZ+.8]),wd(.5,.62),.05],
 [37.0,1.15,wd([-1.2,3.0,13.9],[-.8,3.1,13.9]),wd([0,1.88,4.6],[0,1.95,4.6]),wd(.5,.62),.05],
 [43.05,1.1,wd([1.0,5.4,17.4],[.6,6.0,19.4]),wd([0,2.35,1.6],[0,2.35,1.6]),wd(.5,.62),.05],
 [47.75,1.1,wd([.7,2.5,9.3],[.6,2.7,11.0]),[GAPX,2.0,4.6],wd(.5,.62),.10],
 [53.65,1.05,wd([-4.6,2.7,12.2],[-3.0,3.0,13.8]),wd([-1.7,1.85,1.8],[-.75,1.95,1.8]),wd(.5,.62),.05],
 [56.75,1.1,wd([.8,3.3,14.9],[.5,3.6,16.2]),wd([.1,2.0,2.0],[.05,2.15,2.0]),wd(.5,.62),.05],
 [62.9,1.05,wd([1.0,2.5,13.2],[1.1,2.8,14.2]),wd([CX[0]-1.75,1.75,CX[2]+.4],[CX[0]-.05,2.35,CX[2]+.4]),wd(.5,.62),.06],
 [66.7,1.15,wd([12.2,2.5,9.6],[12.5,3.1,13.6]),wd([13,2.0,0],[13,2.95,0]),wd(.5,.62),.05],
 [70.4,1.2,wd([1.5,2.7,10.6],[1.0,2.9,12.6]),wd([0,2.2,.4],[0,2.25,.4]),wd(.5,.62),.05],
 [73.85,1.1,wd([0,2.5,11.6],[0,2.6,12.8]),wd([0,2.25,.4],[0,2.3,.4]),wd(.5,.62),.05],
 [79.0,1.3,wd([0,2.6,12.2],[0,2.9,14.2]),wd([0,2.62,0],[0,3.0,0]),wd(.5,.62),.04],
 [82.9,.01,wd([-.8,4.3,14.4],[-.5,4.3,14.6]),wd([0,2.35,3.4],[0,2.35,3.4]),wd(.5,.62),.04],
 [96.8,.01,wd([.8,4.3,14.4],[.5,4.3,14.6]),wd([0,2.35,3.4],[0,2.35,3.4]),wd(.5,.62),.04]];
const camAt=t=>{let e,a,f;for(let i=0;i<SH.length;i++){const s=SH[i],u=i?s5(P(t,s[0],s[1])):1;if(u<=0)break;const T0=s[0],T1=i+1<SH.length?SH[i+1][0]+SH[i+1][1]:111.3,k=1-s[5]*cl((t-T0)/(T1-T0)),d=.42*(1-abs(P(t,T0,T1-T0)-.5)),w=sin(t*.55)*.22,at=s[3],E=[at[0]+(s[2][0]-at[0])*k+w,at[1]+(s[2][1]-at[1])*k+sin(t*.41)*.08,at[2]+(s[2][2]-at[2])*k];if(!i){const z=o3(P(t,-.2,1.6));E[2]=lp(5.7,8.6,z);E[0]=lp(-.55,.35,ss(P(t,-.2,1.7)));E[1]=lp(2.32,2.25,z)}
  if(u>=1){e=E;a=at;f=s[4]}else{const D=hypot(E[0]-e[0],E[2]-e[2]);e=V.lp(e,E,u);a=V.lp(a,at,u);f=lp(f,s[4],u);e[1]+=sin(u*PI)*min(1.2,D*.07)}}return[e,a,f]};
/* the film's own end is over at C1; the two extra answers start at C1 and C2, their first word at A1 and A2 */
const C1=82.9,C2=96.8,A1=82.992,A2=97.013;
/* a ticket that turns once round and comes back with another price */
const tick=(k,p,s,o)=>{const{t}=o;let txt=o.txt,st=0,on=1,ry=0;for(const[a,x,q]of o.turn||[]){const u=P(t,a,.62);if(u>0){ry=2*PI*s5(u);if(u>.5){txt=x;st=q;on=ss(P(t,a+.31,.4))}}}G.save();G.t(...p);G.s(s);G.ry((o.ry||0)+ry);if(o.rz)G.rz(o.rz);G.rx(o.rx||0);ticket(k,txt,{st,on,gw:o.gw??1});G.restore()};
/* what the two screens show */
const ask=(t,o={})=>{G.save();G.t(-.70,.02,.16);G.ry(sin(t*1.3)*.4);btc(.27*(1+.12*(o.hot||0)));G.restore();word3('HIGHER',.22,.26,.08,0,{m:mm(letters,{es:.6+.8*(o.hot||0)})});word3('IN 15 MIN?',.155,.26,-.26,0,{m:mm(letters,{es:.5+.8*(o.hot||0)})})};
const answer=(t,a,d)=>{const u=pop(t,a);G.save();G.s(max(.01,u));G.save();G.t(-.48,0,0);const c=d>0?GRNW:mm(GRNW,{c:'#ff6b7c',e:'#ff4d63'});G.rz(d>0?0:PI);G.sh('arr',()=>[[[[0,.46],[-.40,.02],[-.17,.02],[-.17,-.42],[.17,-.42],[.17,.02],[.40,.02]]]],.12,.03,c);G.restore();G.t(.42,0,0);for(const[p,q]of[[[-.28,.02,.02],[-.07,-.22,.02]],[[-.07,-.22,.02],[.33,.27,.02]]])G.rod(p,q,.055,gem('#ffffff',1.5));G.restore()};
const screen=(t,side)=>{const L=side<0;const w=1.86,h=1.15;
 if(t>43.4&&t<54)return answer(t,L?43.6:43.82,1);
 if(L&&t>24.2&&t<30){return t<26.8?way(ss(P(t,24.4,1.7)),1,w,h):way(ss(P(t,26.85,1.0)),-1,w,h)}
 if(!L&&t>34.6&&t<44)return way(ss(P(t,34.9,1.6)),-1,w,h);
 ask(t,{hot:side>0?pu(t,33.2,1.1):0})};
/* the tray that holds exactly one dollar: 48 parts, 49 parts, and what is left between them */
const tray=(t)=>{const y0=rise(t,37.05,53.5,4.6);if(y0<-4.5)return;G.save();G.t(TR[0],TR[1]+y0,TR[2]);const h=.98,d=.82,a=s5(P(t,38.62,.62)),b=s5(P(t,40.42,.62)),pay=ss(P(t,46.45,.5)),dim=1-.8*pay,far=wd(6,4);
 G.save();G.t(0,-h/2-.11,0);G.box(LEN+.34,.14,d+.30,.05,{c:'#0c1430',r:.14,k:.05,cc:1});for(let i=0;i<=20;i++){G.save();G.t((i/20-.5)*LEN,-.005,d/2+.152);G.box(.016,i%2?.05:.09,.012,0,gem(i%10?'#7f93d6':'#ffffff',i%10?.8:1.4));G.restore()}for(const s of[-1,1]){G.save();G.t(s*(LEN/2+.10),.62,0);G.box(.10,1.22,d+.16,.04,{c:'#cfd9ff',r:.12,cc:1,e:'#9fb4ff',es:.16});G.restore()}G.restore();
 for(const[s,n,f,u,k,mt,e]of[[-1,48,'YES',a,'48¢',{c:'#0aa896',r:.15,mt:.35,cc:1},C.teal],[1,49,'NO',b,'49¢',{c:'#6a3df0',r:.15,mt:.35,cc:1},C.vio]]){if(u<=0)continue;const w=n/100*LEN,x=s*(LEN/2-w/2);const lit=s<0?1+1.6*pay:dim;G.save();G.t(x+s*(1-u)*far,0,0);G.box(w-.012,h,d,.06,{...mt,e,es:.16*lit});const c={c:'#ffffff',r:.3,cc:.6,e:'#ffffff',es:.55*(s<0?1+.6*pay:max(.25,dim))};G.t(0,0,d/2+.03);const lb=1-ss(P(t,49.7,.4));if(lb>.02){G.s(lb);G.save();G.t(0,.18,0);G.word(f,.20,.05,c);G.restore();G.save();G.t(0,-.34,0);G.word(k,.40,.07,c);G.restore()}G.restore()}
 const gx=GAPX,gw=.03*LEN,on=ss(P(t,38.05,.5)),fee=s5(P(t,50.05,.8)),gn=ss(P(t,52.3,.55)),H=h*.96,fh=.58*H;
 if(on>0){/* the light in the gap: first white gold, then the exchanges' part, then what is left */const g0=mixc('#fff4d8','#19ff94',gn);G.save();G.t(gx,H/2-(H-fh*fee)/2,0);G.box(gw*.86,(H-fh*fee)*.985,d*.9,.012,gem(g0,(1.1+.2*sin(t*5))*on));G.restore();if(fee>0){G.save();G.t(gx,-H/2+fh*fee/2,0);G.box(gw*.86,fh*fee*.985,d*.9,.012,gem('#ff8f3d',.9));G.restore()}
  G.save();G.t(gx,h/2+.62,-.05);G.quad(gw*3.0,1.7,{tx:beam(),un:1,ad:1,c:hex(g0),es:.42*on*(1-.5*P(t,48,1)),ns:1});G.restore();G.light([gx,.5,.9],1.3,g0,1.1*on)}
 /* the sum, word by word */const S=[['48¢',39.0,TEALW],['+',40.36,letters],['49¢',40.86,VIOW],['=',41.56,letters],['97¢',41.72,letters]],fs=wd(.50,.365),gp=wd(.20,.12),gone=ss(P(t,43.1,.6));let W0=-gp;for(const q of S)W0+=G.wordW(q[0],fs)+gp;let x=-W0/2;for(const[s,a0,mt]of S){const w=G.wordW(s,fs),u=pop(t,a0,.4)*(1-gone);if(u>.01)word3(s,fs*u,x+w/2,wd(-1.40,-1.36)+fs*.5*(1-u),d/2+.1,{m:s=='97¢'?mm(letters,{es:.26}):mt});x+=w+gp}
 /* one whole dollar */const tl=ss(P(t,37.6,.5))*(1-ss(P(t,46.2,.4)));if(tl>.02){const ry=h/2+.40;G.save();G.t(0,ry,d/2-.12);G.s(tl);G.box(1.16,.46,.10,.08,{c:'#0c1638',r:.16,cc:1,e:'#7a93ff',es:.10});G.restore();word3('$1.00',.26*tl,0,ry-.13,d/2,{m:mm(letters,{es:.26})});for(const s of[-1,1]){G.rod([s*.62,ry,d/2],[s*LEN/2,ry,d/2],.013*tl,gem('#9fb4ff',1.3));G.rod([s*LEN/2,ry-.13,d/2],[s*LEN/2,ry+.13,d/2],.013*tl,gem('#9fb4ff',1.3))}}
 /* 3 cents, seen close */const c3=pop(t,48.35)*(1-ss(P(t,53.5,.4)));if(c3>.01){word3('3¢',.40*c3,gx,h/2+.17,.1,{m:mm(letters,{es:.26})})}
 const q1=pop(t,50.2),q2=pop(t,52.62);if(q1>.01){G.rod([gx-gw*.4,-H/2+fh*.55,d/2+.10],[gx-.42,-H/2+fh*.55,d/2+.16],.012,gem('#ff8f3d',1.4));G.save();G.t(gx-.46-.42,-H/2+fh*.55,d/2+.16);G.s(q1);G.box(.88,.34,.10,.05,{c:'#2a1408',r:.2,cc:1,e:'#ff8f3d',es:.10});G.t(0,-.085,.07);G.word('FEES',.17,.04,{c:'#ffd9b8',r:.3,e:'#ff9a4d',es:.8});G.restore()}
 if(q2>.01){const yy=-H/2+fh+(H-fh)*.5;G.rod([gx+gw*.4,yy,d/2+.10],[gx+.42,yy,d/2+.16],.012,gem('#19ff94',1.4));G.save();G.t(gx+.46+.42,yy,d/2+.16);G.s(q2);G.box(.88,.34,.10,.05,{c:'#04261a',r:.2,cc:1,e:'#19ff94',es:.12});G.t(0,-.085,.07);G.word('GAIN',.17,.04,{c:'#c9ffe6',r:.3,e:'#3dffab',es:.8});G.restore()}
 /* one of the two pays */const p1=P(t,46.62,.55)*(1-ss(P(t,48.0,.4)));if(p1>0){const x=-LEN*wd(.36,.26),y=lp(.4,wd(.80,.90),o3(p1));word3('$1.00',wd(.80,.62)*bk(p1),x,y,.3,{m:mm(TEALW,{c:'#ffffff',e:'#a8fff4',es:.9})});glow(x,y+.3,0,2.0,C.teal,.7*p1)}G.restore()};
/* you, on your own island */
/* the platform comes up first, then the person pops up on it: never a head alone on the water */
const you=(t)=>{const in1=t<13,a=in1?-.75*(1-s5(P(t,11.02,.4))):t<30?rise(t,0,14.9,3.4):rise(t,53.2,66.4,3.4),big=in1?pop(t,11.4,.5):1;if(a<-3.3||in1&&t<11.0)return;const rel=t>53,lie=ss(P(t,56.0,.55))*(1-ss(P(t,57.1,.6)));G.save();G.t(PX[0],a,PX[2]);isle(1.12,C.gold,.16,1.7);G.t(0,.16,0);G.ry(rel?lp(.55,.5,lie):.62);if(big<.02){G.restore();return}G.s(PS*big);
 if(rel){/* his chair */const ch={c:'#22306a',r:.5,k:.05,cc:.35};G.save();G.t(0,.27,-.08);G.box(.86,.22,.72,.09,ch);G.t(0,.36,-.36);G.rx(-.22-.12*lie);G.box(.84,.84,.18,.09,ch);G.restore();for(const s of[-1,1]){G.save();G.t(.46*s,.42,-.05);G.box(.13,.14,.66,.06,ch);G.restore()}}
 const give=t<30?pu(t,11.55,1.2):pu(t,54.35,.8)+pu(t,57.4,2.2),take=t<30?ss(P(t,13.2,.4)):ss(P(t,55.0,.3))*(1-ss(P(t,55.7,.4)))+ss(P(t,61.4,.4))*(1-ss(P(t,65,.5)));let aL=null,aR=null;const hand=[.30,.62,.36];if(give>0)aR=V.lp([.285,.02,.05],hand,min(1,give*1.6));if(take>0){aR=V.lp([.285,.02,.05],[.22,.58,.38],take);aL=V.lp([-.285,.02,.05],[-.22,.58,.38],take)}
 if(rel&&!give&&!take){aL=[-.36,.20,.24];aR=[.36,.20,.24]}if(lie>0){aL=V.lp(aL||[-.3,.1,.1],[-.27,.90,-.10],lie);aR=V.lp(aR||[.3,.1,.1],[.27,.90,-.10],lie)}
 man({...YOU,t,sit:rel?1:0,back:rel?.10+.20*lie:0,aL,aR,face:(t>13.4&&t<30)||t>55?'joy':t<12?'wow':'joy',hop:t<30?pu(t,13.62,.45)*.14:0,head:[t<30?.12:.18+.1*sin(t*.7),lie?-.12:0]});G.restore()};
const handY=t=>[PX[0]+wd(.75,.62),(t>53?1.35:2.0),PX[2]+.55];
window.INFO={T:111};
window.MTG='';window.PREP=async()=>{if(window.FACE){const im=new Image();im.src=window.FACE;await im.decode();T('face',512,512,(x,w)=>{x.drawImage(im,0,0,w,w)})}else T('face',512,512,(x,w)=>{x.fillStyle='#8a5534';x.fillRect(0,0,w,w)})};
window.R=t=>{G.begin();const c=camAt(t),c0=camAt(t-1/30),fast=V.ln(V.sub(c[0],c0[0]))>.012;G.cam(c[0],c[1],c[2],LIFT,fast&&t>.05?c0:null);G.floor(0,{r:.16,c:'#02030a',k:.10});
 const X=t>=C1,XN=t>=C2,far=t>66.9&&t<71.2,sky=t>15.2&&t<19.4;
 /* ---- the coin that opens ---- */
 const oh=t<3?1:0,cb=ss(P(t,74.0,.9))*(X?0:1),bh=X?0:s5(P(t,78.95,.85)),shut=X?0:kf(t,[[79.55,0],[80.12,1]])**2;if(oh||cb>0){const gp=t<3?kf(t,[[.60,0],[1.0,.012],[1.22,.05],[2.1,2.9]]):lp(lp(lp(4.5,wd(1.75,1.30),cb),wd(2.6,1.85),bh),0,shut),R0=1.25,z=t<3?3.4:lp(1.0,-1.0,bh),S=t<3?1:lp(wd(1.30,1.02),wd(1.44,1.66),bh),R1=R0*S,jolt=X?0:pu(t,80.12,.45),y=t<3?2.15:lp(2.2,wd(2.28,2.62),bh);
  for(const[s,mt]of[[-1,M.teal],[1,M.vio]]){const x0=R1*(2*.48-1),x1=R1*(2*.51-1),nr=shut>.0;G.save();G.t(s*gp,y,z);G.s(1+.05*jolt);G.ry(t<3?-s*.9*ss(P(t,1.25,.9)):(s*lp(-1.4,-.42,cb)+sin(t*1.4)*.05)*(1-shut)+(shut>=1?sin((t-80.12)*1.1)*.10:0));if(s<0)coin(R1,mt,-R1,nr?-.012*R1:x0);else coin(R1,mt,nr?.012*R1:x1,R1);G.restore()}
  /* it is whole again: light runs round its edge, and stays */if(shut>0){const f=pu(t,80.10,.9),st=ss(P(t,80.12,.5));glow(0,y,z-.4,R1*1.9,'#bfe6ff',.38*f+.16*st);glow(-R1*.7,y,z-.5,R1*1.3,C.teal,.30*st);glow(R1*.7,y,z-.5,R1*1.3,C.vio,.30*st);if(f>0)for(let i=0;i<26;i++){const a=i/26*2*PI+rnd(i)*.2,q=o3(P(t,80.12,.55+.5*rnd(i+7))),d=R1*(1.0+q*(.55+.5*rnd(i+3)));glow(cos(a)*d,y+sin(a)*d,z+.2,.16+.12*rnd(i+5),i%3?i%2?C.teal:C.vio:C.gold,(1-q)*1.4)}}
  if(t<3){const k=ss(P(t,.30,.6))*(1-P(t,1.35,.35));glow(0,2.15,3.2,1.7,'#bfe6ff',.45*k);G.save();G.t(-.006,2.15,3.36);G.box(.038+gp*1.5,2.36,.04,0,{...gem('#eafcff',2.2*k*(1-P(t,1.1,.35))),a:1-P(t,1.05,.35)});G.restore()}}
 /* ---- the robot in its telephone ---- */
 if(!sky&&!far){const py=X?-6:t<37?0:rise(t,30,37.2,5.6)+0;const ph=t<37.3?0:t<53?rise(t,30,37.0,6):t<67?rise(t,53.2,56.5,6):0;G.save();G.t(0,ph,-1.15);if(ph>-5.8&&(X||t<80))G.t(0,X?0:-7*s5(P(t,78.85,.95)),0),phone(lp(.62,.24,ss(P(t,4.3,1))));G.restore();
  let o={look:[sin(t*.7)*.14,.02],face:'eyes'},pos=[0,2.18,0],sc=1.06,back=t>=37&&t<53.4;if(X){pos=[0,wd(3.5,3.85),.2];sc=.95}
  if(t<4.4){o.face=t>1.9?'joy':'eyes';o.look=[lp(0,.18,ss(P(t,2.6,.6))),0];const w=ss(P(t,2.0,.3))*(1-ss(P(t,3.7,.4)));o.aR=[lp(.86,1.08,w),lp(-.98,-.34+sin(t*11)*.16*w,w),lp(.12,.35,w)]}
  else if(t<11.2){const y=ss(P(t,6.7,.3)),n=ss(P(t,7.3,.3));o.look=[t<7.2?-.42*y:t<8.2?.42*n:0,.06];o.face=t>9.3?'joy':'eyes';o.aL=[lp(-.86,-1.12,y),lp(-.98,-.62,y),.45*y+.12];o.aR=[lp(.86,1.12,n),lp(-.98,-.62,n),.45*n+.12];pos[1]+=pu(t,5.9,.45)*.35;o.sq=pu(t,6.3,.2)*.05}
  else if(t<15){o.look=[-.45,.12];const w=ss(P(t,11.9,.3));o.aL=[lp(-.86,-1.05,w),lp(-.98,-.70,w),.55*w+.12];o.face=t>12.5?'joy':'eyes'}
  else if(t<29)o.look=[-.6,.05];else if(t<37.3)o.look=[.6,.05];
  else if(t<53.4){o.look=[0,.30];o.face=t>46.8&&t<48||t>52.3?'joy':t>38.1&&t<39.6?'wow':'eyes';{const a=s5(P(t,46.25,.9));pos=[lp(0,wd(1.85,1.22),a),lp(wd(3.05,3.2),wd(2.75,3.0),a),1.2];o.look=[lp(0,-.5,a),.30]}}
  else if(t<66.9){pos[1]+=rise(t,30,62.55,6);const k=t*4.2;o.look=[sin(k*.5)*.35,.14];o.aL=[-1.0,-.60+sin(k)*.22,.5];o.aR=[1.0,-.60+sin(k+2)*.22,.5]}
  else if(t<74){o.look=[sin(t*.9)*.2,.06];o.aL=[-1.10,-.72,.4];o.aR=[1.10,-.72,.4]}
  else if(!X){o.face='joy';o.look=[0,0];const w=ss(P(t,74.3,.3))*(1-ss(P(t,75.7,.4)))+ss(P(t,79.3,.35))*(1-ss(P(t,81.7,.5))),g=ss(P(t,75.9,.3))*(1-ss(P(t,78.6,.4)));o.aL=[lp(-.86,-1.10,g),lp(-.98,-.55,g),lp(.12,.55,g)];pos[1]+=pu(t,80.12,.5)*.2-.12*ss(P(t,79,.8));o.aR=[lp(.86,1.05,w),lp(-.98,-.28+sin(t*10)*.18*w,w),lp(.12,.45,w)];pos[1]+=pu(t,75.2,.5)*.22}
  else{o.look=[0,.34];o.face=t-(XN?A2:A1)>1.4?'joy':'eyes';pos[1]+=pu(t,(XN?A2:A1)+11.95,.5)*.25}
  G.save();G.t(...pos);G.s(sc);bot(t,o);G.restore();
  if(t<5.6){const u=pop(t,2.95,.55)*(1-ss(P(t,4.6,.6)));if(u>.01){G.save();G.t(wd(2.35,1.62),wd(3.75,4.05)+sin(t*2)*.06,1.1);G.s(u);G.ry(-.35+(1-u)*2);plane(.62);G.restore()}}
  if(t>53.4&&t<62.9){/* it works: two small tickets go round between its hands */for(let i=0;i<4;i++){const a=t*1.7+i*PI/2;G.save();G.t(sin(a)*1.6,1.30+cos(a)*.24,1.1+cos(a)*.35);G.s(.32*(1-ss(P(t,62.2,.6))));G.ry(sin(a)*.6);ticket(i%2?'NO':'YES','',{gw:0});G.restore()}}}
 /* ---- the two markets ---- */
 if(!far&&!sky&&!(t>49.2&&t<53.2)&&t>1.6){const y=t<10?rise(t,3.9,99,6.4):X?-9:t<66?rise(t,-9,56.55,6.4):rise(t,70.55,73.75,6.4);if(y>-6.3)for(const[s,n,cc]of[[-1,'POLYMARKET',C.teal],[1,'KALSHI',C.vio]]){const nr=(s<0&&t>29.8&&t<37)||(s>0&&t>20.3&&t<28.2);if(nr)continue;G.save();G.t(0,y,0);tower(t,{x:s*TX,z:TZ,ry:-s*.24,c:cc,n,slot:s<0?pu(t,6.5,.9)+pu(t,19.8,3.2):pu(t,7.1,.9)+pu(t,29.4,3.2),scr:()=>screen(t,s)});G.restore()}}
 /* one question, two tickets, less than one dollar */
 if(t>6.4&&t<11.9){const out=1-ss(P(t,11.0,.6)),tg=s5(P(t,9.75,.55));for(const[s,k,txt,a]of[[-1,'YES','48¢',6.72],[1,'NO','49¢',7.33]]){const u=s5(P(t,a,.62));if(u<=0)continue;const A=[s*TX*.97,1.5,TZ+1.1],B=wd([s*lp(2.35,1.16,tg),lp(2.35,1.05,tg),lp(2.2,4.2,tg)],[s*lp(1.35,.99,tg),1.35,4.6]);tick(k,fly(A,B,u,.6),max(.02,lp(.25,wd(1.12,.98),u)*out),{t,txt:'',ry:s*.16*(1-tg)+(1-u)*-s*2.4})}
  const q=pop(t,7.95)*(1-ss(P(t,9.3,.4)));if(q>.01){G.save();G.t(0,wd(4.75,6.15),1.4);G.s(q*1.1);G.box(2.5,.86,.16,.1,{c:'#101a40',r:.14,cc:1,e:'#7a93ff',es:.10});G.save();G.t(-.90,0,.26);G.ry(sin(t*2)*.4);btc(.25);G.restore();word3('1 QUESTION',.2,.32,-.1,.12,{});G.restore();for(const s of[-1,1])tube([[s*1.42,wd(4.75,6.15),1.4],[s*wd(2.35,1.36),wd(4.4,5.0),1.8],[s*wd(2.35,1.10),wd(3.3,2.35),wd(3.4,3.6)]],.018,gem(s<0?C.teal:C.vio,2*q))}
  const l=pop(t,9.45)*out;if(l>.01){word3('UNDER',.30*l,0,wd(5.05,6.42),1.5,{m:mm(letters,{es:.26})});const u=pop(t,9.82)*out;if(u>.01)word3('$1.00',.80*u,0,wd(4.02,5.46),1.5,{m:mm(letters,{es:.26})})}}
 /* ---- you lend, half of every gain is yours ---- */
 you(t);
 const lend=(a,n,to,o={})=>{for(let i=0;i<n;i++){const u=P(t,a+i*(o.d||.12),o.l||.72);if(u<=0||u>=1)continue;const p=fly(handY(t),to,ss(u),o.h||.9);G.save();G.t(...p);G.ry(t*5+i);G.rx(.3);usd(o.r||.24);G.restore();glow(...p,.5,'#4f9dff',.5)}};
 const RB=[-.55,1.35,.9];if(t>11&&t<15){lend(11.66,5,RB);const a=P(t,12.4,.4),cut=s5(P(t,12.72,.36)),L1=ss(P(t,13.2,.62)),mid=wd([-1.75,3.15,2.2],[-.55,3.35,2.6]);if(a>0){const R0=wd(.72,.70);for(const s of[-1,1]){const T1=s<0?[PX[0]+.86,2.30,PX[2]+.45]:[.05,1.45,1.35],p=V.lp([mid[0]+s*.26*cut,mid[1],mid[2]],T1,L1);p[1]+=sin(L1*PI)*.35;G.save();G.t(...p);G.s(bk(a)*lp(1,s<0?.74:.62,L1));G.ry(sin(t*2.2)*.2+(1-ss(a))*3);gain(R0,0,{only:s});G.restore();if(cut<1||s<0)glow(p[0]+s*.2,p[1],p[2]-.2,1.1,'#19ff94',.4*a)}}}
 /* ---- will Bitcoin be higher in 15 minutes? ---- */
 if(t>14.9&&t<20){G.save();G.t(Q[0],Q[1]+.25,Q[2]);const R0=1.18,u=bk(P(t,16.0,.6));glow(0,0,-1.2,4.6,'#ff9d2e',.30);if(u>.01){G.save();G.s(u);G.ry(lp(-5,0,s5(P(t,15.95,.9)))+sin(t*1.1)*.28);btc(R0);G.restore()}
  /* fifteen minutes, one mark for each */for(let i=0;i<15;i++){const a=PI/2-i/15*2*PI,v=P(t,17.62+i*.055,.18),b=P(t,15.4+i*.03,.3);if(b<=0)continue;G.save();G.rz(a);G.t(1.78,0,0);G.s(1+.35*sin(v*PI));G.box(.34*b,.13,.10,.04,v>0?gem('#ffc14d',lp(.4,2.6,v)):{c:'#1a2450',r:.3,cc:1,e:'#7f93d6',es:.16});G.restore()}
  const h=pop(t,17.18);if(h>.01){word3('HIGHER',.46*h,wd(-.3,-.24),-2.62,.6,{m:GRNW});G.save();G.t(wd(1.62,1.62),-2.40,.6);G.s(h*.62);G.sh('arr',()=>[[[[0,.46],[-.40,.02],[-.17,.02],[-.17,-.42],[.17,-.42],[.17,.02],[.40,.02]]]],.2,.03,GRNW);G.restore()}const m5=pop(t,17.72);if(m5>.01)word3('IN 15 MINUTES?',.29*m5,0,-3.22,.6,{m:mm(letters,{es:.26})});G.restore()}
 /* ---- first market, second market ---- */
 for(const[s,k,p,a,b,turn]of[[-1,'YES','48¢',19.84,28.7,[[24.38,'$1.00',1],[26.80,'$0',-1]]],[1,'NO','49¢',29.40,37.2,[[34.72,'$1.00',1]]]])if(t>a&&t<b+.6){const u=s5(P(t,a,.75)),A=[s*TX-s*.28,1.46,TZ+1.05],B=wd([s*(TX+2.45),2.30,TZ+2.6],[s*(TX-.12),.98,TZ+2.75]),pr=s<0?22.62:32.3;tick(k,fly(A,B,u,.25),lp(.45,wd(1.42,1.30),u)*(1-ss(P(t,b,.5))),{t,txt:t>pr?p:'?',turn:[[pr-.31,p,0],...turn].filter(q=>t>q[0]&&t<q[0]+99).slice(-1),ry:wd(s*-.10,s*.02)})}
 /* ---- the gap ---- */
 tray(t);
 /* ---- you lend, you share ---- */
 if(t>54&&t<57){lend(54.42,2,RB,{d:.14,l:.55});const u=P(t,54.98,.5);if(u>0&&t<56.4){const p=V.lp([0,2.3,1.4],[PX[0]+.72,1.62,PX[2]+.62],ss(u));p[1]+=sin(u*PI)*.7;G.save();G.t(...p);G.s(1-ss(P(t,56,.3)));G.ry(.3+sin(t*2)*.2);gain(.5,0,{only:-1});G.restore();glow(p[0]-.1,p[1],p[2],.8,'#19ff94',.4)}}
 /* ---- to its company, from $100 ---- */
 const cy=rise(t,56.5,66.5,4.6);if(cy>-4.5){G.save();G.t(CX[0],cy,CX[2]);G.ry(-.42);G.s(CS);company(t,{in:i=>t<63.4?P(t,58.05+i*.16,.25)*(1-ss(P(t,62.8,.4))):i<4?P(t,65.02+i*.2,.22):0});G.restore();
  const A=handY(t),B=[CX[0]-.2,.95+cy,CX[2]+.7],ar=ss(P(t,57.35,.9))*(1-ss(P(t,62.8,.5)));if(ar>0){const n=30,L=[];for(let i=0;i<=n*ar;i++)L.push(fly(A,B,i/n,1.35));if(L.length>1)tube(L,.016,gem('#5aa8ff',1.6))}
  if(t<60.6)lend(57.45,9,B,{d:.17,l:1.0,h:1.35,r:.21});
  const h=pop(t,59.32)*(1-ss(P(t,62.7,.5)));if(h>.01){const x=(A[0]+B[0])/2;word3('FROM',.24*h,x,wd(4.02,4.62),2.8,{});word3('$100',.72*h,x,wd(3.05,3.62),2.8,{m:GOLDW})}
  const g=P(t,60.72,.35),ct=s5(P(t,61.0,.3)),L1=ss(P(t,61.42,.75));if(g>0&&t<63.6){for(const s of[-1,1]){const M0=[CX[0]-.35,2.15,CX[2]+1.0],T1=s<0?[PX[0]+.62,1.75,PX[2]+.75]:[CX[0]-.1,1.55,CX[2]+1.0],p=V.lp([M0[0]+s*.2*ct,M0[1],M0[2]],T1,L1);p[1]+=(s<0?.75:.1)*sin(L1*PI);G.save();G.t(...p);G.s(bk(g)*(s<0?1:lp(1,.75,L1))*(1-ss(P(t,63.1,.4))));G.ry((1-ss(g))*3+sin(t*2)*.15);gain(.58,0,{only:s});G.restore();glow(p[0]+s*.15,p[1],p[2]-.2,.9,'#19ff94',.35*g*(1-P(t,63.1,.4)))}}
  /* it is a loan: start with an amount you can leave there */for(let i=0;i<4;i++){const u=P(t,64.42+i*.2,.62),Z=[CX[0]-.45+(i%3)*.3,.98+cy,CX[2]+.7];if(u>0&&u<1){const p=fly(wd([CX[0]-5.6,1.9,CX[2]+1.6],[CX[0]-3.0,.7,CX[2]+2.2]),Z,ss(u),wd(1.75,.55));G.save();G.t(...p);G.ry(t*5+i);G.rx(.3);usd(.24);G.restore();glow(...p,.5,'#4f9dff',.5)}}const rest=pu(t,65.2,.9)+.8*ss(P(t,65.64,.3));if(rest>0&&cy>-.4)glow(CX[0]-.25,.75+cy,CX[2]+.9,1.15,'#4f9dff',.34*rest);const l1=pop(t,63.38,.5),l2=pop(t,63.66,.5),lx=wd(CX[0]-3.3,CX[0]),lz=CX[2]+wd(.9,.4),out=1-ss(P(t,66.6,.5));if(l1>.01)word3('IT’S A',.40*l1*out,lx,wd(2.30,4.42),lz,{});if(l2>.01)word3('LOAN',wd(.95,.90)*l2*out,lx,wd(1.06,3.22),lz,{m:GOLDW})}
 /* ---- this guide is not Neural Bet's website ---- */
 if(t>66.4&&t<71.6){G.save();G.t(...GX);const sl=s5(P(t,68.9,.6)),A=wd([lp(0,-1.95,sl),2.45,0],[0,lp(3.9,5.2,sl),0]),B=wd([1.95,2.45,0],[0,1.16,0]),a=pop(t,67.2),b=pop(t,69.3),n=pop(t,69.08);
  if(a>.01){G.save();G.t(...A);G.s(a*wd(1,lp(1,.78,sl)));G.ry(.16+sin(t*.9)*.08);G.save();G.rx(PI/2);G.cyl(1.12,.2,M.gold,.08,96);G.restore();G.save();G.t(0,0,.108);G.sh('fc',()=>seg(1.0,-1,1),.014,0,{c:'#000000',tx:T('face',512,512,()=>{}),r:.4,k:.04,e:[1,1,1],es:.62,ns:1});G.restore();G.restore();glow(A[0],A[1],-.6,2,'#ffb347',.32*a)}
  const LB=(s1,s2,x,y,u,mt)=>{if(u>.01){word3(s1,.25*u,x,y,.35,{m:letters});word3(s2,.33*u,x,y-.50,.35,{m:mt})}};LB('THIS GUIDE','BY MTG',wd(A[0],0),wd(.88,A[1]-lp(1.72,1.40,sl)),pop(t,67.75),GOLDW);
  if(b>.01){G.save();G.t(...B);G.s(b*wd(1,.80));G.ry(-.16+sin(t*.9+1)*.08);G.sh('br',()=>[[rrect(2.7,1.95,.16)]],.14,.05,mm(M.steel,{c:'#8e9cc8'}));G.t(0,0,.075);G.quad(2.56,1.80,{tx:T('br',768,540,(x,w,h)=>{const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#0d1f52');g.addColorStop(1,'#33208a');x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle='rgba(255,255,255,.14)';x.fillRect(0,0,w,78);['#ff6b6b','#ffd166','#2ee58b'].forEach((c,i)=>{x.fillStyle=c;x.beginPath();x.arc(48+i*42,39,12,0,7);x.fill()});x.fillStyle='rgba(255,255,255,.22)';rr(x,200,20,w-240,38,19);x.fill();for(const[a,b,c]of[[40,420,300],[40,456,220]]){x.fillStyle='rgba(255,255,255,.35)';rr(x,a,b,c,16,8);x.fill()}}),r:.3,cc:.5,e:[1,1,1],es:.6,c:'#000000',ns:1});G.save();G.t(.35,.14,.42);G.s(.62);bot(t,{ng:1});G.restore();G.restore();glow(B[0],B[1],-.6,2,'#7a5cff',.35*b)}
  if(WIDE)LB('NEURAL BET’S','WEBSITE',B[0],.88,pop(t,69.42),VIOW);else word3('NEURAL BET’S WEBSITE',.27*max(.01,pop(t,69.42)),0,2.32,.35,{m:mm(VIOW,{c:'#c3b0ff',e:'#a68bff',es:.5})});
  if(n>.01){G.save();G.t(...wd([0,2.45,.5],[0,2.92,.6]));G.s(n*wd(1,.62));for(const y of[.14,-.14])G.rod([-.30,y,0],[.30,y,0],.055,letters);G.rod([-.17,-.36,.03],[.17,.36,.03],.055,mm(GRNW,{c:'#ff6b7c',e:'#ff4d63',es:.6}));G.restore()}G.restore()}
 /* ---- example prices ---- */
 if(t>70.7&&t<75){const out=1-ss(P(t,74.0,.6));for(const[s,k,p]of[[-1,'YES','48¢'],[1,'NO','49¢']]){const u=pop(t,71.0+(s>0?.12:0),.5)*out,B=wd([s*2.35,1.95,1.5],[s*1.12,1.02,3.0]);if(u<=.01)continue;tick(k,B,wd(1.05,.96)*u,{t,txt:p,ry:s*-.14});const e=pop(t,71.85+(s>0?.1:0),.5)*out;if(e>.01){G.save();G.t(B[0],B[1]+wd(.98,.94),B[2]+.1);G.rz(s*-.05+sin(t*2.4+s)*.03);G.s(e);G.box(1.5,.36,.10,.06,{...M.gold,e:'#ff9a1f',es:.12});G.t(0,-.085,.07);G.word('EXAMPLE',.17,.04,{c:'#1c1003',r:.5});G.restore()}}}
 /* ---- thank you for watching ---- */
 if(!X&&t>79.5){const u=pop(t,79.62),v=pop(t,80.0),y=wd(4.36,5.62);if(WIDE){const h=.36,a=G.wordW('THANK YOU',h),b=G.wordW('FOR WATCHING',h),L=(a+b+.24)/2;if(u>.01)word3('THANK YOU',h*u,-L+a/2,y,.2,{m:GOLDW});if(v>.01)word3('FOR WATCHING',h*v,L-b/2,y,.2,{})}else{if(u>.01)word3('THANK YOU',.56*u,0,y,.2,{m:GOLDW});if(v>.01)word3('FOR WATCHING',.36*v,0,y-.60,.2,{})}}
 /* ---- the two answers ---- */
 if(X){const a=XN?A2:A1,d=XN?-1:1,w=wd(5.0,3.7),wa=XN?[98.08,100.13]:[84.21,86.21];G.save();G.t(0,wd(2.75,2.9),3.4);way(s5(P(t,a+.15,1.5)),d,w,1.25,{r:.034,b:.27,n:44});G.restore();const win=XN?'NO':'YES';for(const[s,k,p]of[[-1,'YES','48¢'],[1,'NO','49¢']]){const good=k==win,at=good?wa[0]:wa[1]-.35;tick(k,[s*wd(2.0,1.06),1.12,4.4],wd(1.06,.98),{t,txt:p,turn:t>at?[[at,good?'$1.00':'$0',good?1:-1]]:[],ry:s*-.10})}
  const u=pop(t,XN?A2+4.87:A1+4.92,.5);const y=wd(2.28,2.22),z=4.7,W=(s,a0,b0,h,m)=>{const v=pop(t,a+a0,.45)*(b0?1-ss(P(t,a+b0,.2)):1);if(v>.01){const w=G.wordW(s,h);G.save();G.t(0,y+h*.5,z-.12);G.s(v);G.box(w+.46,h*1.95,.10,.07,{c:'#0a1233',r:.2,cc:1,e:'#5a78ff',es:.10});G.restore();word3(s,h*v,0,y,z,{m})}};if(u>.01)W('TOGETHER 97¢',XN?4.87:4.92,7.0,.30,mm(letters,{es:.34}));W('$1.00 COMES BACK',7.24,8.75,wd(.30,.27),mm(GRNW,{c:'#5dffb4',es:.55}));W('3¢: FEES FIRST',8.98,10.75,.30,mm(GOLDW,{c:'#ffd166',mt:.3,es:.45}));W('THE REST: THE GAIN',11.0,0,wd(.30,.25),mm(GRNW,{c:'#5dffb4',es:.55}));{const v=pop(t,a+11.75,.6);if(v>.01){G.save();G.t(wd(0,1.28),wd(1.26,4.45)+.04*sin(t*2.2),wd(4.9,3.4));G.ry((1-v)*4+sin(t*1.6)*.35);G.s(v);gain(wd(.52,.50),0,{});G.restore()}}}
 /* ---- the night ---- */
 for(let i=0;i<120;i++){const x=c[1][0]*.6+(rnd(i)-.5)*70;glow(x,.25+rnd(i+50)**2.4*6.5,-26-rnd(i+9)*8,.16+.22*rnd(i+3),rnd(i+31)>.86?C.gold:x<c[1][0]*.6?C.teal:C.vio,(.12+.42*rnd(i+4))*(.7+.3*sin(t*1.3+i)),{nf:1,tx:orb()})}
 dust(t,46,[c[1][0],c[1][1]-3,c[1][2]+1,11,6.5,9]);
 const at=c[1],S0=t<2?.35:1;G.end({...NIGHT,t,sc:[at[0],1.6,at[2]],sz:t>4&&t<11.3||t>43.5&&t<48?10:7.5,dof:t<1.6?.024:!X&&t>79?.014-.009*ss(P(t,79,.6)):t>48.6&&t<53.8?.022:(t>4.4&&t<11.2)||(t>43.2&&t<48)||X||far?.006:t>20&&t<37.2?.010:t>71.2&&t<74&&!WIDE?.006:.014,foc:t<1.6?V.ln(V.sub([c[0][0],c[0][1],3.45],c[0])):t>71.2&&t<74&&!WIDE?c[0][2]-1.8:0,fade:[.012,.02,.06,1-P(t,-.05,.25)]})};

/* the cover: the coin breathes in the dark, light in the gap, the play button (it is real HTML) sits in its middle. Six seconds that begin again: render 0 to 7 s, the last second melts into the first */
window.COVER=t=>{const k=t/6*2*PI,R1=1.25;G.begin();G.cam([.30+.34*sin(k),2.34+.05*cos(k),wd(10.3,12.3)],[0,2.15,3.4],wd(.5,.5),wd(.085,.10),null);G.floor(0,{r:.16,c:'#02030a',k:.10});const gp=.15+.035*sin(k);
 for(const[s,mt]of[[-1,M.teal],[1,M.vio]]){G.save();G.t(s*gp,2.15,3.4);G.ry(-s*(.16+.07*sin(k+s*.5)));if(s<0)coin(R1,mt,-R1,-.02,R1*.17,coinC());else coin(R1,mt,.02,R1,R1*.17,coinC());G.restore()}
 const g=.85+.15*sin(k*2);glow(0,2.15,3.1,1.9,'#bfe6ff',.36*g);G.save();G.t(0,2.15,3.30);G.quad(gp*2.5,3.1,{tx:beam2(),un:1,ad:1,c:hex('#e6f8ff'),es:2.1*g,ns:1});G.restore();
 for(let i=0;i<120;i++){const x=(rnd(i)-.5)*70;glow(x,.25+rnd(i+50)**2.4*6.5,-26-rnd(i+9)*8,.16+.22*rnd(i+3),rnd(i+31)>.86?C.gold:x<0?C.teal:C.vio,(.12+.42*rnd(i+4))*(.7+.3*sin(k+i)),{nf:1,tx:orb()})}dust(t,46,[0,-.8,4.4,11,6.5,9]);
 G.end({...NIGHT,t,sc:[0,1.6,3.4],sz:7.5,dof:.020,foc:0,fade:[.012,.02,.06,0]})};
