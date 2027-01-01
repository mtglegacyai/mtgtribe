# the first film's own sounds, moved to their new places, then one soft sound for each thing that happens in the four new scenes
import json as _j,re as _r,sys as _y
_H=_y.modules['__main__'].H+'/..'; _J=lambda p:_j.loads(open(p).read().split('=',1)[1].rstrip().rstrip(';'))['site']['words']
_S=[('o',0,1414),('n',238,951),('o',1414,1830),('n',951,1508),('o',1830,3310),('o',3385,3789),('n',1508,2635),('n',2635,3411),('o',3789,5144)]
def _map(k,t):
    f=0
    for s,a,b in _S:
        if s==k and a/30<=t<b/30: return t-a/30+f/30
        f+=b-a
    return None if t<5144/30 else t
def _w(W,lim):
    def g(k,a):
        b=min((x for x in W if _r.sub(r"[^a-z']",'',x[0].lower())==k),key=lambda x:abs(x[1]-a)); assert abs(b[1]-a)<lim,(k,a,b); return b[1]
    return g
_O=_J(_H+'/words.js'); _N=_J(_H+'/more/words.js')
def _f(k): return lambda n,t,g:(fx(n,_map(k,t),g) if _map(k,t) is not None else None)
_e=dict(fx=_f('o'),w=_w(_O,1.2),va=va,T=5144/30,END=166.272); exec(open(_H+'/sfx.py').read(),_e)
for t in (2127,3100,6111,6887): fx('swish',t/30-.3,.12)
_g=dict(fx=_f('n'),w=_w(_N,.9)); exec('''
def P(k,a,d=-.12,g=.11): fx('pop',w(k,a)+d,g)
def D(k,a,d=-.05,g=.1): fx('ding',w(k,a)+d,g)
def K(k,a,d=-.05,g=.12): fx('knock',w(k,a)+d,g)
def S(k,a,d,g=.12): fx('swish',w(k,a)+d,g)
# what we do
for i in range(3): fx('pop',8.1+i*.45,.08)
S('join',10.4,-.1,.08); D('live',10.7,0,.1)
for i in range(6): fx('pop',w('live',10.7)+i*.09,.05)
P('trainings',12.3); D('together',12.7,-.05,.12); K('miss',13.6,0,.1); S('watch',14.7,-.1,.07); D('replay',15); P('talk',16.3); P('ask',17.4); P('questions',17.6,-.1,.09); D('help',18.8); P('nobody',19.9); D('alone',21.1,-.2,.08)
P('welcome',22.1); S('new',22.9,-.4,.05); D('family',23.5,0,.13); K('celebrate',24.5,.1,.12); D('step',25.3,0,.13); P('small',26.7); P('worked',28.2,-.15); D('worked',28.2,.05,.07); K("didn't",29.2,-.1,.1); P('learn',30.6,-.5,.07); D('hard',30.9,.4,.1)
# the truth
P('honest',32.3); K('sometimes',35.1,-.15,.13); S('disappoint',36.5,-.1,.1); K('disappoint',36.5,.25,.08)
for k,a in (('coin',38.7),('token',39.5),('stock',40.5)): P(k,a); D(k,a,.05,.07)
S('crash',41,-.1,.12); K('crash',41,.25,.16); K('crash',41,.42,.1); K('hurt',42.1,0,.08); P('hope',45.3); P('income',45.9,-.1,.09)
for k,a in (('coin',47.3),('token',48.3),('stock',49.4)): K(k,a,-.05,.11); D(k,a,.1,.08)
D('stock',49.4,.3,.12)
# respect
for i in range(7): fx('knock',w('built',51.6)-.25+i*.09,.07)
D('respect',52,0,.13); S('spam',53.1,-.3,.07); K('group',53.6,0,.13); P('link',54.9); S('disappear',55.3,0,.09); P('messages',57.4); K('scammers',60.1,0,.1)
for k,a in (('block',61.5),('ban',62.4),('report',63.4)): K(k,a,0,.16)
S('them',63.7,.3,.1); D('them',63.7,.55,.1); P('password',65.6,-.4); fx('click',w('password',65.6)+.15,.14); P('secret',66.7); fx('click',w('words',67.5)+.05,.14)
P('guaranteed',68.9,-.2); K('profits',69.5,.05,.14); P('pressure',70.7,-.4,.08); K('anyone',71,0,.14); P("beginner's",73.1); S('expert',74.8,-.5,.06); P('once',75.5,0,.1); D('beginner',75.9,0,.1)
P('please',76.9); D('tribe',79.7,0,.09); D('me',80.9,0,.1); S('yourself',82.9,-.9,.05); D('yourself',82.9,0,.13)
for i in range(7): fx('ding',w('teach',84.1)+i*.16,.035)
P('same',85); D('others',87.1,-.05,.14)
# never give up
K('perfect',88.5,0,.07)
for i in range(3): fx('knock',w('some',92)-.05+i*.3,.1)
S('fall',93,-.15,.1); K('fall',93,.36,.17); K('is',96.5,0,.07); D('up',97.8,0,.14)
for i in range(4): fx('swish',w('dust',98.4)+i*.17,.05)
for i,d in enumerate((.3,.55,.8,1.2,1.55,1.85)): fx('knock',w('try',99.8)+.38+d-.2,.07)
P('wiser',100.5); D('believing',102.8,0,.1); P('story',104.4,-.4); fx('click',w('finished',105.2)-.3,.06); fx('click',w('finished',105.2)+.1,.06); S('situation',106.3,0,.06); D('change',107,0,.13)
for i in range(5): fx('pop',w('can',106.8)-.1+i*.09,.05)
S('goals',108.1,-.4,.06); D('reach',109,0,.14); P('rise',110.2); K('reach',110.9,0,.07); D('lift',112,0,.11); P('someone',112.3,.2); D('you',113.1,0,.14)
''',_g)
