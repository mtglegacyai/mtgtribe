"""Parity promo 1: the timeline. python3 gen_tl.py WORK VARIANT (mtg | neutral | site)  ->  stage/timeline-VARIANT.js, WORK/timeline-VARIANT.json
Leo's paragraphs are cut where the take really falls silent (never on HeyGen's end times), and only a long silence inside a paragraph is trimmed:
his speed and his natural pauses stay as recorded. No em or en dashes."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS, CTA, PAPI, SEQ
W, VAR = os.path.abspath(sys.argv[1]), sys.argv[2]
FPS, LEAD, TAIL, TEMPO = 30, .2, 2.0, 1.0      # Leo exactly as recorded: never sped up (MTG, 22 Dec 2026)
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
raw = [w for w in json.load(open(os.path.join(W, 'voice-raw.json')))['original_words'] if norm(w['text'])]
x, sr = sf.read(os.path.join(W, 'voice-take.wav')); x = x.mean(1) if x.ndim > 1 else x
h = sr // 100; m = len(x) // h; env = 20 * np.log10(np.sqrt((x[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-9)
quiet = lambda a, b: (env[int(a * 100):max(int(a * 100) + 1, int(b * 100))] < -46).all()
P, r = [], 0
for tag, t in PARAS:
    
    for g in tag.split(): assert norm(raw[r]['text']) == g; r += 1
    ws = []
    for want in t.split():
        got, a = '', raw[r]['start_time']
        while norm(got) != norm(want): got += raw[r]['text']; b = raw[r]['end_time']; r += 1; assert norm(want).startswith(norm(got)), (want, got)
        ws.append((want, a, b))
    P.append(ws)
assert r == len(raw)
starts = [p[0][1] for p in P] + [len(x) / sr]
def pieces(k):
    """(src from, src to) of one paragraph, its silences capped"""
    a, end = P[k][0][1] - .09, starts[k + 1] - .12
    i = int(P[k][-1][2] * 100)
    while i < int(end * 100) and not (env[i:i + 14] < -48).all(): i += 1
    b = min(end, i / 100 + .03)
    cap = .46                          # his natural pauses stay; only a long gap is trimmed
    out, s, i = [], a, int(a * 100) + 12
    while i < int(b * 100) - 6:
        if env[i] < -42:
            j = i
            while j < int(b * 100) and env[j] < -42: j += 1
            if (j - i) / 100 > cap: out.append((s, i / 100 + cap * .6)); s = j / 100 - cap * .4
            i = j
        else: i += 1
    return out + [(s, b)]
GAP = {'found': .10, 1: .18, 2: .34, 3: .30, 'twocents': .12, 4: .18, 5: .36, 6: .40, 7: .40, 'imin': .12, 'CTA': .20}
voice, cw, papi, t = [], [], [], LEAD
def place(segs, words, kind, key, file):
    global t
    om, q = [], TEMPO if kind == 'N' else 1.0
    for u, v in segs: om.append((t, u, v)); voice.append(dict(kind=kind, k=key, at=round(t, 3), src=round(u, 3), dur=round(v - u, 3), file=file, tempo=q)); t += (v - u) / q
    def o(c):
        for (a, u, v) in om:
            if c <= v + 1e-6: return a + max(0, c - u) / q
        return om[-1][0] + (om[-1][2] - om[-1][1]) / q
    for w, a, b in words: cw.append(dict(w=w, a=round(o(a), 3), b=round(o(b), 3), p=key, who=kind))
    return om, o
for kind, ref in SEQ:
    t += GAP.get(ref, 0)
    if kind == 'N':
        k = CTA[VAR] if ref == 'CTA' else ref
        place(pieces(k), P[k], 'N', ref, 'voice-take.wav')
    else:
        ws, segs = PAPI[ref]; at, end = t, ws[-1][2] + .10
        talk = [(u, min(v, end)) for u, v in segs if u < end]
        om, o = place(talk, ws, 'P', ref, f'papi/{ref}.wav')
        pic = [[round(a, 3), u, v] for (a, u, _), (_, v) in zip(om, segs)]     # the picture runs on after his last word
        papi.append(dict(name=ref, at=round(at, 3), say1=round(t, 3), segs=pic))
VOICE_END = t; TOTAL = round(t + TAIL, 2)
def cue(p, word, n=1):
    for w in cw:
        if w['p'] == p and norm(w['w']) == norm(word):
            n -= 1
            if n == 0: return w['a']
    raise KeyError((p, word))
ps = lambda p: next(w['a'] for w in cw if w['p'] == p)
C = dict(THREE=cue(0, 'three', 2), TWO=cue(0, 'two'), ONE=cue(0, 'one'), DIFF=cue(0, 'difference'),
    FOUND=ps('found'), PRICE=cue('found', 'price'),
    P1=ps(1), SAME=cue(1, 'same'), QUEST=cue(1, 'will'), RECORDQ=cue(1, 'record'), PLAT=cue(1, 'platforms'), TWOP=cue(1, 'two', 2), PRICES=cue(1, 'prices'), GAPQ=cue(1, 'and'),
    GAP1=cue(1, 'gap'), PAR1=cue(1, 'parity'), HUNTS=cue(1, 'hunts'),
    P2=ps(2), YES=cue(2, 'yes'), C46=cue(2, 'forty'), NO=cue(2, 'no'), C52=cue(2, 'fifty'), TOG=cue(2, 'together'), C98=cue(2, 'ninety'),
    P3=ps(3), REC=cue(3, 'record'), NOREC=cue(3, 'no'), ONESIDE=cue(3, 'one'), SETTLES=cue(3, 'settles'), DOLLAR=cue(3, 'one', 2),
    TC=ps('twocents'), THATSIT=cue('twocents', "that's"),
    P4=ps(4), COSTS=cue(4, 'before'), NOBODY=cue(4, 'nobody'), GUESS=cue(4, 'guess'), NOW4=cue(4, 'now'), THOUS=cue(4, 'thousands'), DAY=cue(4, 'day'), NIGHT=cue(4, 'night'),
    GAPS=cue(4, 'gaps'), CLOSE=cue(4, 'close'), SAY=cue(4, 'say'), GAP4=cue(4, 'gap'),
    P5=ps(5), PAR5=cue(5, 'parity'), AI=cue(5, 'ai'), FIND=cue(5, 'find'), CHECK=cue(5, 'check'), ACT=cue(5, 'act'), FAST=cue(5, 'fast'),
    P6=ps(6), PERFECT=cue(6, 'perfect'), STEP=cue(6, 'step'), VIDEO=cue(6, 'video'), PRE=cue(6, "it's"), PERS=cue(6, 'personal'), TODAY=cue(6, "today's"),
    MIN=cue(6, 'minimum'), K1=cue(6, 'one'), P7=ps(7), GUAR=cue(7, 'guaranteed'), LEARN=cue(7, 'learn'), DECIDE=cue(7, 'then'),
    IMIN=ps('imin'), CTA=ps('CTA'), CLAIM=cue('CTA', 'claim'), PLACE=cue('CTA', 'place'), VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
C['BTN'] = round({'mtg': lambda: cue('CTA', 'mtg') - .25, 'neutral': lambda: ps('CTA') + .1, 'site': lambda: cue('CTA', 'gold') - .1}[VAR](), 3)
if VAR != 'neutral': C['JOIN'] = cue('CTA', 'join')
# captions
PH = [('forty six cents', '46¢'), ('fifty two cents', '52¢'), ('ninety eight cents', '98¢'), ('one thousand dollars', '$1,000'), ('one dollar', '$1.00'),
      ('mtg tribe dot com slash parity', 'mtgtribe.com/parity'), ('two cents', '2¢')]
KEY = set('difference price prices gap gaps parity record yes no together guess thousands ai find check fast perfect video pre-launch invitation guaranteed learn decide place'.split())
toks, i = [], 0
while i < len(cw):
    w = cw[i]; hit = None
    for s, rep in PH:
        n = len(s.split())
        if ' '.join(norm(z['w']) for z in cw[i:i + n]) == s and len({z['p'] for z in cw[i:i + n]}) == 1: hit = (n, rep)
    if hit:
        n, rep = hit; tail = re.sub(r'^[^,.?!:]*', '', cw[i + n - 1]['w']); toks.append(dict(w=rep + tail, a=w['a'], p=w['p'], who=w['who'], k=1)); i += n; continue
    base = re.sub(r'[,.?!:]+$', '', w['w']); toks.append(dict(w=w['w'], a=w['a'], p=w['p'], who=w['who'], k=int(base.lower() in KEY))); i += 1
caps, cur = [], []
L = lambda ws: len(' '.join(z['w'] for z in ws))
def flush(ws):
    n = max(1, -(-L(ws) // 23)); per = L(ws) / n; i0 = 0
    for _ in range(n - 1):
        c = [(abs(L(ws[i0:j]) - per) - (5 if ws[j - 1]['w'][-1] == ',' else 0), j) for j in range(i0 + 1, len(ws)) if L(ws[i0:j]) <= 25]
        if not c: break
        j = min(c)[1]; caps.append(ws[i0:j]); i0 = j
    if L(ws[i0:]) > 25 and i0: flush(ws[i0:])
    else: caps.append(ws[i0:])
for i, z in enumerate(toks):
    cur.append(z)
    if z['w'][-1] in '.?!:' or i + 1 == len(toks) or toks[i + 1]['p'] != z['p']: flush(cur); cur = []
caps = [dict(t0=round(c[0]['a'] - .05, 3), who=c[0]['who'], w=[dict(w=z['w'], a=z['a'], k=z['k']) for z in c]) for c in caps]
for a, b in zip(caps, caps[1:]): a['t1'] = round(min(b['t0'] - .02, a['w'][-1]['a'] + 1.5), 3)
caps[-1]['t1'] = TOTAL
out = dict(fps=FPS, T=TOTAL, var=VAR, cue=C, caps=caps, papi=papi)
open(os.path.join(HERE, 'stage', f'timeline-{VAR}.js'), 'w').write('window.TLS=window.TLS||{};window.TLS[' + json.dumps(VAR) + ']=' + json.dumps(out) + ';\n')
json.dump(dict(voice=voice, C=C, T=TOTAL, papi=papi), open(os.path.join(W, f'timeline-{VAR}.json'), 'w'), indent=1)
print(VAR, 'total', TOTAL, 'voice end', round(VOICE_END, 2)); print({k: round(v, 2) for k, v in C.items()}); print(' | '.join(' '.join(z['w'] for z in c['w']) for c in caps))
