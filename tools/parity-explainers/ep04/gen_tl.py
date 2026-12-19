"""Parity explainer 4 (the compensation plan): the timeline. python3 gen_tl.py WORK VARIANT   (mtg | neutral | site)
-> stage/timeline-VARIANT.js and WORK/timeline-VARIANT.json.

WORK: voice-raw.json and voice-take.wav (Leo, one request with all three calls to action), clips.json (the length of each of Papi's clips).
Every word in full: each paragraph ends where the take really falls silent (80 ms under -50 dB). Papi never speaks: he reacts on Leo's words.
No em or en dashes."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS, CTA, BODY
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2]
FPS, LEAD, TAIL = 30, 0.35, 3.8
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
TAGW = {'deep', 'voice', 'serious', 'warm', 'excited'}
raw = [w for w in json.load(open(os.path.join(W, 'voice-raw.json')))['original_words'] if norm(w['text'])]
words, r = [], 0                                 # the delivery tags ([deep voice] ...) are timed like words: drop them where they are, at each
for tag, t in PARAS:                             # paragraph's start, never a real word ("three levels deep")
    for tw in tag.split():
        assert norm(raw[r]['text']) == norm(tw), (tag, raw[r]['text']); r += 1
    n = len(t.split()); words += raw[r:r + n]; r += n
x, sr = sf.read(os.path.join(W, 'voice-take.wav')); x = x.mean(1) if x.ndim > 1 else x
h = int(sr * 0.01); m = len(x) // h; env = 20 * np.log10(np.sqrt((x[:m * h].reshape(m, -1) ** 2).mean(1)) + 1e-9)
def real_end(e, nxt):
    a, b = int(e * 100), int((nxt - 0.05) * 100)
    for i in range(a, max(a, b - 8)):
        if (env[i:i + 8] < -50).all(): return max(e, i / 100)
    return max(e, b / 100)
P, i = [], 0
for k, (tag, t) in enumerate(PARAS):
    ws, i0 = [], i
    for want in t.split():
        w = dict(words[i]); i += 1
        while norm(w['text']) != norm(want) and norm(want).startswith(norm(w['text'])):
            w = dict(text=w['text'] + words[i]['text'], start_time=w['start_time'], end_time=words[i]['end_time']); i += 1
        assert norm(want) == norm(w['text']), (k, want, w['text'])
        ws.append(w)
    nxt = words[i]['start_time'] if i < len(words) else len(x) / sr
    prv = words[i0 - 1]['end_time'] if i0 else 0.0
    P.append(dict(text=t, words=ws, src0=max(prv + 0.05, ws[0]['start_time'] - 0.06) - 0.03, src1=real_end(ws[-1]['end_time'], nxt) + 0.06))
assert i == len(words)
ORDER = list(range(BODY)) + [CTA[VAR]]           # the body, then this cut's call to action (as paragraph BODY)
GAP = {1: .3, 2: .4, 3: .45, 4: .3, 5: .4, 6: .45, 7: .4, 8: .45, 9: .45, 10: .5, 11: .45, 12: .4, 13: .45, 14: .45, 15: .45, 16: .7}
voice, cw, t = [], [], LEAD
for n, k in enumerate(ORDER):
    p = P[k]
    if n: t += 0.2 + GAP.get(n, 0)
    at = t; voice.append(dict(kind='N', k=n, at=round(at, 3), src=round(p['src0'], 3), dur=round(p['src1'] - p['src0'], 3), file='voice-take.wav', tempo=1.0))
    for w, sw in zip(p['words'], p['text'].split()): cw.append(dict(w=sw, a=round(at + w['start_time'] - p['src0'], 3), b=round(at + w['end_time'] - p['src0'], 3), p=n, who='N'))
    t = at + p['src1'] - p['src0']
VOICE_END = t; TOTAL = round(t + TAIL, 2)
def cue(p, word, n=1):
    for w in cw:
        if w['p'] == p and (norm(w['w']) == norm(word) or norm(w['w']).rstrip("'s") == norm(word).rstrip("'s")):
            n -= 1
            if n == 0: return round(w['a'], 3)
    raise KeyError((p, word))
def wend(p, word, n=1):
    for w in cw:
        if w['p'] == p and norm(w['w']) == norm(word):
            n -= 1
            if n == 0: return round(w['b'], 3)
    raise KeyError((p, word))
ps = lambda p: [w for w in cw if w['p'] == p][0]['a']
C = dict(TEN0=cue(0, 'ten'), STARTS=cue(0, 'starts'), JUST0=cue(0, 'just'), TEN0B=cue(0, 'ten', 2),
         P1=ps(1), END1=cue(1, 'end'), TENB=cue(1, 'ten'), K1110=cue(1, 'one'), WHY1=cue(1, 'why'), SMALL=cue(1, 'smallest'), BIG1=cue(1, 'biggest'),
         P2=ps(2), BUILD=cue(2, 'builders'), PIC=cue(2, 'picture'), OKAY=cue(2, 'okay'),
         P3=ps(3), PLAN=cue(3, 'plan'), OPT=cue(3, 'optional'), DAILY=cue(3, 'daily'), DEEP=cue(3, 'deep'), NINE=cue(3, 'nine'), FOUR=cue(3, 'four'), TWO=cue(3, 'two'),
         P4=ps(4), EARN=cue(4, 'earnings'), NEVER=cue(4, 'never'), DEPO=cue(4, 'deposits'), QUAL=cue(4, 'qualify'), THOUS4=cue(4, 'thousand'), OWN4=cue(4, 'own'),
         P5=ps(5), EXAMPLE=cue(5, 'example'), PNUM=cue(5, 'number'), HUND5=cue(5, 'one'), GIVEN=cue(5, 'given'), REAL5=cue(5, 'real'), SHOWS=cue(5, 'shows'),
         P6=ps(6), LV1=cue(6, 'level'), INTRO=cue(6, 'introduce'), TENP=cue(6, 'ten'), TIMES6=cue(6, 'times'), THOUS6=cue(6, 'thousand'), NINE6=cue(6, 'nine'),
         NINETY=cue(6, 'ninety'),
         P7=ps(7), CANDLE=cue(7, 'candle'), LIGHT=cue(7, 'light'), OTHERS7=cue(7, 'others'), SHRINK=cue(7, 'shrink'), ROOM=cue(7, 'room'), BRIGHT=cue(7, 'brighter'),
         P8=ps(8), LV2=cue(8, 'level'), TEACH8=cue(8, 'teaches'), HUND8=cue(8, 'one'), STRANGE=cue(8, 'strangers'), TIMES8=cue(8, 'times'), TENK=cue(8, 'ten', 3),
         FOUR8=cue(8, 'four'), FOURH=cue(8, 'four', 2),
         P9=ps(9), LV3=cue(9, 'level'), TEACH9=cue(9, 'teaches'), THOUSP=cue(9, 'one'), TIMES9=cue(9, 'times'), HUNDK=cue(9, 'hundred', 3), TWO9=cue(9, 'two'),
         TWOK=cue(9, 'two', 2),
         P10=ps(10), AGAIN=cue(10, 'again'), SMALLEST=cue(10, 'smallest'), BIGGEST=cue(10, 'biggest'), WHERE10=cue(10, 'where'), PEOPLE10=cue(10, 'people'),
         P11=ps(11), TOGETHER=cue(11, 'together'), NINETY11=cue(11, 'ninety'), PLUS1=cue(11, 'plus'), PLUS2=cue(11, 'plus', 2), THATS=cue(11, "that's"),
         TEAM=cue(11, 'team'), K1110B=cue(11, 'one'), INTRO11=cue(11, 'introduced'), JUSTTEN=cue(11, 'just'),
         P12=ps(12), SECRET=cue(12, 'secret'), RECRUIT=cue(12, 'recruiting'), TEACHING=cue(12, 'teaching'), EACH=cue(12, 'each'), TEACHTEN=cue(12, 'teach'),
         TEACHT=cue(12, 'teach', 2), LEARN=cue(12, 'learn'), OTHERS12=cue(12, 'others'),
         P13=ps(13), FAST=cue(13, 'fast'), ALONE=cue(13, 'alone'), FAR=cue(13, 'far'), TOGETHER13=cue(13, 'together'),
         P14=ps(14), PROMISE=cue(14, 'promise'), PACE=cue(14, 'pace'), VARIES=cue(14, 'varies'), WHYB=cue(14, 'why'), BUILD14=cue(14, 'build'),
         P15=ps(15), SLEEP=cue(15, 'sleep'), IFCAN=cue(15, 'if'),
         CTA=ps(16), START16=cue(16, 'starts'), THEN16=cue(16, 'then'), SAME16=cue(16, 'same'),
         VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
C['ACT'] = cue(16, {'mtg': 'go', 'neutral': 'ask', 'site': 'tap'}[VAR])
if VAR == 'mtg': C.update(URL=cue(16, 'mtg'), CLAIM=cue(16, 'claim'))
if VAR == 'neutral': C.update(PERSON=cue(16, 'person'), HELP=cue(16, 'help'))
if VAR == 'site': C.update(JOIN=cue(16, 'join'), REG=cue(16, 'register'), FUND=cue(16, 'fund'))
# the honest line under the math stays from the example to the end of the honest paragraph
clips = json.load(open(os.path.join(W, 'clips.json')))
# Papi's reactions: clip, the moment he comes in, the latest he leaves (his clip's own length at most)
SIL = [('mindblown', C['K1110'] - 0.25, C['P2'] - 0.4), ('shades', C['BUILD'] - 0.4, C['P3'] - 0.45), ('nod', C['QUAL'] - 0.3, C['P5'] - 0.45),
       ('find', C['PNUM'] - 0.5, C['P6'] - 0.45), ('execute', C['NINETY'] - 0.2, C['P7'] - 0.45), ('wiggle', C['STRANGE'] - 0.4, C['FOURH'] - 0.3),
       ('calc', C['HUNDK'] - 0.6, C['P10'] - 0.4), ('mindblown', C['BIGGEST'] - 0.3, C['P11'] - 0.45), ('dance', C['JUSTTEN'] - 0.4, C['P12'] - 0.35),
       ('teach', C['TEACHT'] - 0.5, C['P13'] - 0.4), ('watch', C['SLEEP'] - 0.3, C['CTA'] - 0.3), ('point', C['ACT'] - 0.3, C['SAME16'] - 0.6),
       ('bye', C['SAME16'] - 0.3, TOTAL)]
papi = []
for n, a, b in SIL:
    papi.append(dict(name=n, at=round(a, 3), out=round(b if n == 'bye' else min(b, a + clips[n]['len'] - 0.05), 3), len=clips[n]['len'], talk=False))
# captions: phrases of up to 24 characters, cut at punctuation; money and counts as they are written
PHRASE = [(('one', 'thousand', 'one', 'hundred', 'and', 'ten'), '1,110'), (('two', 'thousand', 'four', 'hundred', 'and', 'ninety', 'dollars'), '$2,490'),
          (('one', 'thousand', 'times', 'one', 'hundred'), '1,000 × $100'), (('one', 'hundred', 'times', 'one', 'hundred'), '100 × $100'),
          (('ten', 'times', 'one', 'hundred'), '10 × $100'), (('one', 'hundred', 'thousand'), '$100,000'), (('ten', 'thousand'), '$10,000'),
          (('one', 'thousand', 'dollars'), '$1,000'), (('one', 'hundred', 'dollars'), '$100'), (('ninety', 'dollars'), '$90'),
          (('four', 'hundred', 'dollars'), '$400'), (('two', 'thousand', 'dollars'), '$2,000'), (('nine', 'percent'), '9%'), (('four', 'percent'), '4%'),
          (('two', 'percent'), '2%'), (('one', 'thousand', 'people'), '1,000 people'), (('one', 'hundred', 'people'), '100 people'),
          (('ten', 'people'), '10 people'), (('ninety', 'plus', 'four', 'hundred', 'plus', 'two', 'thousand'), '$90 + $400 + $2,000'),
          (('level', 'one'), 'Level 1'), (('level', 'two'), 'Level 2'), (('level', 'three'), 'Level 3'), (('teach', 'ten'), 'teach 10'),
          (('teaches', 'ten'), 'teaches 10'), (('your', 'ten'), 'your 10'), (('just', 'ten'), 'just 10'), (('mtg', 'tribe', 'dot', 'com', 'slash', 'parity'), 'mtgtribe.com/parity')]
KEY = {'builders', 'bigger', 'picture', 'optional', 'daily', 'deposits', 'never', 'qualify', 'example', 'candle', 'brighter', 'strangers', 'smallest',
       'biggest', 'people', 'teaching', 'teach', 'together', 'promise', 'build', 'sleep', 'today', 'join', 'ten', 'recruiting'}
toks, j = [], 0
while j < len(cw):
    w = cw[j]; hit = None
    for seq, rep in PHRASE:
        n = len(seq)
        if tuple(norm(z['w']).replace("'", '') for z in cw[j:j + n]) == seq: hit = (n, rep); break
    if hit:
        n, rep = hit; tail = re.sub(r'^[^,.?!:;]*', '', cw[j + n - 1]['w'])
        toks.append(dict(w=rep + tail, a=w['a'], b=cw[j + n - 1]['b'], p=w['p'])); j += n; continue
    base = re.sub(r'[,.?!:;]+$', '', w['w']); toks.append(dict(w={'ten': 'ten', 'mtg': 'MTG'}.get(norm(base), base) + w['w'][len(base):], a=w['a'], b=w['b'], p=w['p'])); j += 1
def kflag(z): return int(norm(z['w']) in KEY or '$' in z['w'] or any(c.isdigit() for c in z['w']))
def L(ws): return len(' '.join(y['w'] for y in ws))
caps = []
for pk in range(BODY + 1):
    g = [z for z in toks if z['p'] == pk]; sents, cur = [], []
    for z in g:
        cur.append(z)
        if z['w'][-1] in '.?!:;': sents.append(cur); cur = []
    if cur: sents.append(cur)
    for s in sents:
        n = -(-L(s) // 24); per = L(s) / n; i0 = 0; lines = []
        for _ in range(n - 1):
            best, bi = 1e9, None
            for jj in range(i0 + 1, len(s)):
                d = abs(L(s[i0:jj]) - per) - (5 if s[jj - 1]['w'][-1] == ',' else 0)
                if L(s[i0:jj]) <= 26 and d < best: best, bi = d, jj
            if bi is None: break
            lines.append(s[i0:bi]); i0 = bi
        lines.append(s[i0:])
        for ln in lines: caps.append(dict(t0=ln[0]['a'] - 0.05, who='N', w=[dict(w=z['w'], a=z['a'], k=kflag(z)) for z in ln]))
for a, b in zip(caps, caps[1:]): a['t1'] = min(b['t0'] - 0.02, a['w'][-1]['a'] + 1.8)
caps[-1]['t1'] = caps[-1]['w'][-1]['a'] + 0.9
out = dict(fps=FPS, T=TOTAL, var=VAR, cue=C, caps=caps, papi=papi)
open(os.path.join(HERE, 'stage', f'timeline-{VAR}.js'), 'w').write('window.TLS=window.TLS||{};window.TLS[' + json.dumps(VAR) + ']=' + json.dumps(out) + ';\n')
json.dump(dict(voice=voice, C=C, T=TOTAL, papi=papi), open(os.path.join(W, f'timeline-{VAR}.json'), 'w'), indent=1)
print(VAR, 'total', TOTAL, 's; captions', len(caps), '; papi', len(papi))
