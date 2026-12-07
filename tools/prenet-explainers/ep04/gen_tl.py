"""PRENET explainer 4 (built on explainer 3, the pattern for every episode): MTG's word times (HeyGen, V3) -> timeline.js for the stage and mixcues.json for the mix.

  python3 gen_tl.py VOICE.json OUT_DIR [AVATAR_FRAMES]

The script's words (with punctuation) carry the captions; HeyGen's times place them. LEAD seconds of picture come first
(frame 0 is the hook, so the first frame works as a preview); the end card holds TAIL seconds after the last word."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import PARAS

LEAD, TAIL, FPS = 0.35, 3.9, 30
W = json.load(open(sys.argv[1]))['words']; OUT = sys.argv[2]; AVN = int(sys.argv[3]) if len(sys.argv) > 3 else 1
sw = [w for _, t in PARAS for w in re.sub(r'(\w)-(\w)', r'\1- \2', t).split()]   # HeyGen splits hyphenated words (sign-up, opt-in)
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
assert [norm(x) for x in sw] == [norm(x[0]) for x in W], 'the voice does not match the script word for word'
words = [dict(w=s, a=round(a + LEAD, 3), b=round(b + LEAD, 3)) for s, (_, a, b) in zip(sw, W)]
# join "sign-" "up" back into one caption word
for i in range(len(words) - 1):
    if words[i]['w'].endswith('-') and words[i + 1]['w']:
        words[i]['w'] += words[i + 1]['w']; words[i]['b'] = words[i + 1]['b']; words[i + 1]['w'] = ''
words = [x for x in words if x['w']]

pid, k = [], 0
for p, t in PARAS:
    n = len(t.split()); pid += [p] * n
for i, x in enumerate(words): x['p'] = pid[i]

def find(word, after=0.0, n=1):
    for x in words:
        if x['a'] >= after - 1e-6 and norm(x['w']) == word:
            n -= 1
            if n == 0: return x['a']
    raise KeyError(word)
def first(p): return [x for x in words if x['p'] == p][0]['a']
def last(p): return [x for x in words if x['p'] == p][-1]['b']

# what MTG says, as it shows in captions: the addresses as they are written, key words in gold
SHOW = {'mtg': 'MTG', 'prenet': 'PRENET', 'prenets': "PRENET's", 'whatsapp': 'WhatsApp', 'zoom': 'Zoom', 'two': '2', 'eleven': '11',
        'prelaunch': 'pre-launch', 'optin': 'opt-in'}
KEY = {'eleven', 'days', 'line', 'global', 'world', 'order', 'number', 'never', 'changes', 'higher', 'prelaunch', 'first', 'project', 'thousands',
       'free', 'two', 'minutes', 'optin', 'now', 'whatsapp', 'group', 'updates', 'zoom', 'wait', 'bigger', 'bakery'}
# spoken addresses and numbers become what people read and type: one token each, timed from its first word
toks, j = [], 0
while j < len(words):
    seq = [norm(x['w']) for x in words[j:j + 6]]
    if seq[:5] == ['mtg', 'tribe', 'dot', 'com', 'slash'] and len(seq) == 6:
        toks.append(dict(w='mtgtribe.com/' + seq[5], a=words[j]['a'], b=words[j + 5]['b'], url=1, end=words[j + 5]['w'][-1] in '.?!')); j += 6; continue
    if seq == ['sixtyfour', 'thousand', 'eight', 'hundred', 'and', 'sixtythree']:
        toks.append(dict(w='64,863', a=words[j]['a'], b=words[j + 5]['b'], k=1)); j += 6; continue
    x = words[j]; w = x['w'].rstrip(',?!.')
    toks.append(dict(w=SHOW.get(norm(w), w), a=x['a'], b=x['b'], k=int(norm(w) in KEY), end=x['w'][-1] in '.?!', comma=x['w'][-1] == ','))
    j += 1
WEAK = {'the', 'a', 'an', 'in', 'at', 'to', 'of', 'and', 'for', 'your', 'my', 'is', 'you', 'who', 'every', 'same', 'new', 'one', 'that'}
def lines(cl):
    if cl[-1].get('url') and len(cl) > 2: return lines(cl[:-2]) + [cl[-2:]]          # an address stands with its 'at' only
    n = -(-len(cl) // 5); size = [len(cl) // n + (1 if i < len(cl) % n else 0) for i in range(n)]
    out, i = [], 0
    for k, m in enumerate(size):
        j = i + m
        if k < n - 1 and norm(cl[j - 1]['w']) in WEAK and m > 2 and j - 1 > i: j -= 1; size[k + 1] += 1   # move a small word to the next line
        out.append(cl[i:j]); i = j
    return [x for x in out if x]
clauses, cur = [], []
for i, x in enumerate(toks):
    cur.append(x)
    if x.get('end') or x.get('url') or x.get('comma') or i == len(toks) - 1: clauses.append(cur); cur = []
C = []
for cl in clauses:
    for ln in lines(cl):
        C.append(dict(t0=ln[0]['a'] - 0.06, t1=ln[-1]['b'] + 0.25, w=[dict(w=y['w'], a=y['a'], k=y.get('k', 0), url=y.get('url', 0)) for y in ln]))
# a lone word joins the line before it when they belong to one sentence and fit
M = []
for c in C:
    if M and len(c['w']) == 1 and len(M[-1]['w']) <= 3 and c['t0'] - M[-1]['t1'] < 0.3 and not c['w'][0]['url']: M[-1]['w'] += c['w']; M[-1]['t1'] = c['t1']
    else: M.append(c)
C = M
for i in range(len(C) - 1): C[i]['t1'] = min(C[i]['t1'], C[i + 1]['t0'] - 0.02)

END_VO = words[-1]['b']; T = round(END_VO + TAIL, 2)
cue = dict(
    num=words[0]['a'], people=find('people'), days=find('eleven'), every=find('every'), line=find('line'), hookOut=first('what') - 0.25,
    what0=first('what'), gl=find('global'), world=find('world'), order=find('order'), everyone=find('everyone'), yours=find('your', first('what')),
    whatOut=first('ticket') - 0.2,
    ticket0=first('ticket'), bakery=find('bakery'), number=find('number', first('ticket')), never=find('never'), walks=find('walks'), higher=find('higher'),
    ticketOut=first('now') - 0.2,
    now0=first('now'), pre=find('prelaunch'), firstp=find('first', first('now')), launched=find('launched'), thousands=find('thousands'),
    day=find('day', first('now')), nowOut=first('free') - 0.2,
    free0=first('free'), free=find('free'), two=find('two'), opt=find('optin'), freeOut=first('cta1') - 0.15,
    cta10=first('cta1'), claim=find('take'), url1=find('mtg', first('cta1')), url1end=last('cta1'),
    grp0=first('group'), wa=find('whatsapp'), url2=find('mtg', first('group')), upd=find('updates'), zoom=find('zoom'),
    end0=first('cta2'), wait=find('wait'), bigger=find('bigger'), url3=find('mtg', first('cta2')), endVo=END_VO, T=T)
sfx = {'whoosh': [cue['hookOut'], cue['whatOut'], cue['ticketOut'], cue['nowOut'], cue['freeOut'], cue['grp0'] - 0.15, cue['end0'] - 0.15],
       'pop': [cue['days'], cue['line'], cue['gl'], cue['everyone'], cue['number'], cue['higher'], cue['pre'], cue['thousands'], cue['free'], cue['two'],
               cue['opt'], cue['url1'], cue['url2'], cue['url3']],
       'tick': [cue['people'], cue['world'], cue['order'], cue['bakery'], cue['never'], cue['walks'], cue['firstp'], cue['launched'], cue['upd'], cue['zoom'],
                cue['bigger']] + [cue['url1'] + x for x in (0.55, 0.95, 1.35)],
       'click': [cue['claim'], cue['wa']]}
for k in sfx: sfx[k] = [round(t, 3) for t in sfx[k]]
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'timeline.js'), 'w').write('window.TL=' + json.dumps(dict(fps=FPS, T=T, lead=LEAD, avn=AVN, cue=cue, caps=C), separators=(',', ':')) + ';\n')
json.dump(dict(T=T, lead=LEAD, end_vo=END_VO, sfx=sfx), open(os.path.join(OUT, 'mixcues.json'), 'w'), indent=1)
print('T', T, 's | voice ends', round(END_VO, 2), '| captions', len(C), '| longest', max(len(c['w']) for c in C))
for k, v in cue.items(): print(f'  {k:10s} {v:6.2f}')
