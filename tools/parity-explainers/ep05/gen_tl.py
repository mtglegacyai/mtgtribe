"""Parity explainer 5 (This Is Not Crypto Trading): the timeline. python3 gen_tl.py WORK VARIANT   (mtg | neutral | site)
-> stage/timeline-VARIANT.js and WORK/timeline-VARIANT.json.

WORK: voice-raw.json and voice-take.wav (Leo, one request with all three calls to action), papi/<line>.wav and papi/<line>.json (Papi's two
lines in his own voice, word times), clips.json (each clip's length; for a talking clip where his speech starts and ends).
Leo's paragraphs come from episode 4's loader (the delivery tags are timed like words: dropped where they are; every paragraph ends where the
take really falls silent, 80 ms under -50 dB). Papi's talking clips from episode 2's: his long pauses cut down to 0.22 s with a punch in.
Papi's silent reactions each sit on the very words they answer (MTG, 19 Dec 2026). No em or en dashes."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS, CTA, PAPI, SEQ
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2]
FPS, LEAD, TAIL = 30, 0.5, 3.8
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())

def envelope(y, r):
    h = int(r * 0.01); m = len(y) // h
    return 20 * np.log10(np.sqrt((y[:m * h].reshape(m, -1) ** 2).mean(1)) + 1e-9)
# Leo
raw = [w for w in json.load(open(os.path.join(W, 'voice-raw.json')))['original_words'] if norm(w['text'])]
words, r = [], 0
for tag, t in PARAS:
    for tw in tag.split():
        assert norm(raw[r]['text']) == norm(tw), (tag, raw[r]['text']); r += 1
    n = len(t.split()); words += raw[r:r + n]; r += n
assert r == len(raw), (r, len(raw))
x, sr = sf.read(os.path.join(W, 'voice-take.wav')); x = x.mean(1) if x.ndim > 1 else x
env = envelope(x, sr)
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

clips = json.load(open(os.path.join(W, 'clips.json')))
GAP_NN, GAP_NP, GAP_PN = 0.2, 0.06, 0.18
PCUT, PKEEP = 0.36, 0.22
# a breath between Leo's paragraphs, a little longer where the picture changes
GAPX = {0: .25, 1: .3, 2: .3, 3: .15, 4: .3, 5: .35, 6: .45, 7: .35, 8: .3, 9: .25, 10: .45, 11: .35, 12: .35, 13: .15, 14: .45,
        15: .35, 16: .4, 17: .3, 18: .2, 'CTA': .45}
voice, cw, papi_tl, t, prev = [], [], [], LEAD, None
for kind, ref in SEQ[VAR]:
    if kind == 'N':
        k = CTA[VAR] if ref == 'CTA' else ref; p = P[k]
        if prev is not None: t += (GAP_PN if prev == 'P' else GAP_NN) + GAPX.get(ref, 0.0)
        at = t
        voice.append(dict(kind='N', k=k, at=round(at, 3), src=round(p['src0'], 3), dur=round(p['src1'] - p['src0'], 3), file='voice-take.wav', tempo=1.0))
        for w, sw in zip(p['words'], p['text'].split()):
            cw.append(dict(w=sw, a=round(at + w['start_time'] - p['src0'], 3), b=round(at + w['end_time'] - p['src0'], 3), p=('N', ref), who='N'))
        t = at + p['src1'] - p['src0']; prev = 'N'
    else:
        c = clips[ref]; pw = json.load(open(os.path.join(W, 'papi', ref + '.json')))
        if prev is not None: t += GAP_NP
        y, r_ = sf.read(os.path.join(W, 'papi', ref + '.wav')); y = y.mean(1) if y.ndim > 1 else y; e = envelope(y, r_)
        c0 = max(0.0, c['s0'] - 0.35); segs, a0, k_ = [], c0, int(c['s0'] * 100)
        while k_ < int(c['s1'] * 100):
            if e[k_] < -42:
                k2 = k_
                while k2 < int(c['s1'] * 100) and e[k2] < -42: k2 += 1
                if (k2 - k_) / 100 > PCUT:
                    segs.append((a0, k_ / 100 + PKEEP / 2)); a0 = k2 / 100 - PKEEP / 2
                k_ = k2
            else: k_ += 1
        segs.append((a0, c['len']))
        out, m_ = [], t
        for (u, v) in segs: out.append([round(m_, 3), round(u, 3), round(v, 3)]); m_ += v - u
        def o2(ct, out=out):
            for (om, u, v) in out:
                if ct <= v + 1e-6: return om + max(0.0, ct - u)
            return out[-1][0] + (ct - out[-1][1])
        papi_tl.append(dict(name=ref, at=round(t, 3), talk=True, segs=out, say0=round(o2(c['s0']), 3), say1=round(o2(c['s1']), 3), len=c['len']))
        for (om, u, v) in out[:-1] + [[out[-1][0], out[-1][1], c['s1'] + 0.05]]:
            voice.append(dict(kind='P', k=ref, at=round(om, 3), src=round(u, 3), dur=round(v - u, 3), file=f'papi/{ref}.wav', tempo=1.0))
        for w, sw in zip(pw, PAPI[ref].split()):
            cw.append(dict(w=sw, a=round(o2(w[1]), 3), b=round(o2(w[2]), 3), p=('P', ref), who='P'))
        t = o2(c['s1']); prev = 'P'
VOICE_END = t; TOTAL = round(t + TAIL, 2)

def WS(p): return [w for w in cw if w['p'] == (('N', p) if isinstance(p, (int, str)) and p not in PAPI else ('P', p) if p in PAPI else p)]
def cue(p, word, n=1):
    for w in WS(p):
        if norm(w['w']) == norm(word) or norm(w['w']).rstrip("'s") == norm(word).rstrip("'s"):
            n -= 1
            if n == 0: return round(w['a'], 3)
    raise KeyError((p, word))
ps = lambda p: WS(p)[0]['a']
C = dict(
    WAIT=ps('wait'),
    P0=ps(0), NO0=cue(0, 'no'), DIFF=cue(0, 'difference'), UNSEE=cue(0, 'unsee'),
    P1=ps(1), TWO1=cue(1, 'two'), CRYSTAL1=cue(1, 'crystal'), TAPE1=cue(1, 'measuring'), GUESSES=cue(1, 'guesses'), MEASURES=cue(1, 'measures'),
    GUESSQ=cue(1, 'guess'), WHICH1=cue(1, 'which'),
    P2=ps(2), CRYPTO2=cue(2, 'crypto'), BALL2=cue(2, 'ball'), UP=cue(2, 'up'), DOWN=cue(2, 'down'), BUY=cue(2, 'buy'), HOPE=cue(2, 'hope'),
    RIGHT2=cue(2, 'right'),
    P3=ps(3), BAD=cue(3, 'bad'), HEADLINE=cue(3, 'headline'), UNDER=cue(3, 'underwater'),
    P4=ps(4), GLUED=cue(4, 'glued'), CHARTS=cue(4, 'charts'), BREAKFAST=cue(4, 'breakfast'), NEWS=cue(4, 'news'), MIDNIGHT=cue(4, 'midnight'),
    HYPE=cue(4, 'hype'), GROUP=cue(4, 'group'),
    P5=ps(5), EMOT=cue(5, 'emotions'), WHEEL=cue(5, 'wheel'), FEAR=cue(5, 'fear'), SELLS=cue(5, 'sells'), GREED=cue(5, 'greed'), BUYS=cue(5, 'buys'),
    HIGH=cue(5, 'high'),
    P6=ps(6), PUT=cue(6, 'put'), DOWN6=cue(6, 'down'), PICK=cue(6, 'pick'), TAPE6=cue(6, 'measuring'),
    P7=ps(7), QUESTION=cue(7, 'question'), WILL7=cue(7, 'will'), BRIDGE7=cue(7, 'bridge'), TWOS=cue(7, 'two'), YES7=cue(7, 'yes'), NO7=cue(7, 'no'),
    DECIDED=cue(7, 'decided'), SETTLES7=cue(7, 'settles'), DOLLAR7=cue(7, 'dollar'),
    P8=ps(8), PA=cue(8, 'platform'), FORTY=cue(8, 'forty'), PB=cue(8, 'platform', 2), FIFTY=cue(8, 'fifty'), TOGETHER=cue(8, 'together'),
    NINETY=cue(8, 'ninety'), ONEDOL8=cue(8, 'one'), END8=cue(8, 'end'),
    P9=ps(9), THREE=cue(9, 'three'), GAP9=cue(9, 'gap'), NOBODY=cue(9, 'nobody'), MEASURED=cue(9, 'measured'),
    P10=ps(10), OPENS=cue(10, 'opens'), NOT10=cue(10, 'not'), SETTLES10=cue(10, 'settles'), MATHS=cue(10, 'maths'), OPINION=cue(10, 'opinion'),
    P11=ps(11), CATCH=cue(11, 'catch'), GAPS11=cue(11, 'gaps'), MILLI=cue(11, 'milliseconds'), BYTIME=cue(11, 'by'), UNLOCK=cue(11, 'unlock'),
    GONE=cue(11, 'gone'),
    P12=ps(12), TECH=cue(12, 'technology'), WATCHES=cue(12, 'watches'), CLOCK=cue(12, 'clock'), WHILE=cue(12, 'while'), LIVE=cue(12, 'live'),
    P13=ps(13), ACTS=cue(13, 'acts'), CHECKLIST=cue(13, 'checklist'), PILOT=cue(13, 'pilot'), TAKEOFF=cue(13, 'take'),
    P14=ps(14), COSTS=cue(14, 'costs'), CHK1=cue(14, 'checked'), LIQ=cue(14, 'liquidity'), CHK2=cue(14, 'checked', 2), SAME14=cue(14, 'same'),
    CHK3=cue(14, 'checked', 3), EXEC=cue(14, 'execution'), CHK4=cue(14, 'checked', 4), BOX=cue(14, 'box'), FAILS=cue(14, 'fails'), NOGO=cue(14, 'no'),
    P15=ps(15), SIDE15=cue(15, 'side'), BALL15=cue(15, 'crystal'), GUESS15=cue(15, 'guesses'), TAPE15=cue(15, 'measuring'), MEAS15=cue(15, 'measures'),
    ALREADY=cue(15, 'already'),
    P16=ps(16), PUTS=cue(16, 'puts'), PREDICT=cue(16, 'predict'), IDENT=cue(16, 'identifying'), INEFF=cue(16, 'inefficiencies'),
    P17=ps(17), GUAR=cue(17, 'guaranteed'), RISKS=cue(17, 'risks'), NOWKNOW=cue(17, 'now'), ISNT=cue(17, "isn't"),
    CTA=ps('CTA'), PICTURE=cue('CTA', 'picture'), VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
C.update(WHICHP=ps('which'), CRYSTALP=cue('which', 'crystal'), TAPEP=cue('which', 'tape'))
if VAR != 'site': C.update(P18=ps(18), COMMENTS=cue(18, 'comments'), SEND=cue(18, 'send'), FRIEND=cue(18, 'friend'))
C['ACT'] = cue('CTA', {'mtg': 'go', 'neutral': 'ask', 'site': 'tap'}[VAR])
C['LEARN'] = cue('CTA', 'learn') if VAR != 'site' else round(cue('CTA', 'register') + 0.6, 3)
if VAR == 'mtg': C.update(URL=cue('CTA', 'mtg'), EXPL=cue('CTA', 'explained'))
if VAR == 'neutral': C.update(PERSON=cue('CTA', 'person'), EXPL=cue('CTA', 'step'))
if VAR == 'site': C.update(JOIN=cue('CTA', 'join'), EXPL=cue('CTA', 'explained'), REG=cue('CTA', 'register'), KEEP=cue('CTA', 'keep'))
C['BTN'] = round({'mtg': C.get('URL', 0) - 0.2, 'neutral': C['ACT'] - 0.15, 'site': C.get('JOIN', 0) - 0.25}[VAR], 3)   # the gold button appears

# Papi's silent reactions, each on the very words it answers: clip, in, latest out, and (optional) the longest he stays
SIL = [('ball', C['BUY'] - 0.35, C['P4'] - 0.45),                       # "You buy, and hope you guessed right": he squints into his crystal ball
       ('glued', C['GLUED'] - 0.35, C['P5'] - 0.4),                     # "glued to the screen": biting his nails at his phone
       ('facepalm', C['GREED'] - 0.3, C['P6'] - 0.4),                   # "Greed buys high.": a facepalm
       ('tape', C['NOBODY'] - 0.35, C['P10'] - 0.45),                   # "Nobody guessed. It was measured.": he reads his tape measure, a firm nod
       ('nod', C['MATHS'] - 0.35, C['P11'] - 0.45),                     # "Maths, not opinion.": a wink and a thumbs up
       ('watch', C['MILLI'] - 0.35, C['UNLOCK'] - 0.25),                # "milliseconds": his watch
       ('hammock', C['WHILE'] - 0.3, C['P13'] - 0.4),                   # "while you live your life": in his hammock
       ('pilot', C['PILOT'] - 0.4, C['FAILS'] - 0.3, 30),               # "like a pilot before take off" and the checks: ticking his clipboard
       ('nono', C['FAILS'] - 0.2, C['P15'] - 0.4),                      # "One box fails? No go.": the finger wag
       ('execute', C['NOWKNOW'] - 0.35, C['WHICHP'] - 0.3),           # "now you know": a clap and a fist pump
       ('leftpoint', C['BTN'] - 0.1, TOTAL, 300)]                       # his LEFT hand points at the gold button from the moment it appears
SKIPS = {'leftpoint': 0.4}
for n, a, b, *mx in SIL:
    o = min(b, a + mx[0]) if mx else min(b, a + clips[n]['len'] - 0.05)
    papi_tl.append(dict(name=n, at=round(a, 3), out=round(o, 3), len=clips[n]['len'], talk=False, **({'skip': SKIPS[n]} if n in SKIPS else {})))
for d in papi_tl:
    if d['talk']: d['out'] = round(d['say1'] + 0.6, 3)
papi_tl.sort(key=lambda d: d['at'])

# captions: phrases of up to 24 characters, cut at punctuation; money as it is written; Papi's lines in his own (teal) box
PHRASE = [(('forty', 'four', 'cents'), '44¢'), (('fifty', 'three', 'cents'), '53¢'), (('ninety', 'seven', 'cents'), '97¢'),
          (('three', 'cent', 'gap'), '3¢ gap'), (('one', 'dollar'), '$1.00'), (('a', 'dollar'), 'a $1.00'),
          (('mtg', 'tribe', 'dot', 'com', 'slash', 'parity'), 'mtgtribe.com/parity')]
KEY = {'crystal', 'ball', 'measuring', 'tape', 'guesses', 'measures', 'crypto', 'trading', 'up', 'down', 'hope', 'headline', 'underwater', 'glued',
       'fear', 'greed', 'low', 'high', 'yes', 'no', 'gap', 'measured', 'maths', 'opinion', 'milliseconds', 'gone', 'clock', 'checklist', 'pilot',
       'checked', 'costs', 'liquidity', 'settlement', 'rules', 'execution', 'risk', 'guaranteed', 'risks', 'future', 'inefficiencies', 'comments',
       'friend', 'picture', 'unsee', 'difference', 'bridge', 'emotions', 'wheel', 'technology', 'decide', 'nobody', 'wait'}
toks, j = [], 0
while j < len(cw):
    w = cw[j]; hit = None
    for seq, rep in PHRASE:
        n = len(seq)
        if tuple(norm(z['w']).replace("'", '') for z in cw[j:j + n]) == seq and len({z['p'] for z in cw[j:j + n]}) == 1: hit = (n, rep); break
    if hit:
        n, rep = hit; tail = re.sub(r'^[^,.?!:;]*', '', cw[j + n - 1]['w'])
        toks.append(dict(w=rep + tail, a=w['a'], b=cw[j + n - 1]['b'], p=w['p'], who=w['who'])); j += n; continue
    base = re.sub(r'[,.?!:;]+$', '', w['w'])
    toks.append(dict(w={'mtg': 'MTG'}.get(norm(base), base) + w['w'][len(base):], a=w['a'], b=w['b'], p=w['p'], who=w['who'])); j += 1
def kflag(z): return int(norm(z['w']).replace('.', '') in KEY or '$' in z['w'] or '¢' in z['w'] or any(c.isdigit() for c in z['w']))
def L(ws): return len(' '.join(y['w'] for y in ws))
caps, order = [], []
for z in toks:
    if z['p'] not in order: order.append(z['p'])
for pk in order:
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
        for ln in lines: caps.append(dict(t0=ln[0]['a'] - 0.05, who=ln[0]['who'], w=[dict(w=z['w'], a=z['a'], k=kflag(z)) for z in ln]))
caps.sort(key=lambda c: c['t0'])
for a, b in zip(caps, caps[1:]): a['t1'] = min(b['t0'] - 0.02, a['w'][-1]['a'] + 1.8)
caps[-1]['t1'] = caps[-1]['w'][-1]['a'] + 0.9
out = dict(fps=FPS, T=TOTAL, var=VAR, cue=C, caps=caps, papi=papi_tl)
open(os.path.join(HERE, 'stage', f'timeline-{VAR}.js'), 'w').write('window.TLS=window.TLS||{};window.TLS[' + json.dumps(VAR) + ']=' + json.dumps(out) + ';\n')
json.dump(dict(voice=voice, C=C, T=TOTAL, papi=papi_tl), open(os.path.join(W, f'timeline-{VAR}.json'), 'w'), indent=1)
print(VAR, 'total', TOTAL, 's; captions', len(caps), '; papi', len(papi_tl))
