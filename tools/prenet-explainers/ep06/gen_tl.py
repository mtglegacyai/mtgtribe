"""PRENET explainer 6 (built on explainer 5): MTG's word times (HeyGen, V3) -> timeline.js for the stage and mixcues.json for the mix.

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
SHOW = {'mtg': 'MTG', 'prenet': 'PRENET', 'prenets': "PRENET's", 'whatsapp': 'WhatsApp', 'nex': 'NEX', 'signup': 'sign-up', 'optin': 'opt in'}
KEY = {'financial', 'advice', 'personal', 'licensed', 'prescription', 'name', 'education', 'recipe', 'anyone', 'decide', 'smart', 'learning',
       'decisions', 'investment', 'free', 'nothing', 'university', 'doing', 'blockchain', 'trading', 'virtual', 'countries', 'community',
       'whatsapp', 'group', 'updates', 'presentations', 'place', 'learn', 'first'}
# spoken addresses and numbers become what people read and type: one token each, timed from its first word
toks, j = [], 0
while j < len(words):
    seq = [norm(x['w']) for x in words[j:j + 6]]
    if seq[:5] == ['mtg', 'tribe', 'dot', 'com', 'slash'] and len(seq) == 6:
        toks.append(dict(w='mtgtribe.com/' + seq[5], a=words[j]['a'], b=words[j + 5]['b'], url=1, end=words[j + 5]['w'][-1] in '.?!')); j += 6; continue
    if seq == ['one', 'hundred', 'and', 'twenty', 'four', 'thousand']:
        toks.append(dict(w='124,000', a=words[j]['a'], b=words[j + 5]['b'], k=1)); j += 6; continue
    if seq[:5] == ['two', 'hundred', 'and', 'thirty', 'two']:
        toks.append(dict(w='232', a=words[j]['a'], b=words[j + 4]['b'], k=1)); j += 5; continue
    x = words[j]; w = x['w'].rstrip(',?!.')
    toks.append(dict(w=SHOW.get(norm(w), w), a=x['a'], b=x['b'], k=int(norm(w) in KEY), end=x['w'][-1] in '.?!', comma=x['w'][-1] == ','))
    j += 1
WEAK = {'the', 'a', 'an', 'in', 'at', 'to', 'of', 'and', 'for', 'your', 'my', 'is', 'you', 'who', 'every', 'same', 'new', 'one', 'that'}
def lines(cl):
    if cl[-1].get('url') and len(cl) > 2: return lines(cl[:-2]) + [cl[-2:]]          # an address stands with its 'at' only
    chars = sum(len(x['w']) + 1 for x in cl)
    n = max(-(-len(cl) // 5), -(-chars // 24)); n = min(n, len(cl)); size = [len(cl) // n + (1 if i < len(cl) % n else 0) for i in range(n)]   # short lines: never two rows on a phone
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
    if M and len(c['w']) == 1 and len(M[-1]['w']) <= 3 and c['t0'] - M[-1]['t1'] < 0.3 and not c['w'][0]['url'] and len(' '.join(w['w'] for w in M[-1]['w'] + c['w'])) <= 24: M[-1]['w'] += c['w']; M[-1]['t1'] = c['t1']
    else: M.append(c)
C = M
for i in range(len(C) - 1): C[i]['t1'] = min(C[i]['t1'], C[i + 1]['t0'] - 0.02)

END_VO = words[-1]['b']; T = round(END_VO + TAIL, 2)
cue = dict(
    fa=words[0]['a'], actually=find('actually'), hookOut=first('what') - 0.25,
    what0=first('what'), personal=find('personal'), licensed=find('licensed'), situation=find('situation'), rx=find('prescription'), name=find('name', first('what')),
    edu0=first('edu'), recipe=find('recipe'), anyone=find('anyone'), decide=find('decide'), eduOut=first('smart') - 0.2,
    smart0=first('smart'), chasing=find('chasing'), learning=find('learning'), decisions=find('decisions'), smartOut=first('prenet') - 0.2,
    prenet0=first('prenet'), notfa=find('financial', first('prenet')), invest=find('investment'), free=find('free', first('prenet')), nothing=find('nothing', first('prenet')), prenetOut=first('nex') - 0.2,
    nex0=first('nex'), nexw=find('nex'), uni=find('university'), doing=find('doing'), ai=find('artificial'), chain=find('blockchain'), trading=find('trading'),
    virtual=find('virtual'), stake=find('stake'), nexOut=first('proof') - 0.2,
    proof0=first('proof'), countries=find('countries'), community=find('community', first('proof')), proofOut=first('cta1') - 0.15,
    cta10=first('cta1'), claim=find('claim'), url1=find('mtg', first('cta1')), url1end=last('cta1'),
    grp0=first('group'), wa=find('whatsapp'), url2=find('mtg', first('group')), upd=find('updates'), pres=find('presentations'),
    end0=first('cta2'), learn2=find('learn', first('cta2')), edu2=find('education', first('cta2')), url3=find('mtg', first('cta2')), endVo=END_VO, T=T)
sfx = {'whoosh': [cue['hookOut'], cue['eduOut'], cue['smartOut'], cue['prenetOut'], cue['nexOut'], cue['proofOut'], cue['grp0'] - 0.15, cue['end0'] - 0.15],
       'pop': [cue['actually'], cue['rx'], cue['recipe'], cue['learning'], cue['free'], cue['uni'], cue['virtual'], cue['countries'], cue['url1'], cue['url2'], cue['url3'], cue['edu2']],
       'tick': [cue['personal'], cue['licensed'], cue['situation'], cue['anyone'], cue['decide'], cue['decisions'], cue['notfa'], cue['invest'], cue['nothing'],
                cue['ai'], cue['chain'], cue['trading'], cue['upd'], cue['pres']] + [cue['url1'] + x for x in (0.55, 0.95, 1.35)],
       'click': [cue['claim'], cue['wa'], cue['chasing']]}
for k in sfx: sfx[k] = [round(t, 3) for t in sfx[k]]
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'timeline.js'), 'w').write('window.TL=' + json.dumps(dict(fps=FPS, T=T, lead=LEAD, avn=AVN, cue=cue, caps=C), separators=(',', ':')) + ';\n')
json.dump(dict(T=T, lead=LEAD, end_vo=END_VO, sfx=sfx), open(os.path.join(OUT, 'mixcues.json'), 'w'), indent=1)
print('T', T, 's | voice ends', round(END_VO, 2), '| captions', len(C), '| longest', max(len(c['w']) for c in C))
for k, v in cue.items(): print(f'  {k:10s} {v:6.2f}')
