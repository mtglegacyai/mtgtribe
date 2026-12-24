/* When Does My Money Start Working?: the headlines, the chapters and the closing card. */
'use strict';
hl('Deposit t:sent.',0,q('you',1.9)-.25,{at0:1,fs:WIDE?100:TALL?106:90});
hl('Dashboard: g:nothing?',2.4,q('probably',5.3)-.25);
hl('Not t:morning=morning t:yet=yet | at the bakery.',5.7,q('a',8.7)-.4);
hl('A bakery works | in t:three t:days.',9,q('today',10.9)-.25);
hl('Dough. Baked. | On the g:shelf.',11.5,q('parity',16.2)-.3);
hl('Parity: t:three t:days t:too.',16.2,q('posted',20.6)-.35);
hl('t:Posted: in your | dashboard.',20.6,q('trades',23.5)-.3);
hl('g:Trades: your | funds go to work.',23.5,q('results',26.6)-.3);
hl('t:Results: you | see how it went.',26.6,q("let's",29.8)-.4);
hl('Let\'s g:try g:it.',29.8,q('you',31)-.25);
hl('Sent on t:Monday | t:afternoon.',31.1,q("it's",33.4)-.35);
hl('Posted g:Monday.',33.5,q('it',35.1)-.35);
hl('Trades g:Tuesday.',35.2,q('and',36.8)-.3);
hl('Results t:Wednesday.=wednesday',36.8,q('but',39.2)-.4);
hl('Closing time: | g:7 g:PM.=evening',40.3,q('send',45.1)-.4);
hl('Sent g:after g:seven?',45.1,q('and',47)-.15);
hl('Posted t:Tuesday.',47.5,q('it',49.1)-.3);
hl('Trades t:Wednesday.',49.2,q('and',50.2)-.12);
hl('Results t:Thursday.',50.4,q('nothing',52.4)-.35);
hl('Nothing is lost. | It moves g:one g:day.',52.4,q('not',56)-.4);
hl('Not in t:Panama?',56,q('now',61.1)-.4);
hl('Keep a little | of g:today\'s=today g:dough.=dough',64.4,q('when',67.5)-.35);
hl('A g:profit is posted.',67.6,q("it's",70.8)-.35);
hl('Added to what | trades t:next.',70.9,q("that's",73.8)-.35);
hl('That\'s g:compounding.',73.8,q('and',75.6)-.4);
hl('Not every day | is the t:same.',76.5,q('results',78.5)-.3);
hl('Up and down. | g:Never g:guaranteed.=guaranteed',78.9,q('so',81.9)-.4);
hl('So now you t:know.',81.9,q('posted',82.9)-.2);
hl('One day t:after | t:the t:other.',85.4,q('and',86.9)-.3);
hl('Send it before g:seven.',87.1,tEnd-.35);
CHN=[[0,'01','THE QUESTION'],[q('a',8.7)-.3,'02','THREE DAYS'],[q("let's",29.8)-.3,'03','AN EXAMPLE'],[q('but',39.2)-.3,'04','CLOSING TIME'],[q('not',56)-.3,'05','YOUR CLOCK'],[q('now',61.1)-.3,'06','COMPOUNDING'],[q('and',75.6)-.3,'07','EVERY DAY IS DIFFERENT'],[q('so',81.9)-.3,'08','NOW YOU KNOW']];
NOTE=t=>t>q('open',2)&&t<q('probably',5.3)?'EXAMPLE SCREEN':t>q('see',28.4)-.4&&t<q("let's",29.8)-.3?'EXAMPLE CHART':t>q("let's",29.8)&&t<q('but',39.2)-.3||t>q('send',45.1)&&t<q('not',56)-.3?'EXAMPLE WEEK':t>q('when',67.5)&&t<q('and',75.6)-.3?'EXAMPLE':'';
{const a=tEnd;ending({a,ar:1,q:'WHEN DOES IT START WORKING?',l1:'Your week is <u>waiting.</u>',s:{n:'Already a member? Check your clock, then Funds',u:'Create your free account'},m:{n:'See the whole calendar',u:'Posted. Trades. Results.'},risk:'Results are never guaranteed. Prediction markets involve risk.|Terms as Parity publishes them today, they can change.',
 t:site?[a+.05,q('already',94.4)-.1,a+.3,q('join',91.9),q('create',92.8)-.1,a+.9]:[a+.05,a+.2,q('mtg',90.5)-.3,q('mtg',90.5),q('slash',92.2)-.2,a+.9]})}
START();
