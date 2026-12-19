"""Parity explainer 2 (the remake, How Parity Finds The Gap): the timeline. python3 gen_tl.py WORK [VARIANT]   (VARIANT: mtg | neutral | site)

WORK holds voice-raw.json and voice-take.wav (Leo, one request: HeyGen create_speech with word timestamps), papi/<name>.wav (each of Papi's
lines in his own voice: his clip's sound re-voiced, cut back to the clip's length, so it sits on his lips frame for frame) and papi/<name>.json
(the words of each line, faster-whisper on that file), clips.json (each Papi clip: length and where his speech really starts and ends).
Writes stage/timeline-<VARIANT>.js (window.TLS: cues, captions, Papi's clips on the timeline, total length) and WORK/timeline-<VARIANT>.json
(where every voice piece sits, for mix.py).

Every word in full (MTG, 18 Dec 2026): HeyGen's end time for the last word before a pause runs early, so each of Leo's paragraphs ends where the
take really falls silent (the first 80 ms under -50 dB), and Papi's lines end where his file falls silent.
TEMPO: Leo's take can be played a touch faster (atempo, pitch kept) to keep MTG's cut under 3:00 (YouTube Shorts); 1.0 means as recorded."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS, CTA, BODY, PAPI, SEQ, DROP
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2] if len(sys.argv) > 2 else 'mtg'
FPS, LEAD, TAIL = 30, 0.3, 3.5
TEMPO = float(os.environ.get('TEMPO', json.load(open(os.path.join(W, 'tempo.json')))['tempo'] if os.path.exists(os.path.join(W, 'tempo.json')) else 1.0))
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
TAGW = {'deep', 'voice', 'serious', 'warm', 'excited'}

raw = json.load(open(os.path.join(W, 'voice-raw.json')))['original_words']
words = [w for w in raw if norm(w['text']) and norm(w['text']) not in TAGW]
x, sr = sf.read(os.path.join(W, 'voice-take.wav')); x = x.mean(1) if x.ndim > 1 else x
def envelope(y, r):
    h = int(r * 0.01); m = len(y) // h
    return 20 * np.log10(np.sqrt((y[:m * h].reshape(m, -1) ** 2).mean(1)) + 1e-9)
env = envelope(x, sr)
def real_end(e, nxt):
    a, b = int(e * 100), int((nxt - 0.05) * 100)
    for i in range(a, max(a, b - 8)):
        if (env[i:i + 8] < -50).all(): return max(e, i / 100)
    return max(e, b / 100)
def real_start(s, prv): return max(prv + 0.05, s - 0.06)

# Leo's paragraphs in the take (source times, in the take as recorded)
P, i = {}, 0
for k, (tag, t) in enumerate(PARAS):
    n = len(t.split()); ws = words[i:i + n]
    for want, w in zip(t.split(), ws): assert norm(want) == norm(w['text']), (k, want, w['text'])
    nxt = words[i + n]['start_time'] if i + n < len(words) else len(x) / sr
    prv = words[i - 1]['end_time'] if i else 0.0
    toks = t.split(); keep = [j for j in range(n) if not any(a_ <= j < b_ for a_, b_ in DROP.get(k, []))]
    pieces, cur = [], []
    for j in keep:
        if cur and j != cur[-1] + 1: pieces.append(cur); cur = []
        cur.append(j)
    pieces.append(cur)
    PC = []
    for pc in pieces:
        j0, j1 = pc[0], pc[-1]
        pv = ws[j0 - 1]['end_time'] if j0 else prv
        nx = ws[j1 + 1]['start_time'] if j1 + 1 < n else nxt
        PC.append(dict(idx=pc, src0=real_start(ws[j0]['start_time'], pv) - 0.03, src1=real_end(ws[j1]['end_time'], nx) + 0.06))
    P[k] = dict(k=k, text=t, toks=toks, words=ws, pieces=PC)
    i += n
assert i == len(words), (i, len(words))

clips = json.load(open(os.path.join(W, 'clips.json')))
# gaps: a breath between Leo's paragraphs; Papi's card opens right after Leo, Leo answers right after Papi
GAP_NN, GAP_NP, GAP_PN = 0.2, 0.06, 0.18
PCUT, PKEEP = 0.36, 0.22      # a pause in Papi's line longer than PCUT is cut down to PKEEP (a jump cut, with a punch in his card)
GAPX = {('N', 4): 0.2, ('N', 5): 0.22, ('N', 8): 0.2, ('N', 10): 0.15, ('N', 12): 0.2, ('N', 13): 0.1, ('N', 18): 0.3, ('N', 'CTA'): 0.4}
voice, cut_words, papi_tl, t, prev = [], [], [], LEAD, None
for item in SEQ:
    kind, ref = item
    if kind == 'N':
        k = CTA[VAR] if ref == 'CTA' else ref; p = P[k]
        if prev is not None: t += (GAP_PN if prev == 'P' else GAP_NN) + GAPX.get(item, 0.0)
        for q, pc in enumerate(p['pieces']):
            if q: t += 0.12
            at = t; dur = (pc['src1'] - pc['src0']) / TEMPO
            voice.append(dict(kind='N', k=k, at=round(at, 3), src=round(pc['src0'], 3), dur=round(pc['src1'] - pc['src0'], 3), file='voice-take.wav', tempo=TEMPO))
            for j in pc['idx']:
                w = p['words'][j]
                cut_words.append(dict(w=p['toks'][j], a=round(at + (w['start_time'] - pc['src0']) / TEMPO, 3), b=round(at + (w['end_time'] - pc['src0']) / TEMPO, 3), p=('N', k), who='N'))
            t = at + dur
        prev = 'N'
    else:
        c = clips[ref]; pw = json.load(open(os.path.join(W, 'papi', ref + '.json')))
        if prev is not None: t += GAP_NP
        # the clip's pieces: from just before his first word to his last word, with each long pause inside the line cut down to PKEEP
        y, r = sf.read(os.path.join(W, 'papi', ref + '.wav')); y = y.mean(1) if y.ndim > 1 else y; e = envelope(y, r)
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
        def o2(ct):                                   # clip time -> time in the video
            for (om, u, v) in out:
                if ct <= v + 1e-6: return om + max(0.0, ct - u)
            return out[-1][0] + (ct - out[-1][1])
        papi_tl.append(dict(name=ref, at=round(t, 3), talk=True, segs=out, say0=round(o2(c['s0']), 3), say1=round(o2(c['s1']), 3), len=c['len']))
        for (om, u, v) in out[:-1] + [[out[-1][0], out[-1][1], c['s1'] + 0.05]]:
            voice.append(dict(kind='P', k=ref, at=round(om, 3), src=round(u, 3), dur=round(v - u, 3), file=f'papi/{ref}.wav', tempo=1.0))
        for w, sw in zip(pw, PAPI[ref].split()):
            cut_words.append(dict(w=sw, a=round(o2(w[1]), 3), b=round(o2(w[2]), 3), p=('P', ref), who='P'))
        t = o2(c['s1']); prev = 'P'
VOICE_END = t
TOTAL = round(VOICE_END + TAIL, 2)

def W_(p): return [w for w in cut_words if w['p'] == p]
def cue(p, word, n=1, off=0.0):
    p = ('N', p) if isinstance(p, int) else p
    for w in W_(p):
        if norm(w['w']).rstrip("'s") == norm(word).rstrip("'s") or norm(w['w']) == norm(word):
            n -= 1
            if n == 0: return round(w['a'] + off, 3)
    raise KeyError((p, word))
def pstart(p): return W_(('N', p) if isinstance(p, int) else p)[0]['a']
def pend(p): ws = W_(('N', p) if isinstance(p, int) else p); return ws[-1]['b']
PT = {d['name']: d for d in papi_tl}
C = dict(
    SAME0=cue(0, 'same'), SECOND=cue(0, 'second'), TWO0=cue(0, 'two'), PRICES0=cue(0, 'prices'),
    SHOCK=PT['shock']['at'], SHOCK1=PT['shock']['say1'],
    P1=pstart(1), ITIS=cue(1, 'it'), EVERY=cue(1, 'happens'), END1=cue(1, 'end'), SPOT=cue(1, 'spot'), GO=cue(1, 'go'),
    P2=pstart(2), ROCKET=cue(2, 'rocket'), MOON=cue(2, 'moon'), YES2=cue(2, 'yes'), NO2=cue(2, 'no'), OVER=cue(2, 'over'),
    RIGHT=cue(2, 'right'), DOLLAR2=cue(2, 'dollar'), OTHER=cue(2, 'other'), ZERO=cue(2, 'zero'),
    P3=pstart(3), RULE=cue(3, 'rule'), PICTURE=cue(3, 'picture'), TORN=cue(3, 'torn'), YES3=cue(3, 'yes'), NO3=cue(3, 'no'), TOGETHER=cue(3, 'together'),
    WHOLE=cue(3, 'whole'),
    PROUD=PT['proud']['at'], PROUD1=PT['proud']['say1'],
    P4=pstart(4), MATTER=cue(4, 'matter'),
    P5=pstart(5), NOTICE=cue(5, 'notice'), EVERYP=cue(5, 'every'), CROWD=cue(5, 'crowd'),
    P6=pstart(6), MANGO=cue(6, 'mangoes'), TOWNS=cue(6, 'towns'), PACKED=cue(6, 'packed'), CLIMBS=cue(6, 'climbs'), QUIET=cue(6, 'quiet'), LOW=cue(6, 'low'),
    SAMEM=cue(6, 'same'), DIFFC=cue(6, 'different'),
    MANGOP=PT['mango']['at'], MANGO1=PT['mango']['say1'],
    P7=pstart(7), EXACT=cue(7, 'exactly'), TRAVEL=cue(7, 'travel'), SCREENS=cue(7, 'screens'),
    P8=pstart(8), LOOK=cue(8, 'look'), PLA=cue(8, 'platform'), A37=cue(8, 'thirty'), PLB=cue(8, 'platform', 2), B58=cue(8, 'fifty'),
    COUNT=PT['count']['at'], COUNT1=PT['count']['say1'],
    P9=pstart(9), S95=cue(9, 'ninety'), HALVES=cue(9, 'halves'), WHOLE9=cue(9, 'whole'),
    POINT=PT['point']['at'], POINT1=PT['point']['say1'],
    P10=pstart(10), DOORS=cue(10, 'doors'), BEHIND=cue(10, 'behind'), HOLDING=cue(10, 'holding'), KEYS=cue(10, 'keys'), FOR95=cue(10, 'ninety'),
    LANDS=cue(10, 'lands'), NOT10=cue(10, 'not'), SETTLES10=cue(10, 'settles'),
    P11=pstart(11), REAL=cue(11, 'real'), BOTH11=cue(11, 'both'), RULES11=cue(11, 'rules'), FEES11=cue(11, 'fees'),
    P12=pstart(12), WHY=cue(12, 'why'), WAIT=cue(12, 'wait'), SEAT=cue(12, 'seat'), BUS=cue(12, 'bus'), BLINK=cue(12, 'blink'), TAKEN=cue(12, 'taken'),
    THOUS=cue(12, 'thousands'), CHANGING=cue(12, 'changing'),
    DIZZY=PT['dizzy']['at'], DIZZY1=PT['dizzy']['say1'],
    P13=pstart(13), NOPERSON=cue(13, 'no'), PARITY=cue(13, 'parity'), THREE=cue(13, 'three'), CLOCK=cue(13, 'clock'),
    ST1=pstart(14), FIND=cue(14, 'find'), SCANS=cue(14, 'scans'), TWOD=cue(14, 'two'),
    ST2=pstart(15), FILTER=cue(15, 'filter'), MATCH=cue(15, 'match'), FALSE=cue(15, 'false'), FEES=cue(15, 'fees'), THIN=cue(15, 'thin'), SWALLOW=cue(15, 'swallow'),
    ST3=pstart(16), EXEC=cue(16, 'execute'), REALG=cue(16, 'real'), BOTH=cue(16, 'both'), FAST=cue(16, 'fast'), CLOSES=cue(16, 'closes'),
    P17=pstart(17), KNOW=cue(17, 'know'), LANDS17=cue(17, 'lands'), CRYPTO=cue(17, 'crypto'), TWOPR=cue(17, 'two'), GAP17=cue(17, 'gap'),
    BULB=PT['bulb']['at'], BULB1=PT['bulb']['say1'],
    P18=pstart(18), NOW=cue(18, 'now'), SEE18=cue(18, 'see', 2),
    CTA=pstart(CTA[VAR]),
    VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
ck = CTA[VAR]
if VAR == 'mtg': C.update(URL=cue(ck, 'mtg'), STEP=cue(ck, 'step'))
elif VAR == 'site': C.update(URL=cue(ck, 'join'), STEP=cue(ck, 'step'), KEEP=cue(ck, 'keep'))
else: C.update(URL=cue(ck, 'ask'), STEP=cue(ck, 'step'))

# Papi's silent clips (he acts while Leo talks): name, the cue where he comes in, and how long he stays (his clip's own length at most)
SIL = [('dance', C['ITIS'] - 0.15, C['P2'] - 0.45), ('wiggle', C['HOLDING'] - 0.2, C['P11'] - 0.45), ('find', C['FIND'] - 0.1, C['ST2'] - 0.45),
       ('filter', C['FILTER'] - 0.1, C['ST3'] - 0.45), ('execute', C['EXEC'] - 0.1, C['P17'] - 0.45), ('popcorn', C['P18'] - 0.1, C['CTA'] - 0.5),
       ('bye', C['CTA'] + 0.35, TOTAL)]
for n, a, b in SIL:
    papi_tl.append(dict(name=n, at=round(a, 3), talk=False, out=round(min(b, a + clips[n]['len'] - 0.05) if n != 'bye' else b, 3), len=clips[n]['len']))
for d in papi_tl:
    if d['talk']: d['out'] = round(d['say1'] + 0.75, 3)
papi_tl.sort(key=lambda d: d['at'])
for d in papi_tl:                                     # never two of him at once: his card closes as soon as his whole body arrives
    if d['talk'] or d['name'] in ('find', 'execute'): continue
    for c in papi_tl:
        if (c['talk'] or c['name'] in ('find', 'execute')) and c['at'] < d['at'] and c['out'] > d['at'] - 0.3:
            c['out'] = round(max(c.get('say1', c['at'] + 1) + 0.08, min(c['out'], d['at'] - 0.25)), 3); d['at'] = round(max(d['at'], c['out'] + 0.15), 3)

# captions: phrases of up to 24 characters, cut at punctuation; Papi's words are his own colour
SHOW = {'mtg': 'MTG', 'papi': 'Papi'}
PHRASE = [(('thirty', 'seven', 'cents'), '37¢'), (('fifty', 'eight', 'cents'), '58¢'), (('ninety', 'five', 'cents'), '95¢'),
          (('one', 'whole', 'dollar'), 'one whole dollar'), (('one', 'dollar'), '$1.00'), (('five', 'cent'), '5¢'),
          (('thirty', 'seven'), '37'), (('fifty', 'eight'), '58')]
KEY = {'prices', 'gap', 'papi', 'rule', 'crowd', 'different', 'parity', 'find', 'filter', 'execute', 'fast', 'question', 'settles', 'whole',
       'halves', 'keys', 'doors', 'blink', 'taken', 'mango', 'mangoes', 'same', 'both', 'second'}
def mk_toks(ws):
    toks, j = [], 0
    while j < len(ws):
        w = ws[j]; s_ = w['w']; base = re.sub(r'[,.?!:]+$', '', s_)
        hit = None
        for seq, rep in PHRASE:
            n = len(seq)
            if tuple(norm(z['w']) for z in ws[j:j + n]) == seq: hit = (n, rep); break
        if hit:
            n, rep = hit; tail = re.sub(r'^[^,.?!:]*', '', ws[j + n - 1]['w'])
            toks.append(dict(w=rep + tail, a=w['a'], b=ws[j + n - 1]['b'], who=w['who'])); j += n; continue
        toks.append(dict(w=SHOW.get(norm(base), base) + s_[len(base):], a=w['a'], b=w['b'], who=w['who'])); j += 1
    return toks
def kflag(z): return int(norm(z['w']) in KEY or re.sub(r'[,.?!:]', '', z['w']) in ('YES', 'NO') or '¢' in z['w'] or '$' in z['w'])
def L(ws): return len(' '.join(y['w'] for y in ws))
caps = []
groups = []
for w in cut_words:
    if not groups or groups[-1][0]['p'] != w['p']: groups.append([w])
    else: groups[-1].append(w)
for g in groups:
    toks = mk_toks(g); sents, cur = [], []
    for z in toks:
        cur.append(z)
        if z['w'][-1] in '.?!:': sents.append(cur); cur = []
    if cur: sents.append(cur)
    lines = []
    for s in sents:
        n = -(-L(s) // 24); per = L(s) / n; i0 = 0
        for k in range(n - 1):
            best, bi = 1e9, None
            for j in range(i0 + 1, len(s)):
                d = abs(L(s[i0:j]) - per) - (5 if s[j - 1]['w'][-1] == ',' else 0)
                if L(s[i0:j]) <= 26 and d < best: best, bi = d, j
            if bi is None: break
            lines.append(s[i0:bi]); i0 = bi
        lines.append(s[i0:])
    M = []
    for ln in lines:
        if M and L(M[-1] + ln) <= 22 and ln[0]['a'] - M[-1][-1]['b'] < 0.7: M[-1] = M[-1] + ln
        else: M.append(ln)
    for ln in M: caps.append(dict(t0=ln[0]['a'] - 0.05, who=ln[0]['who'], w=[dict(w=z['w'], a=z['a'], k=kflag(z)) for z in ln]))
for a, b in zip(caps, caps[1:]): a['t1'] = min(b['t0'] - 0.02, a['w'][-1]['a'] + 1.8)
caps[-1]['t1'] = caps[-1]['w'][-1]['a'] + 0.9

out = dict(fps=FPS, T=TOTAL, var=VAR, cue=C, caps=caps, papi=papi_tl)
open(os.path.join(HERE, 'stage', f'timeline-{VAR}.js'), 'w').write('window.TLS=window.TLS||{};window.TLS[' + json.dumps(VAR) + ']=' + json.dumps(out) + ';\n')
json.dump(dict(voice=voice, C=C, T=TOTAL, papi=papi_tl, tempo=TEMPO), open(os.path.join(W, f'timeline-{VAR}.json'), 'w'), indent=1)
print(VAR, 'total', TOTAL, 's; voice end', round(VOICE_END, 2), '; tempo', TEMPO, '; captions', len(caps))
