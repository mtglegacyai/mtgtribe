/* How Does Arbitrage Work?: the headlines, the small print, the captions (tall pictures) and the closing card. */
'use strict';
const HL=[];
function hl(ws,out,o={}){const e=document.createElement('div');e.className='hl';const fs=(o.fs||(WIDE?88:TALL?92:78));e.style.cssText=`top:${o.y??(WIDE?92:TALL?235:100)}px;font-size:${fs}px;width:${W-(WIDE?160:70)}px`;
 e.innerHTML=ws.map(([x,,k])=>x=='|'?(WIDE?'':'<br>'):`<span class="w ${k||''}"><i>${x}</i></span>`).join(' ');$('hs').appendChild(e);const w2=ws.filter(q=>q[0]!='|');HL.push({ws:w2,out,e,is:[...e.querySelectorAll('i')]})}
function hlR(t){for(const h of HL){const on=t<h.out+.4&&t>=h.ws[0][1]-.05;h.e.style.visibility=on?'visible':'hidden';if(!on)continue;h.is.forEach((i,n)=>{const a=eo(P(t,h.ws[n][1]-.06,.6)),b=io(P(t,h.out+n*.012,.26));i.style.transform=`translateY(${(1-a)*114-b*114}%) rotate(${(1-a)*4}deg)`})}}
const B='|';
hl([['One',-1],['street.',-1],[B],['Two',-1,'g'],['prices.',-1,'g']],w('if',6.6)-.35,{fs:WIDE?108:TALL?120:98});
hl([['What',w('what',7.8)],['would',w('would',7.92)],[B],['you',w('you',8.05),'g'],['do?',w('do',8.18),'g']],w("you'd",9)-.35);
hl([['Buy',w('buy',9.3),'t'],['from',w('from',9.43)],['one.',w('one',9.6)],[B],['Sell',w('sell',10.24),'g'],['to',w('to',10.41)],['the',w('the',10.54)],['other.',w('other',10.67)]],w("that's",11.3)-.3);
hl([["That's",w("that's",11.3)],['arbitrage.',w('arbitrage',11.55),'g']],w("you're",12.5)-.3,{fs:WIDE?108:TALL?112:96});
hl([['Not',w('not',12.52),'r'],['guessing',w('guessing',12.7),'r'],[B],['tomorrow.',w('tomorrow',13.85)]],w("you're",14.92)-.35);
hl([['A',w('a',15.4)],['difference',w('difference',15.5),'g'],[B],['that',w('that',15.94)],['exists',w('exists',16.1)],['now.',w('now',17)]],w('prediction',18.1)-.35);
hl([['Prediction',w('prediction',18.1),'t'],['markets:',w('markets',18.4),'t'],[B],['the',w('that',19)],['same',w('same',19.17)],['street.',w('street',19.5)]],w('only',20.42)-.3);
hl([['They',w('they',22.2)],['trade',w('trade',22.33)],['answers.',w('answers',22.63),'g']],w("let's",23.67)-.3);
hl([["Let's",w("let's",23.67)],['walk',w('walk',23.84)],['through',w('through',24.02)],['one.',w('one',24.23)]],w('question',25.8)-.35);
hl([['Platform',w('platform',28.85)],['A:',w('a',29.27)],[B],['YES',w('yes',29.74),'t'],['costs',w('costs',30.21)],['43¢',w('forty',30.68),'t']],w('on',32.35)-.35);
hl([['Platform',w('platform',32.41)],['B:',w('b',32.88)],[B],['NO',w('no',33.35),'g'],['costs',w('costs',33.6)],['54¢',w('fifty',34.11),'g']],w('take',35.84)-.35);
hl([['Take',w('take',35.84)],['one',w('one',36)],['of',w('of',36.16)],['each.',w('each',36.25),'g']],w('forty',37.2)-.3);
hl([["You've",w("you've",39.59)],['paid',w('paid',39.74)],['97¢.',w('ninety',39.91),'g']],w('and',41.19)-.3);
hl([['You',w('you',41.32)],['hold',w('hold',41.45)],['both',w('both',41.74),'g'],['answers.',w('answers',42.04),'g']],w('now',43.32)-.4);
hl([['The',w('the',43.68)],['final',w('final',43.8)],['whistle.',w('whistle',44.19),'g']],w('if',45.2)-.35);
hl([['Extra',w('extra',45.6)],['time?',w('time',45.86)],[B],['YES',w('yes',46.42),'t'],['pays',w('pays',46.76)],['$1.00',w('one',47.01),'t']],w('if',48.26)-.35);
hl([['No',w("doesn't",48.56)],['extra',w("doesn't",48.56)+.12],['time?',w("doesn't",48.56)+.24],[B],['NO',w('no',49.07),'g'],['pays',w('pays',49.33)],['$1.00',w('one',49.58),'g']],w('either',50.68)-.35);
hl([['Either',w('either',50.68)],['way,',w('way',50.84)],[B],['one',w('one',51.31),'g'],['is',w('is',52.2),'g'],['right.',w('right',52.33),'g']],w('ninety',53.48)-.4);
hl([['97¢',w('ninety',53.48),'t'],['on',w('on',54.31)],['one',w('one',54.44)],['side.',w('side',54.65)]],w('one',55.7)-.3);
hl([['$1.00',w('one',55.7),'g'],['on',w('on',56.16)],['the',w('the',56.29)],['other.',w('other',56.41)]],w('the',57.27)-.35);
hl([['3¢',w('three',58.35),'g'],['is',w('is',59.29)],['the',w('the',59.42)],['gap.',w('gap',59.59),'g']],w("that's",60.5)-.3);
hl([["That's",w("that's",60.5)],['the',w('the',60.65)],[B],['whole',w('whole',60.74),'g'],['idea.',w('idea',60.87),'g']],w('so',62.04)-.4);
hl([['So',w('so',62.04)],['why',w('why',62.14)],["isn't",w("isn't",62.36)],[B],['everyone',w('everyone',62.53),'g'],['doing',w('doing',62.83)],['it?',w('it',63.12)]],w('three',63.85)-.3);
hl([['Three',w('three',63.85),'g'],['reasons.',w('reasons',64.11)]],w('one',65.38)-.4);
hl([['1.',w('one',65.38),'t'],['Speed.',w('speed',65.93)]],w('close',67.66)-.35);
hl([['Closed',w('close',67.66),'r'],['in',w('in',68)],[B],['milliseconds.',w('milliseconds',68.13),'r']],w('two',69.61)-.4);
hl([['2.',w('two',69.61),'g'],['Costs.',w('costs',70.28)]],w('every',71.35)-.3);
hl([['Every',w('every',71.35)],['trade',w('trade',71.57)],[B],['has',w('has',71.91)],['fees.',w('fees',72.13),'r']],w('if',73.07)-.35);
hl([['Fees',w('fees',73.27),'r'],['bigger',w('bigger',73.61)],['than',w('than',73.82)],['the',w('the',73.95)],['gap?',w('gap',74.03),'g'],['|'],['Nothing',w('nothing',74.76)],['left.',w('left',74.97)]],w('three',76.13)-.4,{fs:WIDE?74:TALL?80:68});
hl([['3.',w('three',76.13),'r'],['You',w('you',76.72)],['need',w('need',76.85)],[B],['both',w('both',77.02),'g'],['sides.',w('sides',77.31),'g']],w('think',78.34)-.3);
hl([['A',w('a',78.55)],['pair',w('pair',78.64),'g'],['of',w('of',78.81)],['shoes.',w('shoes',78.89)]],w('one',79.83)-.35);
hl([['One',w('one',79.83)],['shoe',w('shoe',80.03)],['on',w('on',80.21)],['its',w('its',80.33)],['own?',w('own',80.46)]],w("it's",82.35)-.3);
hl([['No',w('no',82.47),'r'],['use',w('use',82.64)],['at',w('at',82.81)],['all.',w('all',82.9)]],w('and',83.72)-.35);
hl([['Both',w('both',83.78)],['must',w('must',84.54)],['settle',w('settle',84.76)],[B],['by',w('by',85.57)],['the',w('the',85.74)],['same',w('same',85.87),'g'],['rules.',w('rules',86.17),'g']],w("that's",87.34)-.4,{fs:WIDE?80:TALL?84:72});
hl([["That's",w("that's",87.34)],["Parity's",w("parity's",87.76),'g'],['work.',w('technology',88.23)]],w('it',89.74)-.35);
hl([['It',w('it',89.74)],['compares',w('compares',89.8),'t'],['prices.',w('prices',90.19)]],w('it',92.15)-.35);
hl([['It',w('it',92.15)],['matches',w('matches',92.19),'t'],[B],['the',w('the',92.54)],['same',w('same',92.71)],['question.',w('question',93.05)]],w('it',94.85)-.35);
hl([['It',w('it',94.85)],['checks',w('checks',94.89),'t'],[B],['every',w('the',95.15)],['part.',w('costs',95.24)]],w('and',98.97)-.35);
hl([['Only',w('only',99.03)],['then,',w('then',99.25)],['it',w('it',99.67)],['acts.',w('acts',99.89),'g']],w('so',101.14)-.4);
hl([['So',w('so',101.14)],['now',w('now',101.28)],['you',w('you',101.41)],['know.',w('know',101.54),'g']],w('arbitrage',102.29)-.3);
hl([['Not',w("isn't",102.73),'r'],['predicting',w('predicting',102.94)],[B],['who',w('who',103.41)],['wins.',w('wins',103.54)]],w("it's",104.67)-.35);
hl([['Two',w('two',105.22),'g'],['prices',w('prices',105.48),'g'],[B],['for',w('for',105.99)],['the',w('the',106.16)],['same',w('same',106.25)],['thing.',w('thing',106.54)]],w('simple',108.92)-.35);
hl([['Simple',w('simple',108.92),'t'],['to',w('to',109.16)],['understand.',w('understand',109.33)]],w('hard',110.39)-.35);
hl([['Hard',w('hard',110.39),'g'],['to',w('to',110.54)],['do',w('do',110.67)],['by',w('by',110.8)],['hand.',w('hand',110.92)]],tEnd-.12,{fs:WIDE?100:TALL?104:90});
HL.forEach((h,i)=>{const n=HL[i+1];if(n&&n.ws[0][1]>0)h.out=Math.min(h.out,n.ws[0][1]-.32)});
/* small print */
const m0=WIDE?46:36,tpY=TALL?150:WIDE?40:30;$('clk').style.cssText+=`right:${m0+6}px;top:${tpY}px;font-size:${WIDE?22:23}px`;$('chap').style.cssText+=`left:${m0+6}px;top:${tpY}px;font-size:${WIDE?22:23}px`;
const CHN=[[0,'01','TWO PRICES'],[w('prediction',18.1)-.2,'02','THE SAME STREET'],[w('question',25.8)-.3,'03','AN EXAMPLE'],[w('now',43.3)-.3,'04','BOTH ENDINGS'],[w('ninety',53.5)-.3,'05','THE GAP'],[w('so',62)-.3,'06','THREE REASONS'],[w("that's",87.3)-.3,'07',"PARITY'S WORK"],[w('so',101.1)-.3,'08','NOW YOU KNOW']];
function hud(t){let i=CHN.length-1;while(CHN[i][0]>t)i--;const p=i?eo(P(t,CHN[i][0],.5)):1;$('chap').innerHTML=`<div style="transform:translateY(${(1-p)*110}%)"><b>${CHN[i][1]}</b>${CHN[i][2]}</div>`;$('bar').style.width=cl(t/TT)*100+'%'}
/* captions on the tall pictures: the spoken word lit */
const CAP=[];{let g=[];const push=()=>{if(g.length)CAP.push(g);g=[]};VO.words.forEach(q=>{if(g.length&&(q[1]-g[g.length-1][2]>.5||g.map(x=>x[0]).join(' ').length+q[0].length>27))push();g.push(q);if(/[.!?:]$/.test(q[0])||/,$/.test(q[0])&&g.map(x=>x[0]).join(' ').length>12)push()});push();for(let i=1;i<CAP.length;i++)if(CAP[i].length==1&&CAP[i-1].length>2&&CAP[i][0][1]-CAP[i-1].at(-1)[2]<.5)CAP[i].unshift(CAP[i-1].pop())}
const cE=$('cap');cE.style.cssText=`top:${TALL?1560:1215}px;width:${W-80}px;font-size:${TALL?56:50}px`;
function cap(t){if(WIDE)return;let on='';for(let i=0;i<CAP.length;i++){const g=CAP[i],a=g[0][1]-.04,b=Math.min(g[g.length-1][2]+.4,CAP[i+1]?CAP[i+1][0][1]-.04:1e9);if(t>=a&&t<b&&t<tEnd-.1){on='<span>'+g.map(q=>t>=q[1]-.03&&t<q[2]+.12?`<b>${q[0]}</b>`:q[0]).join(' ')+'</span>';break}}if(cE._h!==on){cE._h=on;cE.innerHTML=on}}
/* the closing card. SITE: he is already on the page, so the next step is there. SOCIAL: the address. */
const site=VAR=='site',kp=site?w('keep',115.3):0,tp=site?w('tap',118.9):w('see',115.5),jb=site?w('join',119.6):w('mtg',116.6),fr=site?w('free',120.8):w('slash',118.4);
$('e0').textContent='HOW DOES ARBITRAGE WORK?';$('e1').innerHTML='Now you <u>know.</u>';$('e2').innerHTML=site?'<b>Next: is it crypto trading?</b><em id="ar">↓</em>':'<b>See the full picture</b>';$('btn').textContent=site?'JOIN PARITY NOW':'mtgtribe.com/parity';$('e4').textContent=site?'Create your free account':"It's all explained there, step by step.";$('e5').innerHTML='Example prices. Results are never guaranteed. Arbitrage involves'+(WIDE?' ':'<br>')+'execution, liquidity and settlement risks.';
const pos=WIDE?[170,226,452,610,790,960]:TALL?[430,500,760,990,1180,1400]:[190,250,480,680,850,1080],fz=WIDE?[30,170,50,66,46,25]:TALL?[36,150,54,64,50,30]:[32,140,48,62,46,28];
['e0','e1','e2','e3','e4','e5'].forEach((k,i)=>{$(k).style.top=pos[i]+'px';$(k).style.fontSize=fz[i]+'px'});$('mk').innerHTML='';
function endR(t){const on=t>=tEnd-.1;$('end').style.visibility=on?'visible':'hidden';$('hud').style.opacity=on?0:1;if(!on)return;const st=(i,a,dy=46)=>{const q=eo(P(t,a,.7));$(i).style.opacity=cl(q*1.3);$(i).style.transform=`translateY(${(1-q)*dy}px)`};st('e0',tEnd);st('e1',w('idea',113.7)-.15,70);st('e5',w('guaranteed',112.7)-.5);st('e2',site?kp-.1:tp-.1);st('e3',site?tp-.15:jb-.2,70);st('e4',fr-.25);
 if(site)$('ar').style.transform=`translateY(${sin(t*5)*9}px)`;const z=t-(site?tp:jb),k=1+.02*sin(z*4.2)*(z>.7?1:0)+.07*pu(t,jb-.1,.6);$('btn').style.transform=`scale(${k})`;const n=sin(t*6)*9;$('f1').style.transform=`translateX(${n}px)`;$('f2').style.transform=`translateX(${-n}px)`}
function R(t){world(t);hlR(t);hud(t);cap(t);endR(t)}
window.QA=()=>{const r=[];for(const h of HL)if(h.e.style.visibility=='visible'){for(const i of h.is){const b=i.getBoundingClientRect();if(b.left<16||b.right>W-16)r.push(['edge',i.textContent])}if(h.e.getBoundingClientRect().height>(WIDE?130:260))r.push(['lines',h.e.textContent])}if($('end').style.visibility=='visible')for(const i of['e0','e1','e2','btn','e4','e5']){const b=$(i).getBoundingClientRect();if(b.right>W||b.left<0||b.bottom>H-8)r.push(['end',i])}return r};
window.INFO={T:TT,END:VO.end,tEnd,FAST};
document.fonts.load('800 80px "Inter Display"').then(()=>Promise.all(['900 80px "Inter Display"','700 20px "JetBrains Mono"','700 20px "Inter"','60px "Noto Color Emoji"'].map(f=>document.fonts.load(f)))).then(()=>{R(0);window.READY=true});
