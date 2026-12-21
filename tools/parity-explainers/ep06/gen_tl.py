"""Parity explainer 6 (Your First Week With Parity): the timeline. python3 gen_tl.py WORK VARIANT   (mtg | neutral | site)
-> stage/timeline-VARIANT.js and WORK/timeline-VARIANT.json.

WORK: voice-raw.json and voice-take.wav (Leo, one request with all three calls to action), papi/<line>.wav and papi/<line>.json (Papi's two
lines in his own voice, word times), clips.json (each clip's length; for a talking clip where his speech starts and ends).
Leo's paragraphs come from episode 4's loader (the delivery tags are timed like words: dropped where they are; every paragraph ends where the
take really falls silent, 80 ms under -50 dB). Papi's talking clips from episode 2's: his long pauses cut down to 0.22 s with a punch in.
Papi's silent reactions each sit on the very words they answer (MTG, 19 Dec 2026). No em or en dashes."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS, PARAS2, CTA, PAPI, SEQ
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
    for want in t.split():                    # a word the take splits in two ("two-factor": two, factor) takes both
        got = ''
        while norm(got) != norm(want):
            assert norm(want).startswith(norm(got + raw[r]['text'])), (want, got, raw[r]['text'])
            got += raw[r]['text']; words.append(raw[r]); r += 1
assert r == len(raw), (r, len(raw))
x, sr = sf.read(os.path.join(W, 'voice-take.wav')); x = x.mean(1) if x.ndim > 1 else x
env = envelope(x, sr)
def real_end(e, nxt):
    a, b = int(e * 100), int((nxt - 0.05) * 100)
    for i in range(a, max(a, b - 8)):
        if (env[i:i + 8] < -50).all(): return max(e, i / 100)
    return max(e, b / 100)
DROPHEAD = {10: 3}     # Leo skipped "Taking funds out?" (the take gives those three words 0.3 s): the paragraph starts at "Withdrawals"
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
    d = DROPHEAD.get(k, 0)
    if d: prv = ws[d - 1]['end_time']; ws = ws[d:]; t = ' '.join(t.split()[d:])
    P.append(dict(text=t, words=ws, src0=max(prv + 0.05, ws[0]['start_time'] - 0.06) - 0.03, src1=real_end(ws[-1]['end_time'], nxt) + 0.06))
assert i == len(words)
P = dict(enumerate(P))
# the new minimums (21 Dec 2026): Leo's second take, its paragraphs cut the same way, each from its own file
raw2 = [w for w in json.load(open(os.path.join(W, 'voice-raw2.json')))['original_words'] if norm(w['text'])]
x2, sr2 = sf.read(os.path.join(W, 'voice-take2.wav')); x2 = x2.mean(1) if x2.ndim > 1 else x2
env2 = envelope(x2, sr2); r2 = 0; seen = []
for key, (tag, t) in PARAS2:
    for tw in tag.split():
        assert norm(raw2[r2]['text']) == norm(tw), (tag, raw2[r2]['text']); r2 += 1
    i0 = r2; ws = []
    for want in t.split():
        assert norm(raw2[r2]['text']) == norm(want), (key, want, raw2[r2]['text']); ws.append(raw2[r2]); r2 += 1
    seen.append((key, t, ws, raw2[i0 - 1]['end_time'] if i0 else 0.0))
assert r2 == len(raw2)
for n, (key, t, ws, prv) in enumerate(seen):
    nxt = seen[n + 1][2][0]['start_time'] - 0.4 if n + 1 < len(seen) else len(x2) / sr2
    a, b = int(ws[-1]['end_time'] * 100), int((nxt - 0.05) * 100); end = ws[-1]['end_time']
    for j in range(a, max(a, b - 8)):
        if (env2[j:j + 8] < -50).all(): end = max(end, j / 100); break
    else: end = max(end, b / 100)
    P[key] = dict(text=t, words=ws, src0=max(prv + 0.05, ws[0]['start_time'] - 0.06) - 0.03, src1=end + 0.06, file='voice-take2.wav')

clips = json.load(open(os.path.join(W, 'clips.json')))
GAP_NN, GAP_NP, GAP_PN = 0.2, 0.06, 0.18
PCUT, PKEEP = 0.36, 0.22
# a breath between Leo's paragraphs, a little longer where the picture changes
GAPX = {0: .25, 1: .35, 2: .35, 3: .35, 'add': .3, 4: .4, 5: .3, 6: .35, 7: .35, 8: .3, 9: .3, 10: .4, 11: .3, 12: .3, 13: .35, 14: .3, 'CTA': .45}
voice, cw, papi_tl, t, prev = [], [], [], LEAD, None
for kind, ref in SEQ[VAR]:
    if kind == 'N':
        k = CTA[VAR] if ref == 'CTA' else ref; p = P[k]
        if prev is not None: t += (GAP_PN if prev == 'P' else GAP_NN) + GAPX.get(ref, 0.0)
        at = t
        voice.append(dict(kind='N', k=k, at=round(at, 3), src=round(p['src0'], 3), dur=round(p['src1'] - p['src0'], 3), file=p.get('file', 'voice-take.wav'), tempo=1.0))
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
    IMIN=ps('imin'),
    P0=ps(0), WEEK=cue(0, 'week'), STEPBY=cue(0, 'step'), NOSURP=cue(0, 'surprises'),
    P1=ps(1), INVIT=cue(1, 'invitation'), PERSONAL=cue(1, 'personal'), ONLY=cue(1, 'only'), TAPLINK=cue(1, 'tap'), CREATE=cue(1, 'create'),
    FREE=cue(1, 'free'), JFEE=cue(1, 'joining'), MFEE=cue(1, 'monthly'),
    P2=ps(2), LOCK=cue(2, 'lock'), TURN=cue(2, 'turn'), GOOGLE=cue(2, 'google'), NEEDS=cue(2, 'needs'), WDR2=cue(2, 'withdrawal'),
    P3=ps(3), ADDF=cue(3, 'funds'), DASH=cue(3, 'dashboard'), TAPF=cue(3, 'tap'), USDT=cue(3, 'usdt'), USDC=cue(3, 'usdc'), DIGITAL=cue(3, 'digital'),
    ERC=cue(3, 'e'), BEP=cue(3, 'b'), NODEP=cue(3, 'deposit'), MIN3=cue(3, 'minimum'), THOUS=cue(3, 'thousand'), RISE=cue(3, 'rise'), FIVE=cue(3, 'five'),
    ADDP=ps('add'), ADDMORE=cue('add', 'add'), ADD250=cue('add', 'two'),
    P4=ps(4), FORGET=cue(4, 'forget'), PROOF=cue(4, 'proof'), FILL=cue(4, 'fill'), AMOUNT=cue(4, 'amount'), PASTE=cue(4, 'paste'), HASH=cue(4, 'hash'),
    RECEIPT=cue(4, 'receipt'), SUBMIT=cue(4, 'submit'), KEEP=cue(4, 'keep'), NEVER=cue(4, 'never'), TWICE=cue(4, 'twice'),
    WHENP=ps('when'), TRADINGP=cue('when', 'trading'),
    P5=ps(5), PARCEL=cue(5, 'parcel'), DISP=cue(5, 'dispatched'), TRANSIT=cue(5, 'transit'), DELIV=cue(5, 'delivered'), STAGES=cue(5, 'stages'),
    POSTED5=cue(5, 'posted'), TRADES5=cue(5, 'trades'), RESULTS5=cue(5, 'results'),
    P6=ps(6), POSTED6=cue(6, 'posted'), TRADES6=cue(6, 'trades'), RESULTS6=cue(6, 'results'), THAT6=cue(6, 'that'),
    P7=ps(7), COURIER=cue(7, 'courier'), CUTOFF=cue(7, 'cutoff'), SEVEN=cue(7, 'seven'), PANAMA=cue(7, 'panama'), BEFORE=cue(7, 'before'),
    SAME=cue(7, 'same'), AFTER=cue(7, 'after'), NEXT7=cue(7, 'next'),
    P8=ps(8), MON=cue(8, 'monday'), POSTMON=cue(8, 'posted'), TUE=cue(8, 'tuesday'), WED=cue(8, 'wednesday'),
    P9=ps(9), PROFITS=cue(9, 'profits'), ADDED=cue(9, 'added'), AUTO=cue(9, 'automatically'), NEXT9=cue(9, 'next'),
    P10=ps(10), WD=cue(10, 'withdrawals'), WD20=cue(10, 'twenty'), H48=cue(10, 'forty'), FEE1=cue(10, 'one'),
    P11=ps(11), HOLD=cue(11, 'hold'), NINETY=cue(11, 'ninety'), EARLIER=cue(11, 'earlier'), EXTRA=cue(11, 'extra'), AFTER90=cue(11, 'after'),
    NOEARLY=cue(11, 'no'),
    P12=ps(12), CLEAR=cue(12, 'clear'),
    P13=ps(13), R1=cue(13, 'invitation'), R2=cue(13, 'lock'), R3=cue(13, 'funds'), R4=cue(13, 'proof'), R5=cue(13, 'posted'), R6=cue(13, 'trades'),
    R7=cue(13, 'results'), STOPS=cue(13, 'stops'), NOSURP13=cue(13, 'surprises'),
    P14=ps(14), GUAR=cue(14, 'guaranteed'), UPDOWN=cue(14, 'up'), NOWKNOW=cue(14, 'now'), EXACTLY=cue(14, 'exactly'),
    CTA=ps('CTA'), DAYONE=cue('CTA', 'day'), VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
C['ACT'] = cue('CTA', {'mtg': 'go', 'neutral': 'ask', 'site': 'tap'}[VAR])
C['LEARN'] = cue('CTA', 'learn') if VAR != 'site' else round(cue('CTA', 'register') + 0.6, 3)
if VAR == 'mtg': C.update(URL=cue('CTA', 'mtg'), EXPL=cue('CTA', 'every'))
if VAR == 'neutral': C.update(PERSON=cue('CTA', 'person'), EXPL=cue('CTA', 'walk'))
if VAR == 'site': C.update(JOIN=cue('CTA', 'join'), EXPL=cue('CTA', 'every'), REG=cue('CTA', 'register'), KEEP=cue('CTA', 'right'))
C['BTN'] = round({'mtg': C.get('URL', 0) - 0.2, 'neutral': C['ACT'] - 0.15, 'site': C.get('JOIN', 0) - 0.25}[VAR], 3)   # the gold button appears

# Papi's silent reactions, each on the very words it answers: clip, in, latest out, and (optional) the longest he stays
SIL = [('envelope', C['INVIT'] - 0.35, C['P2'] - 0.45),            # "your invitation ... by personal invitation only": he opens his invitation
       ('phonecode', C['TURN'] - 0.3, C['P3'] - 0.45),              # "Turn on two-factor authentication": he types his code
       ('receipt', C['PASTE'] - 0.35, C['WHENP'] - 0.3),            # "paste your transaction hash, the receipt number ... keep that receipt"
       ('parcel', C['PARCEL'] - 0.35, C['P6'] - 0.45),              # "like a parcel: dispatched, in transit, delivered": he delivers it
       ('watch', C['CUTOFF'] - 0.3, C['BEFORE'] - 0.2),             # "a daily cutoff: seven PM": his watch
       ('calendar', C['HOLD'] - 0.45, C['P12'] - 0.4),              # "a ninety day hold": he crosses off the days
       ('nod', C['CLEAR'] - 0.3, C['P13'] - 0.45),                  # "Clear rules, up front.": a wink and a thumbs up
       ('execute', C['NOWKNOW'] - 0.35, C['CTA'] - 0.4),            # "now you know exactly how it works": a clap and a fist pump
       ('leftpoint', C['BTN'] - 0.1, TOTAL, 300)]                   # his LEFT hand points at the gold button from the moment it appears
SKIPS = {'leftpoint': 0.4}
for n, a, b, *mx in SIL:
    o = min(b, a + mx[0]) if mx else min(b, a + clips[n]['len'] - 0.05)
    papi_tl.append(dict(name=n, at=round(a, 3), out=round(o, 3), len=clips[n]['len'], talk=False, **({'skip': SKIPS[n]} if n in SKIPS else {})))
for d in papi_tl:
    if d['talk']: d['out'] = round(d['say1'] + 0.6, 3)
papi_tl.sort(key=lambda d: d['at'])

# captions: phrases of up to 24 characters, cut at punctuation; money as it is written; Papi's lines in his own (teal) box
PHRASE = [(('e', 'r', 'c', '20'), 'ERC20'), (('b', 'e', 'p', '20'), 'BEP20'), (('one', 'thousand', 'dollars'), '$1,000'),
          (('two', 'hundred', 'and', 'fifty', 'dollars'), '$250'), (('twenty', 'dollars'), '$20'),
          (('five', 'and', 'ten', 'thousand'), '$5,000 and $10,000'), (('seven', 'pm'), '7 PM'), (('seven',), '7'),
          (('forty', 'eight', 'hours'), '48 hours'), (('one', 'percent'), '1%'), (('five', 'percent'), '5%'), (('ninety', 'day'), '90 day'),
          (('ninety', 'days'), '90 days'), (('mtg', 'tribe', 'dot', 'com', 'slash', 'parity'), 'mtgtribe.com/parity')]
KEY = {'invitation', 'free', 'lock', 'two-factor', 'google', 'authenticator', 'withdrawal', 'funds', 'usdt', 'usdc', 'digital', 'erc20', 'bep20',
       'proof', 'hash', 'receipt', 'submit', 'twice', 'parcel', 'dispatched', 'transit', 'delivered', 'posted', 'trades', 'results', 'cutoff',
       'panama', 'monday', 'tuesday', 'wednesday', 'automatically', 'withdrawals', 'hold', 'extra', 'clear', 'stops', 'surprises',
       'guaranteed', 'exactly', 'decide', 'next', 'week', 'trading', 'deposit', 'fee'}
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
