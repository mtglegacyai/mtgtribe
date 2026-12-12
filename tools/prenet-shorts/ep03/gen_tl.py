"""ClickBaitPays shorts: MTG's word times (HeyGen, V3) -> timeline.js for the stage and mixcues.json for the mix.
Built on the PRENET explainers' gen_tl.py (tools/prenet-explainers/ep04), made generic: the stage finds its own cues by word.

  python3 gen_tl.py VOICE.json OUT_DIR [AVATAR_FRAMES]

The script's words (with punctuation) carry the captions; HeyGen's times place them. LEAD seconds of picture come first (frame 0
is the hook, so the first frame works as a preview); the end card holds TAIL seconds after the last word. The stage's elements name
their cue as "para:word" or "para:word#n" (data-c), so a new episode needs a new script, a new stage and SFX here, nothing else."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import PARAS
from cues import SHOW, KEY, TOKENS, SFX

LEAD, TAIL, FPS = 0.35, 4.2, 30
W = json.load(open(sys.argv[1]))['words']; OUT = sys.argv[2]; AVN = int(sys.argv[3]) if len(sys.argv) > 3 else 1
sw = [w for _, t in PARAS for w in re.sub(r'(\w)-(\w)', r'\1- \2', t).split()]   # HeyGen splits hyphenated words (sign-up)
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
assert [norm(x) for x in sw] == [norm(x[0]) for x in W], 'the voice does not match the script word for word'
pid = [p for p, t in PARAS for _ in re.sub(r'(\w)-(\w)', r'\1- \2', t).split()]
words = [dict(w=s, a=round(a + LEAD, 3), b=round(b + LEAD, 3), p=p) for s, (_, a, b), p in zip(sw, W, pid)]
for i in range(len(words) - 1):                       # join "sign-" "ups" back into one word
    if words[i]['w'].endswith('-') and words[i + 1]['w']:
        words[i]['w'] += words[i + 1]['w']; words[i]['b'] = words[i + 1]['b']; words[i + 1]['w'] = ''
words = [x for x in words if x['w']]

# spoken addresses and names become what people read: one token each, timed from its first word
toks, j = [], 0
while j < len(words):
    for seq, show, flag in TOKENS:
        n = len(seq)
        if [norm(x['w']) for x in words[j:j + n]] == seq:
            last = words[j + n - 1]['w']
            toks.append(dict(w=show, a=words[j]['a'], b=words[j + n - 1]['b'], url=int(flag == 'url'), k=int(flag == 'k'),
                             end=last[-1] in '.?!', comma=last[-1] in ',:', p=words[j]['p'])); j += n; break
    else:
        x = words[j]; w = x['w'].rstrip(',?!.:')
        toks.append(dict(w=SHOW.get(norm(w), w), a=x['a'], b=x['b'], k=int(norm(w) in KEY), end=x['w'][-1] in '.?!', comma=x['w'][-1] in ',:', p=x['p']))
        j += 1
WEAK = {'the', 'a', 'an', 'in', 'at', 'to', 'of', 'and', 'for', 'your', 'my', 'is', 'you', 'who', 'every', 'one', 'that', 'it', 'with', 'if', 'but', 'when'}
def lines(cl):
    if cl[-1].get('url') and len(cl) > 2: return lines(cl[:-2]) + [cl[-2:]]
    n = -(-len(cl) // 5); size = [len(cl) // n + (1 if i < len(cl) % n else 0) for i in range(n)]
    out, i = [], 0
    for k, m in enumerate(size):
        j = i + m
        if k < n - 1 and norm(cl[j - 1]['w']) in WEAK and m > 2 and j - 1 > i: j -= 1; size[k + 1] += 1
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
M = []
for c in C:
    if M and len(c['w']) == 1 and len(M[-1]['w']) <= 3 and c['t0'] - M[-1]['t1'] < 0.3 and not c['w'][0]['url']: M[-1]['w'] += c['w']; M[-1]['t1'] = c['t1']
    else: M.append(c)
C = M
for i in range(len(C) - 1): C[i]['t1'] = min(C[i]['t1'], C[i + 1]['t0'] - 0.02)

END_VO = words[-1]['b']; T = round(END_VO + TAIL, 2)
WD = [[x['p'], norm(x['w']), x['a'], x['b']] for x in words]          # every word, for the stage's own cues
def cue(spec):
    p, w = spec.split(':'); n = 1
    if '#' in w: w, n = w.split('#'); n = int(n)
    for q, ww, a, b in WD:
        if (p == '*' or q == p) and ww == w:
            n -= 1
            if n == 0: return a
    raise KeyError(spec)
first = {p: [x for x in WD if x[0] == p][0][2] for p, _ in PARAS}
sfx = {k: sorted(round((first[s[1:]] - 0.18) if s.startswith('^') else cue(s.split('+')[0]) + (float(s.split('+')[1]) if '+' in s else 0), 3)
                 for s in v) for k, v in SFX.items()}
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'timeline.js'), 'w').write('window.TL=' + json.dumps(dict(fps=FPS, T=T, lead=LEAD, avn=AVN, endVo=END_VO, first=first, words=WD, caps=C), separators=(',', ':')) + ';\n')
json.dump(dict(T=T, lead=LEAD, end_vo=END_VO, sfx=sfx), open(os.path.join(OUT, 'mixcues.json'), 'w'), indent=1)
print('T', T, 's | voice ends', round(END_VO, 2), '| captions', len(C), '| longest', max(len(c['w']) for c in C))
for p, a in first.items(): print(f'  {p:8s} {a:6.2f}')
