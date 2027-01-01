/* The timeline: where the camera is, when his face is big or small, what is written, and the ending. film.html?s=9x16 */
'use strict';
const HOLD=5.2,TT=Math.round((VO.end+HOLD)*30)/30,TH=TT-2.86;            // TH: his song sings "Let's get this crypto"
const PL={B:0,U:32,T:64,P:96,S:128,F:160,W:192,K:224,C:256,Y:288};window.BARE=[PL.S,PL.C];
const b1=q('hi',16.1)-.3,u0=q('if',19.6)-.25,t0=q('today',28.4)-.2,p0=q('what',32.8)-.2,i0=q('inside',39.4)-.2,s0=q('let',47.4)-.3,f0=q('multiple',57.7)-.75,w0=q('and',71.2)-.25,k0=q("i'll",87.3)-.2,c0=q("here's",99.9)-.25,y0=q('the',115.2)-.2,h0=q('if',126.4)-.2,j0=q('so',129.5)-.25,e0=q('follow',135.8)-.25;
/* [from, place, eye, look, lens] */
const K0=[
 [0,'B',[0,2.3,8.6],[0,1.5,0],.68],[5,'B',[0,2.2,8.0],[0,1.5,0],.68],[9.5,'B',[0,2.3,8.4],[0,1.55,0],.68],[12.2,'B',[-.1,2.6,10.6],[-.1,1.6,0],.68],[b1,'B',[0,2.5,10.2],[0,1.6,0],.68],
 [b1,'U',[.4,3.4,12],[0,1.7,-1],.7],[u0+.3,'U',[.4,3.4,11.8],[0,1.7,-1],.7],[22.5,'U',[.5,3.9,12],[0,1.8,-1.4],.7],[25,'U',[.5,4.8,12.2],[0,2.3,-2.4],.7],[t0,'U',[.3,4.9,11.6],[0,2.5,-2.6],.7],
 [t0,'T',[0,3.9,8.2],[0,1.3,-2],.74],[31.2,'T',[0,3.8,7.9],[0,1.3,-2],.74],[p0,'T',[0,3.5,7.2],[0,1.2,-1.8],.74],
 [p0,'P',[0,2.7,12.2],[0,2.7,0],.68],[i0,'P',[.1,2.6,11.6],[.05,2.8,0],.68],
 [i0,'T',[0,4.5,5.7],[0,1.6,-.6],.74],[40.7,'T',[0,4.1,4.8],[0,1.6,-.9],.74],[41.5,'T',[0,4.1,3.0],[0,1.6,-2.7],.74],[42.7,'T',[0,4.1,1.2],[0,1.6,-4.5],.74],[43.5,'T',[0,4.1,-.5],[0,1.6,-6.2],.74],[44.4,'T',[0,4.1,-.3],[0,1.6,-6.0],.74],[45.1,'T',[0,5.2,4.4],[0,1.7,-3.6],.74],[s0,'T',[0,5.2,4.7],[0,1.7,-3.6],.74],
 [s0,'S',[0,2.8,14],[0,3.0,0],.72],[50.2,'S',[0,2.9,13.4],[0,3.15,0],.72],[54,'S',[.25,3.0,12.8],[0,3.1,0],.72],[f0,'S',[-.1,3.0,12.8],[0,3.1,0],.72],
 [f0,'F',[0,4.9,8.6],[0,.75,-1.2],.74],[61,'F',[.2,4.4,8.0],[.05,.8,-1],.74],[63.6,'F',[-.1,4.1,7.6],[-.05,.8,-.9],.74],[65.2,'F',[-.35,3.9,7.3],[-.15,.85,-.8],.74],[66.6,'F',[0,4.1,8.3],[0,1.1,-.5],.74],[w0,'F',[0,4.0,8.3],[0,1.2,-.3],.74],
 [w0,'W',[0,3.0,14.4],[0,2.3,0],.68],[75.5,'W',[0,2.9,12.8],[0,2.0,0],.68],[79.3,'W',[0,2.9,12.4],[0,2.1,0],.68],[80.3,'W',[0,3.1,16.4],[0,3.2,0],.68],[83,'W',[0,3.1,15.9],[0,3.15,0],.68],[k0,'W',[0,3.2,16.2],[0,3.1,0],.68],
 [k0,'K',[0,2.5,10],[-.1,1.5,0],.68],[89.6,'K',[0,2.4,9.6],[0,1.5,0],.68],[91.3,'K',[.35,2.6,12.4],[.32,1.8,0],.68],[96.5,'K',[.35,2.6,12.1],[.32,1.8,0],.68],[c0,'K',[.4,2.5,11.6],[.35,1.8,0],.68],
 [c0,'C',[0,2.6,10.6],[0,1.3,0],.7],[101.4,'C',[0,2.6,10.2],[0,1.3,0],.7],[106.3,'C',[0,2.6,9.7],[0,1.25,0],.7],[109,'C',[0,2.6,9.7],[0,1.25,0],.7],[111,'C',[0,2.9,10.9],[0,1.3,0],.7],[y0,'C',[0,3.1,11.2],[0,1.35,-.3],.7],
 [y0,'Y',[0,2.6,13.2],[0,2.1,0],.68],[119.5,'Y',[0,2.5,12.2],[0,1.95,0],.68],[h0,'Y',[.12,2.5,11.8],[.1,1.9,0],.68],
 [h0,'T',[.2,3.1,8.4],[.2,1.0,-.6],.72],[j0,'T',[.1,2.9,7.7],[.1,1.0,-.4],.72],
 [j0,'P',[0,2.7,12.6],[0,2.7,0],.68],[131.2,'P',[0,2.7,12.1],[0,2.85,0],.68],[e0,'P',[0,2.6,11.7],[0,2.85,0],.68],
 [e0,'T',[0,4.0,8.0],[0,1.5,-2.2],.74],[142.3,'T',[0,3.9,7.8],[0,1.5,-2],.74],[145,'T',[0,3.5,7.0],[0,1.0,-1.5],.74],[150,'T',[0,3.9,7.8],[0,1.5,-2],.74],[155.8,'T',[0,3.9,7.6],[0,1.4,-2],.74],[157.5,'T',[0,3.4,6.8],[0,1.0,-1.3],.74],[162.2,'T',[0,3.3,6.4],[0,1.0,-1.1],.74],[163.5,'T',[0,4.0,7.2],[0,2.5,-1.6],.74],[TT,'T',[0,4.1,7.5],[0,2.5,-1.6],.74]];
const SC={B:sceneB,U:sceneU,T:sceneT,P:sceneP,S:sceneS,F:sceneF,W:sceneW,K:sceneK,C:sceneC,Y:sceneY},ENV={B:GLOOM,U:DAWN,T:NIGHT,P:NIGHT,S:LATE,F:DAY,W:NIGHT,K:NIGHT,C:NIGHT,Y:NIGHT},FL=.6,CUTS=K0.filter((k,i)=>i&&k[1]!=K0[i-1][1]).map(k=>k[0]);
const abs=k=>[V.add(k[2],[PL[k[1]],0,0]),V.add(k[3],[PL[k[1]],0,0]),k[4]];
function cam(t){let i=0;while(i<K0.length-1&&K0[i+1][0]<=t)i++;const A=K0[i],B=K0[i+1];if(!B||B[1]!=A[1])return[abs(A),A[1],A[1],0];const u=ss(P(t,A[0],B[0]-A[0])),a=abs(A),b=abs(B);return[[L3(a[0],b[0],u),L3(a[1],b[1],u),lp(a[2],b[2],u)],A[1],A[1],0]}
function shot(t){const c=CUTS.find(c=>Math.abs(t-c)<FL/2);if(c==null)return cam(t);const u=io(P(t,c-FL/2,FL)),a=cam(c-FL/2),b=cam(c+FL/2),e=L3(a[0][0],b[0][0],u),l=L3(a[0][1],b[0][1],u),h=sin(u*PI)*.5;e[1]+=h;return[[e,l,lp(a[0][2],b[0][2],u)],a[1],b[1],u]}
/* ---------- his face: [from, big?] ---------- */
const FC=[[0,0],[b1+.05,1],[u0+.05,0],[t0+.05,1],[q('mtg',31)-.25,0],[s0+.05,1],[q('you',50.9)-.3,0],[w0+.05,1],[q('inside',73.9)-.25,0],[c0+.05,1],[q('start',101.6)-.25,0],[j0+.05,1],[q('go',130.9)-.25,0],[e0+.05,2],[q('it',142.5)-.15,0],[q('quick',145.4)-.3,1],[q('and',156.07)-.25,0],[q("i'm",162.7)-.25,1],[VO.end+.05,3]];
const FP=[[178,1560,.345],[540,1000,1],[540,830,.84],[540,420,.5]];
function face(t){let i=0;while(i<FC.length-1&&FC[i+1][0]<=t)i++;const b=FP[FC[i][1]],a=FP[FC[Math.max(0,i-1)][1]],u=i?eo(P(t,FC[i][0],.55)):1,v=i?bk(P(t,FC[i][0],.55)):1;return[lp(a[0],b[0],u),lp(a[1],b[1],u),lp(a[2],b[2],v),lp(a==FP[0]?0:1,b==FP[0]?0:1,u),FC[i][1]]}
/* ---------- what is written ---------- */
const HL=[];
/* 'two words g:gold | second line', a word may carry its own second: Try.@18.6 */
function hl(s,a,b,o={}){const d=document.createElement('div');d.className='hl';let i=0;d.innerHTML=s.split('|').map(l=>`<div class="l" style="white-space:nowrap">`+l.trim().split(/\s+/).map(x=>{const g=x.startsWith('g:');x=x.replace('g:','');const[tx,at0]=x.split('@');const t0=at0?+at0-.12:a+i++*.06;return`<span class="w${g?' g':''}" data-t="${t0}"><i>${tx}</i></span>`}).join(' ')+'</div>').join('');if(o.y)d.style.top=o.y+'px';$('hs').appendChild(d);HL.push({d,a,b,o,w:[...d.querySelectorAll('.w')]})}
const B=(k,x,d=.15)=>q(k,x)-d;
hl(`Maybe you were | g:burned before.`,-2,B('maybe',1.9));
hl(`Lost g:money?@${q('money',2.7)} | Lost@${q('lost',3.9)} g:trust?@${q('trust',4.2)}`,B('maybe',1.9),B('but',5.27));
hl('But g:here g:you | g:are.',B('but',5.27),B('that',7.3));
hl("You haven't given | up on g:yourself.",B('that',7.3),B("it's",9.7));
hl("It's not over | until g:it's g:over.",B("it's",9.7),B('the',11.6,.3));
hl(`Best time? | g:Yesterday.@${q('yesterday',13.2)}`,B('the',11.6,.3),B('the',13.9));
hl(`The next best? | g:Now.@${q('now',15.1)}`,B('the',13.9),b1-.1);
hl("Hi, I'm g:MTG.",B('hi',16.1),B('if',19.6)-.1);
hl('Watched my | g:videos?',B('if',19.6)+.1,B('browsed',21.7));
hl('Browsed my | g:websites?',B('browsed',21.7),B('or',23.1));
hl('Joined me | on a g:live?',B('or',23.1),B('thank',24.8));
hl('g:Thank g:you for | every step.',B('thank',24.8),t0-.1);
hl("Today, I'm | g:inviting g:you.",B('today',28.4),B('the',30.8));
hl('Welcome to the | g:MTG g:TRIBE.',B('the',30.8),p0-.1);
hl('What is the | g:MTG g:TRIBE?',B('what',32.8),B("it's",34.55));
hl('A g:WhatsApp | community',B("it's",34.55),B('learn',36.2));
hl(`g:Learn.@${q('learn',36.2)} g:Act.@${q('take',36.9)} | g:Grow@${q('grow',38)} together.@${q('together',38.2)}`,B('learn',36.2),i0-.1);
hl("What's g:inside?",B('inside',39.4),B('tutorials',40.8,.25));
hl('g:Tutorials',B('tutorials',40.8,.25),B('explainers',41.7,.25));
hl('g:Explainers',B('explainers',41.7,.25),B('tips',42.8,.25));
hl('g:Tips',B('tips',42.8,.25),B('strategies',43.6,.3));
hl('g:Strategies',B('strategies',43.6,.3),B('across',44.3));
hl('Many opportunities, | not g:just g:one.',B('across',44.3),s0-.1);
hl('Let me be | g:upfront.',B('let',47.4),B('the',48.65));
hl("It's not about | g:one g:program.",B('the',48.65),B('you',50.9));
hl('Different g:projects',B('you',50.9),B('tools',52.4,.2));
hl('Different g:tools',B('tools',52.4,.2),B('strategies',53.2,.2));
hl('Different g:strategies',B('strategies',53.2,.2),B('and',53.9));
hl('Different coins | g:and g:tokens',B('and',53.9),f0-.1);
hl('Multiple streams | g:of g:income',B('multiple',57.7),B('and',59));
hl('And never stop | g:learning.',B('and',59),B('think',61.3));
hl('Think of | a g:farmer.',B('think',61.3),B('if',63.8));
hl('One crop has | a g:bad g:season?',B('if',63.8),B('the',65.4));
hl('The family | g:still g:eats.',B('the',65.4),B('spreading',67.8));
hl('Spreading out | g:lowers your risk.',B('spreading',67.8),B('it',69.6));
hl("It doesn't | g:remove g:it.",B('it',69.6),w0-.1);
hl("Whatever you promote, | g:you're g:welcome.",B('and',71.2),B('inside',73.9));
hl('I offer | g:services too.',B('inside',73.9),B('i',76.6));
hl('I create | g:websites.',B('i',76.6),B('and',79));
hl('And copy them | g:for g:you.',B('and',79),B('with',80.5));
hl('With g:your g:links | built in.',B('with',80.5),B('and',82.2));
hl('My g:traffic | strategies too.',B('and',82.2),B('so',84.6));
hl('So people can | g:find g:you.',B('so',84.6),k0-.1);
hl('Stand on your | g:own g:feet.',B("i'll",87.3),B('create',89.9));
hl('Create your | g:own g:wallet.',B('create',89.9),B('then',91.9));
hl('Join and transact | g:by g:yourself.',B('then',91.9),B('without',94.2));
hl('No "leader" | g:needed.',B('without',94.2),B('your',96.67));
hl(`Your g:wallet.@${q('wallet',96.8)} | Your@${q('your',97.5)} g:keys.@${q('keys',97.6)}`,B('your',96.67),B('your',98.5));
hl('Your | g:decisions.',B('your',98.5),c0-.1);
hl('My g:challenge | to you:',B("here's",99.9),B('start',101.6));
hl('Start your | g:own g:tribe.',B('start',101.6),B("don't",103));
hl("Don't just say | g:\u201cJoin!\u201d",B("don't",103),B('lead',105.1));
hl('Lead with | g:value.',B('lead',105.1),B('teach',106.6));
hl(`g:Teach. g:Train.@${q('train',107.4)} | g:Coach.@${q('coach',108.3)}`,B('teach',106.6),B('because',110.3));
hl('We learn best when | we g:teach g:others.',B('because',110.3),B("that's",113));
hl("That's how g:real | teams are built.",B("that's",113),y0-.1);
hl('A tribe of | g:action g:takers.',B('the',115.2),B("it's",117.8));
hl("It's like | a g:gym.",B("it's",117.8),B('joining',119.6));
hl("Joining doesn't | make you g:fit.",B('joining',119.6),B('showing',121.4));
hl('Showing up | g:does.',B('showing',121.4),B('we',122.6));
hl(`We g:watch.@${q('watch',122.8)} | We@${q('we',123.9)} g:do.@${q('do',124)}`,B('we',122.6),B('then',124.9));
hl('Then we teach | g:someone g:else.',B('then',124.9),h0-.1);
hl('Sounds g:like | g:you?',B('if',126.4),B('you',127.7));
hl("You'll feel right | g:at g:home.",B("you'll",127.7),j0-.1);
hl("Here's your | g:one g:step.",B('so',129.5),B('go',130.9));
hl('Go to | g:this g:address:',B('go',130.9),B('and',133.6));
hl('And g:join | the tribe.',B('and',133.6),e0-.1);
hl('g:Follow me.',B('follow',135.8),B('and',138.2));
hl('Or g:talk g:to g:me.',B('and',138.2),B('it',142.5));
hl('It pays to pay attention, | and g:take g:action.',B('it',142.5),B('quick',145.4)-.1);
hl('This is g:education, | not financial advice.',B('quick',145.4)+.1,B('always',148.3));
hl('Always do your | g:own g:research.',B('always',148.3),B('thank',150.4));
hl('Thank you for | g:tuning g:in.',B('thank',150.4),B('and',151.4));
hl(`g:Like.@${q('like',151.9)} g:Share.@${q('share',152.5)} | g:Comment.@${q('comment',153.2)}`,B('and',151.4),B('your',154.1));
hl('Your support | means g:everything.',B('your',154.1),B('and',156.07));
hl('Thank g:yourself for | taking g:massive g:action.',B('and',156.07)+.1,B('i',159.7));
hl('You are | g:the g:best.',B('i',159.7),B("i'm",162.7)-.1);
hl('See you on | g:the g:next g:one.',B("i'm",162.7)+.1,VO.end-.05);
/* captions: his words in short pieces, the one he is saying in gold */
const CP=[[]];for(const x of VO.words){const g=CP[CP.length-1],n=g.map(k=>k[0]).join(' ').length;if(g.length&&(/[.?!]$/.test(g[g.length-1][0])||/[,:]$/.test(g[g.length-1][0])&&n>9||n+x[0].length>24||x[1]-g[g.length-1][2]>.5))CP.push([x]);else g.push(x)}
const ADR=q('mtg',131.1),ADE=q('group',133.2);
{const r=(a,b,ws)=>{const s=CP.findIndex(g=>g[0][1]>=a-.02),e=CP.findIndex(g=>g[0][1]>=b-.02);CP.splice(s,e-s,...ws)};
 r(q('go',130.9),q('follow',135.8),[[['and',q('and',133.6),0],['join',q('join',134),0],['the',q('the',134.2),0],['WhatsApp',q('whatsapp',134.3),0],['tribe.',q('tribe',134.7),q('tribe',134.7)+.5]]]);
 r(q('follow',135.8),q('and',138.2),[[['Follow',q('follow',135.8),0],['me',q('me',135.9),0],['on',q('on',136.1),0],['TikTok,',q('tiktok',136.2),0],['@musathegiant.',q('musa',136.9),q('giant',137.4)+.5]]])}
function cap(t){const i=CP.findIndex((g,i)=>t>=g[0][1]-.08&&t<Math.min(g[g.length-1][2]+.35,(CP[i+1]||[[0,999]])[0][1]-.08));if(i<0)return'';const g=CP[i];return'<span>'+g.map((x,k)=>{const s=x[0].replace('Tribe','TRIBE'),on=t>=x[1]-.04&&t<(g[k+1]?g[k+1][1]-.04:99);return on?`<b>${s}</b>`:s}).join(' ')+'</span>'}
$('end').innerHTML=`<div id="e1">Crypto-Regards,</div><div id="e2">MTG <span class="e">👑</span></div><div id="e3">Your Digital Architect</div><div id="e4">Let's Get This Crypto! <span class="e">💪</span></div><div id="e5"><span class="e">ℹ️</span> mtgtribe.com</div>`;
[['e1',640,50,'#ffe3a6'],['e2',700,150,'#ffcf6b'],['e3',880,58,'#fff'],['e4',985,76,'#ffcf6b'],['e5',1640,52,'#fff']].forEach(([k,y,f,c])=>{const s=$(k).style;s.top=y+'px';s.fontSize=f+'px';s.color=c;s.fontWeight=800;s.fontFamily='"Inter Display","Noto Color Emoji"'});
const show=(k,p,o={})=>{const s=$(k).style;s.opacity=cl(p*1.6);s.transform=`${o.c||''} translateY(${(1-eo(cl(p)))*(o.y??50)}px) scale(${o.s??lp(.9,1,bk(cl(p)))})`;s.visibility=p>0?'visible':'hidden'};
function ui(t){const[fx,fy,fs,bg,md]=face(t);for(const h of HL){const on=t>=h.a-.02&&t<h.b+.02;h.d.style.visibility=on?'visible':'hidden';if(!on)continue;const out=P(t,h.b-.13,.13);h.d.style.opacity=1-out;h.d.style.transform=`translateY(${-24*out}px)`;for(const x of h.w){const p=P(t,+x.dataset.t,.42);x.firstChild.style.transform=`translateY(${(1-eo(p))*115}%)`;x.style.opacity=p>0?1:0}}
 const c=cap(t);if(ui.c!==c){$('cap').innerHTML=c;ui.c=c}
 const cs=$('cap').style,sm=bg<.5;if(sm){cs.left='340px';cs.width='716px';cs.top='1560px';cs.transform='translateY(-50%)';cs.textAlign='left'}else{cs.left='0';cs.width='1080px';cs.top=(md==2?1640:1560)+'px';cs.transform='translateY(-50%)';cs.textAlign='center'}cs.opacity=Math.abs(bg-.5)<.4?0:1;
 const f=$('face').style;f.visibility='visible';f.transform=`translate(${fx}px,${fy+(md==3?0:sin(t*1.4)*4*bg)}px) scale(${fs})`;f.zIndex=1;
 const h1=q('if',19.6)-.35;show('role',P(t,q('your',17.8)-.1,.4)*(1-P(t,h1,.2)));$('role').style.top='1432px';$('role').style.zIndex=2;if(!sm&&t<20)cs.top='1610px';
 $('dim').style.opacity=md==3?.55:.5*bg;
 const e0=VO.end+.05;show('e1',P(t,e0+.25,.4));show('e2',P(t,e0+.4,.45));show('e3',P(t,e0+.65,.4));show('e4',P(t,TH-.05,.45));show('e5',P(t,e0+1.1,.4));if(t>TH)$('e4').style.transform+=` scale(${1+.03*sin((t-TH)*7)})`;
 const sO=1-P(t,q('it',142.5)-.35,.2);for(const[k,a,y]of[['s1',q('tiktok',136.2)-.1,1250],['s2',q('whatsapp',140.1)-.15,1390]]){const p=P(t,a,.4)*sO;$(k).style.zIndex=3;$(k).style.top=y+'px';show(k,p,{c:'translateX(-50%)',y:20})}
 const rO=1-P(t,q('and',156.07)-.4,.25);for(const[k,a,x,y]of[['r1',q('like',151.9),60,560],['r2',q('share',152.5),850,560],['r3',q('comment',153.2),60,1290],['r4',q('support',154.2),850,1290]]){const p=P(t,a-.1,.4)*rO,s=$(k).style;s.zIndex=3;s.left=x+'px';s.top=y+'px';s.visibility=p>0?'visible':'hidden';s.opacity=cl(p*2);s.transform=`scale(${bk(p)*(1+.06*sin(t*5+x))}) rotate(${8*sin(t*3+y)}deg)`}
 const g0=ADR-.1,pp=t<145?P(t,g0,.45)*(1-P(t,e0z,.25)):P(t,e0+.9,.45),pz=1+.06*pu(t,ADE-.1,.5)+.025*Math.max(0,sin(t*4.2))*(pp>=1);const s=$('pill').style;s.zIndex=3;s.visibility=pp>0?'visible':'hidden';s.opacity=cl(pp*1.6);const ad=t<145;s.left=ad?'352px':'540px';s.transformOrigin=ad?'0 50%':'50% 50%';s.transform=`translateX(${ad?0:-50}%) scale(${lp(.5,1,bk(pp))*pz*(ad?.755:1)})`;s.top=(ad?1420:1480)+'px';if(ad&&pp>0)cs.top='1655px';
 $('sh').style.opacity=t>VO.end?1-.5*P(t,VO.end,.4):1}
const e0z=e0-.25;
/* ---------- drawing ---------- */
function paint(t){const[[e,l,f],A,C0,u]=shot(t);G.begin();G.cam(e,l,f);const cx=l[0];if(Math.abs(cx-PL.F)>=16){ground(cx);hills(cx);trees(cx,t)}if(Math.abs(cx-PL[A])<16)SC[A](t,PL[A]);if(C0!=A&&Math.abs(cx-PL[C0])<16)SC[C0](t,PL[C0]);const env=k=>k=='B'?mixE(DAWN,GLOOM,1-ss(P(t,q('here',5.4)-.1,1.4))):ENV[k],E=mixE(env(A),env(C0),u);E.sc=[cx,0,Math.min(0,l[2])-1];E.foc=V.ln(V.sub(e,l));const bg=face(t)[3];if(bg>.3&&t<VO.end+.5){E.dof=1;E.foc=2.5}G.end(E)}
const ac=$('acc');ac.width=W;ac.height=H;const ax=ac.getContext('2d'),AV=Q.get('av')||'av/',fi=$('face').querySelector('img');
window.R=async t=>{const n=Math.min(5026,Math.max(0,Math.round(t*30)));if(R.n!=n){fi.src=AV+'f'+String(n).padStart(5,'0')+'.jpg';await fi.decode();R.n=n}
const c=CUTS.find(c=>Math.abs(t-c)<FL/2-.03);if(c!=null){R.p=null;const N=5,e0=shot(t)[0][0][0],e1=shot(t+.6/30)[0][0][0],px=Math.abs(e1-e0)/12/.42*W/N;for(let k=0;k<N;k++){paint(t+k/N*.6/30);ax.globalAlpha=1/(k+1);ax.drawImage(cv,0,0)}ac.style.visibility='visible';$('mbf').setAttribute('stdDeviation',`${Math.min(40,px*.5).toFixed(1)} 0`);ac.style.filter=px>1?'url(#mb)':''}else{const fc=face(t),a=fc[3]>.995||t>VO.end+1?Math.round(t*15)/15:t;if(R.p!==a)paint(a);R.p=a;ac.style.visibility='hidden'}ui(t)};
window.QA=()=>{const o=[];for(const d of document.querySelectorAll('.hl,#cap span,#pill,.soc,#end div')){if(getComputedStyle(d).visibility=='hidden'||+getComputedStyle(d).opacity<.9)continue;for(const r of[...d.querySelectorAll('.l')].map(x=>{const g=document.createRange();g.selectNodeContents(x);return g.getBoundingClientRect()}).concat(d.className=='hl'||d.parentNode.id=='end'?[]:[d.getBoundingClientRect()]))if(r.left<24||r.right>W-24)o.push([d.textContent.slice(0,30),r.left|0,r.right|0])}return o};
window.INFO={T:TT,CUTS,FC,HL:HL.map(h=>[h.a,h.b]),end:VO.end};
document.fonts.load('800 80px "Inter Display"').then(()=>Promise.all(['600 40px "Inter"','800 40px "Inter"','60px "Noto Color Emoji"'].map(f=>document.fonts.load(f,'A👑')))).then(()=>{for(const h of HL){let m0=0;for(const l of h.d.querySelectorAll('.l')){const g=document.createRange();g.selectNodeContents(l);m0=Math.max(m0,g.getBoundingClientRect().width)}const fs=Math.min(118,98*1000/m0);h.d.style.fontSize=fs+'px'}window.READY=true});
