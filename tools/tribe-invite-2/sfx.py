# one soft sound for each thing that happens on the picture, on its word
def P(k,a,d=-.12,g=.11): fx('pop',w(k,a)+d,g)
def D(k,a,d=-.05,g=.1): fx('ding',w(k,a)+d,g)
def K(k,a,d=-.05,g=.12): fx('knock',w(k,a)+d,g)
def S(k,a,d,g=.12): fx('swish',w(k,a)+d,g)
# the flights between the places
for k,a,d in (('hi',16.1,-.55),('today',28.4,-.45),('what',32.8,-.45),('inside',39.4,-.45),('let',47.4,-.55),('multiple',57.7,-1.0),('and',71.2,-.5),("i'll",87.3,-.45),("here's",99.9,-.5),('the',115.2,-.45),('if',126.4,-.45),('so',129.5,-.5),('follow',135.8,-.5)): S(k,a,d)
# burned, and still here
for i in range(4): fx('click',w('money',2.7)-.2+i*.13,.07)
S('trust',4.2,-.6,.05); P('here',5.4); D('given',8.1,.1); P('over',10.9); K('start',12.5,.1); P('yesterday',13.2); D('now',15.1,0,.14)
P('mtg',17); P('architect',18.3,-.2,.07)
for k,a in (('tutorials',20.2),('explainers',20.9),('websites',22.3),('tiktok',23.9)): K(k,a,-.1); P(k,a,.3,.06)
K('thank',24.8,.3); D('life',27.4,0,.14)
P('inviting',29.2); D('tribe',31.6,-.1,.12); P('whatsapp',34.8); D('learn',36.2,0,.08); P('action',37.1); P('grow',38); D('together',38.2,.15,.1)
for k,a in (('tutorials',40.8),('explainers',41.7),('tips',42.8),('strategies',43.6)): K(k,a); D(k,a,.05,.07)
for i in range(6): fx('knock',w('opportunities',44.9)+.1+i*.11,.06)
P('upfront',48); P('one',49.8,-.1,.08)
for k,a in (('projects',51.6),('tools',52.4),('strategies',53.2),('coins',55)): S(k,a,-.25,.06); D(k,a,0,.09)
P('tokens',55.5)
# the farm
S('streams',58.1,-.5,.06); D('learning',60,-.1,.08)
for i in range(4): fx('pop',w('plants',62)+i*.2,.08)
K('bad',64.7,-.1,.08); P('other',65.7); D('family',66.9,0,.13); P('risk',68.9,-.1,.08); S('remove',70,-.4,.07)
P('welcome',72.8)
# the website
K('create',76.7,.2); P('websites',77); K('just',77.8,.1,.08); S('duplicate',79.4,-.2,.1); D('duplicate',79.4,.45,.1); P('you',80.2,.2)
for i in range(3): fx('knock',w('links',81)-.1+i*.15,.08)
D('built',81.3,.25,.1); P('traffic',83.1); P('sources',84,-.3,.07); D('find',86.2,0,.13)
# your own wallet
K('feet',89,.2,.13); K('create',89.9,.05,.15); P('wallet',91.2); fx('click',w('join',92.2),.1); fx('click',w('transact',92.7),.1); P('leader',95.8); S('leader',95.8,.15,.06); P('wallet',96.8); fx('click',w('keys',97.6)+.5,.13); fx('click',w('decisions',98.6)-.05,.12); D('decisions',98.6,.15,.13)
# your own tribe
P('challenge',100.5); D('own',101.8,-.05,.1); P("don't",103,-.3,.08); D('value',105.6)
for k,a in (('teach',106.6),('train',107.4),('coach',108.3)): P(k,a); D(k,a,.05,.07)
D('others',112.3,-.1,.1); D('teams',113.8,0,.13)
# the gym
P('gym',118.5); P('joining',119.6); K('fit',120.6,-.1,.09); K('showing',121.4,.45,.12); D('does',121.8,0,.13); P('videos',123.2); K('work',124.3,0,.1); P('someone',125.4); D('home',128.5,0,.13)
# the one step
P('step',130.1)
for i in range(8): fx('click',w('mtg',131.1)+i*.26,.035)
D('group',133.2,0,.08); fx('click',w('join',134),.15); D('join',134,.2,.14); P('tribe',134.7)
P('tiktok',136.2); P('whatsapp',140.1); P('attention',143.2); D('action',144.2,0,.12)
P('reminder',145.6,-.12,.07); P('research',149.1,-.12,.08); P('thank',150.4,0,.08)
P('like',151.9); P('share',152.5); P('comment',153.2); D('support',154.2,-.1,.09); D('massive',157.2); D('best',161.9,-.05,.15); P('mtg',162.9,-.1,.08)
fx('pop',END+.1,.12); fx('pop',END+.5,.1); D('one',165.7,2.0,.09)
