"""PRENET promo 4 "150,000+ In 30 Days. Final Phase Of Prelaunch." (episode 10, the promo 1 template): MTG's word times (HeyGen, V3) -> timeline.js for the stage and mixcues.json for the mix.

  python3 gen_tl.py VOICE.json OUT_DIR [AVATAR_FRAMES]

The script's words (with punctuation) carry the captions; HeyGen's times place them. LEAD seconds of picture come first
(frame 0 is the hook, so the first frame works as a preview); the end card holds TAIL seconds after the last word."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import PARAS

LEAD, TAIL, FPS = 0.35, 4.2, 30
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
SHOW = {'mtg': 'MTG', 'prenet': 'PRENET', 'prenets': "PRENET's", 'whatsapp': 'WhatsApp', 'nex': 'NEX', 'zoom': 'Zoom'}
KEY = {'launched', 'days', 'latest', 'news', 'members', 'countries', 'territories', 'month', 'final', 'phase', 'prelaunch', 'doors', 'open',
       'projects', 'free', 'after', 'coming', 'videos', 'personalize', 'share', 'christmas', 'languages', 'gift', 'nothing', 'place',
       'pressure', 'promises', 'learn', 'decide', 'whatsapp', 'group', 'zoom', 'started', 'outside'}
toks, j = [], 0
while j < len(words):
    seq = [norm(x['w']) for x in words[j:j + 7]]
    if seq[:5] == ['mtg', 'tribe', 'dot', 'com', 'slash'] and len(seq) >= 6:
        toks.append(dict(w='mtgtribe.com/' + seq[5], a=words[j]['a'], b=words[j + 5]['b'], url=1, end=words[j + 5]['w'][-1] in '.?!', comma=words[j + 5]['w'][-1] == ',')); j += 6; continue
    if seq[:5] == ['two', 'hundred', 'and', 'thirty', 'five']:
        toks.append(dict(w='235', a=words[j]['a'], b=words[j + 4]['b'], k=1)); j += 5; continue
    if seq[:5] == ['one', 'hundred', 'and', 'fifty', 'thousand']:
        toks.append(dict(w='150,000', a=words[j]['a'], b=words[j + 4]['b'], k=1)); j += 5; continue
    if seq[0] == 'thirty':
        toks.append(dict(w='30', a=words[j]['a'], b=words[j]['b'], k=1)); j += 1; continue
    x = words[j]; w = x['w'].rstrip(',?!.')
    toks.append(dict(w=SHOW.get(norm(w), w), a=x['a'], b=x['b'], k=int(norm(w) in KEY), end=x['w'][-1] in '.?!', comma=x['w'][-1] == ','))
    j += 1
WEAK = {'the', 'a', 'an', 'in', 'at', 'to', 'of', 'and', 'for', 'your', 'my', 'is', 'you', 'who', 'every', 'same', 'new', 'one', 'that'}
SPLIT = {'prenet says it is now entering the final phase of its prelaunch': [3, 3, 3, 3],   # "final phase" stays together
         'before the projects start': [4],
         'new videos that explain prenet in a simple way': [2, 3, 4]}
def lines(cl):
    key = ' '.join(norm(x['w']) for x in cl)
    if key in SPLIT:
        out, i = [], 0
        for m in SPLIT[key]: out.append(cl[i:i + m]); i += m
        return out
    if cl[-1].get('url') and len(cl) == 3 and len(cl[0]['w']) <= 3: return [cl]          # "Go to mtgtribe.com/prenet" stays one line (MTG, 17 Dec 2026: a lone "Go" flashed for 0.15 s)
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
        C.append(dict(t0=ln[0]['a'] - 0.06, t1=ln[-1]['b'] + 0.25, e=int(bool(ln[-1].get('end'))), w=[dict(w=y['w'], a=y['a'], k=y.get('k', 0), url=y.get('url', 0)) for y in ln]))
# a lone word joins the line before it when they belong to one sentence and fit
M = []
for c in C:
    if M and not M[-1].get('e') and len(c['w']) == 1 and len(M[-1]['w']) <= 3 and c['t0'] - M[-1]['t1'] < 0.3 and not c['w'][0]['url'] and len(' '.join(w['w'] for w in M[-1]['w'] + c['w'])) <= 24: M[-1]['w'] += c['w']; M[-1]['t1'] = c['t1']
    else: M.append(c)
C = M
for i in range(len(C) - 1): C[i]['t1'] = min(C[i]['t1'], C[i + 1]['t0'] - 0.02)

END_VO = words[-1]['b']; T = round(END_VO + TAIL, 2)
F = lambda p: first(p)
def out(p, nxt): return first(nxt) - 0.2
P = [p for p, _ in PARAS]
cue = dict(fa=words[0]['a'], endVo=END_VO, T=T)
for i, p in enumerate(P):
    cue[p + '0'] = first(p); cue[p + 'Out'] = (first(P[i + 1]) - 0.2) if i + 1 < len(P) else T
cue.update(
    thousand=find('thousand'), days=find('days'), launched=find('launched'),
    latest=find('latest'), news=find('news'),
    one2=find('one', F('num')), thousand2=find('thousand', F('num')), members=find('members'), two=find('two', F('num')),
    countries=find('countries'), territories=find('territories'), month=find('month'),
    big=find('big'), says=find('says'), finalw=find('final', F('final')), phase=find('phase', F('final')), pre2=find('prelaunch', F('final')),
    doors=find('doors'), openw=find('open', F('mean')), projects=find('projects'), regw=find('registration'), freem=find('free', F('mean')),
    everyone=find('everyone'), after=find('after', F('mean')), placed=find('placed'),
    coming=find('coming'), videos=find('videos'), personalize=find('personalize'), share=find('share'), contacts=find('contacts'),
    plus=find('plus'), christmas=find('christmas'), languages=find('languages'),
    festive=find('festive'), gift=find('gift'), nothing=find('nothing'), freeg=find('free', F('gift')),
    pressure=find('pressure'), promises=find('promises'), learnw=find('learn'), decide=find('decide'),
    url1=find('mtg', F('cta1')), claim=find('claim', F('cta1')),
    wa=find('whatsapp', F('group')), url2=find('mtg', F('group')), zl=find('zoom', F('group')),
    final3=find('final', F('cta2')), started=find('started'), outside=find('outside'), url3=find('mtg', F('cta2')))
cue['url1end'] = find('prenet', cue['url1']) + 0.3
sw_ = [cue[p + 'Out'] for p in P[:-1]]
sfx = {'whoosh': sw_,
       'pop': [cue[k] for k in ('thousand', 'launched', 'latest', 'thousand2', 'countries', 'month', 'phase', 'doors', 'regw', 'placed',
                                'videos', 'personalize', 'christmas', 'gift', 'freeg', 'learnw', 'url1', 'url2', 'url3')],
       'tick': [cue[k] for k in ('days', 'members', 'says', 'openw', 'projects', 'after', 'share', 'contacts', 'languages', 'nothing',
                                 'pressure', 'promises', 'decide', 'zl', 'started')],
       'click': [cue[k] for k in ('big', 'coming', 'festive', 'claim', 'wa', 'outside')]}
for k in sfx: sfx[k] = [round(t, 3) for t in sfx[k]]
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'timeline.js'), 'w').write('window.TL=' + json.dumps(dict(fps=FPS, T=T, lead=LEAD, avn=AVN, cue=cue, caps=C), separators=(',', ':')) + ';\n')
json.dump(dict(T=T, lead=LEAD, end_vo=END_VO, sfx=sfx), open(os.path.join(OUT, 'mixcues.json'), 'w'), indent=1)
print('T', T, 's | voice ends', round(END_VO, 2), '| captions', len(C), '| longest', max(len(c['w']) for c in C))
