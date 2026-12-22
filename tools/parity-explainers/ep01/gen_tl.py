"""Parity explainer 1: the timeline. python3 gen_tl.py WORK [VARIANT]   (VARIANT: mtg | neutral | tiktok)

WORK holds voice-raw.json (HeyGen create_speech with word timestamps, Leo) and voice-take.wav. Writes stage/timeline-<VARIANT>.js
(window.TL: cues, captions, total length) and WORK/timeline-<VARIANT>.json (where each voice paragraph sits, for mix.py).

Every word in full (MTG, 18 Dec 2026): HeyGen's end time for the last word before a pause runs 0.2 to 0.6 s early, so each paragraph's
end is measured in the take itself (the last 10 ms above -50 dB before the next word starts), and each paragraph is cut after that."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS, CTA
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2] if len(sys.argv) > 2 else 'mtg'
FPS, LEAD, TAIL = 30, 0.45, 4.4
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
TAGW = {'deep', 'voice', 'serious', 'warm', 'excited'}

raw = json.load(open(os.path.join(W, 'voice-raw.json')))['original_words']
words = [w for w in raw if norm(w['text']) and norm(w['text']) not in TAGW]
x, sr = sf.read(os.path.join(W, 'voice-take.wav')); x = x.mean(1) if x.ndim > 1 else x
hop = int(sr * 0.01); nf = len(x) // hop
env = 20 * np.log10(np.sqrt((x[:nf * hop].reshape(nf, -1) ** 2).mean(1)) + 1e-9)
def real_end(e, nxt):                       # the first moment after HeyGen's end time where the take stays under -50 dB for 80 ms
    a, b = int(e * 100), int((nxt - 0.05) * 100)
    for i in range(a, max(a, b - 8)):
        if (env[i:i + 8] < -50).all(): return max(e, i / 100)
    return max(e, b / 100)
def real_start(s, prv):                      # HeyGen's start times are not late; a little air before the first word
    return max(prv + 0.05, s - 0.06)

# the paragraphs in the take; a retake replaces a whole paragraph (RETAKE: paragraph -> its own wav and json in WORK)
RETAKE = {3: 'fix3', 22: 'ctasite'}   # 22: the call to action for his own page (MTG, 19 Dec 2026), recorded on its own
def envelope(path):
    y, r = sf.read(path); y = y.mean(1) if y.ndim > 1 else y; h = int(r * 0.01); m = len(y) // h
    return 20 * np.log10(np.sqrt((y[:m * h].reshape(m, -1) ** 2).mean(1)) + 1e-9), len(y) / r
P, i = [], 0
for k, (tag, t) in enumerate(PARAS):
    n = len(t.split()); ws = words[i:i + n]
    if k in RETAKE:
        rw = [w for w in json.load(open(os.path.join(W, RETAKE[k] + '.json')))['original_words'] if norm(w['text']) not in TAGW]
        for want, w in zip(t.split(), rw): assert norm(want) == norm(w['text']), (want, w['text'])
        env_m, env_r = env, None
        env, ln = envelope(os.path.join(W, RETAKE[k] + '.wav'))
        P.append(dict(k=k, text=t, words=rw, file=RETAKE[k] + '.wav', src0=real_start(rw[0]['start_time'], 0.0) - 0.03, src1=real_end(rw[-1]['end_time'], ln) + 0.06))
        env = env_m; i += n; continue
    for want, w in zip(t.split(), ws): assert norm(want) == norm(w['text']), (want, w['text'])
    nxt = words[i + n]['start_time'] if i + n < len(words) else len(x) / sr
    prv = words[i - 1]['end_time'] if i else 0.0
    P.append(dict(k=k, text=t, words=ws, src0=real_start(ws[0]['start_time'], prv) - 0.03, src1=real_end(ws[-1]['end_time'], nxt) + 0.06))
    i += n

# the cut: the body (paragraphs 0 to 18) and this variant's call to action, each paragraph after the last one's real end plus a breath
ORDER = list(range(19)) + [CTA[VAR]]
GAP = {3: 0.4, 4: 0.2, 5: 0.3, 6: 0.2, 7: 0.4, 10: 0.4, 11: 0.35, 12: 0.25, 13: 0.4, 14: 0.35, 16: 0.25, 17: 0.4, 18: 0.3, 19: 0.6}
voice, cut_words, t = [], [], LEAD
for j, k in enumerate(ORDER):
    p = P[k]
    if j: t += 0.24 + GAP.get(j if k < 19 else 19, 0.0)
    at = t; off = at - p['src0']
    voice.append(dict(k=k, at=round(at, 3), src=round(p['src0'], 3), dur=round(p['src1'] - p['src0'], 3), file=p.get('file', 'voice-take.wav')))
    for w, sw in zip(p['words'], p['text'].split()): cut_words.append(dict(w=sw, a=round(w['start_time'] + off, 3), b=round(w['end_time'] + off, 3), p=j))
    t = at + (p['src1'] - p['src0'])
VOICE_END = t
TOTAL = round(VOICE_END + TAIL, 2)

# cues: the moment a word starts (para index in ORDER, word, nth occurrence in that paragraph)
def cue(p, word, n=1, off=0.0):
    for w in cut_words:
        if w['p'] == p and norm(w['w']).rstrip("'s") == norm(word).rstrip("'s") or (w['p'] == p and norm(w['w']) == norm(word)):
            n -= 1
            if n == 0: return round(w['a'] + off, 3)
    raise KeyError((p, word))
def pstart(p): return [w for w in cut_words if w['p'] == p][0]['a']
def pend(p): return voice[p]['at'] + voice[p]['dur']
C = dict(
    P1=pstart(1), Q1=cue(1, 'will'), Q2=cue(1, 'will', 2), Q3=cue(1, 'who'),
    BIL=cue(2, 'billions'), CALLED=cue(2, 'prediction'), HOW=cue(2, "here's"),
    P3=pstart(3), BUY=cue(3, 'buy'), SELL=cue(3, 'sell'), QS=cue(3, 'answers'), TWO=cue(3, 'two'), YES=cue(3, 'yes'), NO=cue(3, 'no'),
    P4=pstart(4), PRICE=cue(4, 'price'), ZERO=cue(4, 'zero'), DOLLAR=cue(4, 'dollar'), RIGHT=cue(4, 'right'), RPAY=cue(4, 'pays'),
    WRONG=cue(4, 'wrong'), NOTHING=cue(4, 'nothing'),
    P5=pstart(5), CLEVER=cue(5, 'clever'), CROWD=cue(5, "crowd's"), GUESS=cue(5, 'guess'), S70=cue(5, 'seventy'), PCT=cue(5, 'seventy', 2), PERCENT=cue(5, 'percent'),
    P6=pstart(6), RAIN70=cue(6, 'seventy'), ONE=cue(6, 'one'), SERVICE=cue(6, 'service'), THOUSANDS=cue(6, 'thousands'), MONEY=cue(6, 'money'), MOVES=cue(6, 'moves'), NEWS=cue(6, 'news'),
    P7=pstart(7), CAPE=cue(7, 'will'), E70=cue(7, 'seventy'),
    CLOUDS=cue(8, 'clouds'), BUYYES=cue(8, 'buy'), CLIMB=cue(8, 'climbs'), E85=cue(8, 'eighty'),
    RAINS=cue(9, 'rains'), YPAY=cue(9, 'yes'), NPAY=cue(9, 'no'), SELLANY=cue(9, 'sell'),
    P10=pstart(10), ANY=cue(10, 'anything'), ELEC=cue(10, 'elections'), SPORTS=cue(10, 'sports'), ECON=cue(10, 'economy'), CRYPTO=cue(10, 'crypto'), AWARD=cue(10, 'award'),
    P11=pstart(11), Y1988=cue(11, 'nineteen'), IOWA=cue(11, 'university'), FORE=cue(11, 'forecast'), POLLS=cue(11, 'beat'),
    P12=pstart(12), KAL=cue(12, 'kalshi'), REG=cue(12, 'regulated'), POLY=cue(12, 'polymarket'), CHAIN=cue(12, 'blockchain'), TENS=cue(12, 'tens'), MONTH=cue(12, 'month'),
    P13=pstart(13), NOTICE=cue(13, 'notice'),
    P14=pstart(14), OWN=cue(14, 'own'), SAMEQ=cue(14, 'same'), TWOP=cue(14, 'different'), A41=cue(14, 'forty'), B55=cue(14, 'fifty'),
    P15=pstart(15), S96=cue(15, 'ninety'), FULL=cue(15, 'full'), GAPW=cue(15, 'gap'),
    P16=pstart(16), CLOSE=cue(16, 'close'), MS=cue(16, 'milliseconds'), FIND=cue(16, 'finding'), CHECK=cue(16, 'checking'), ACT=cue(16, 'acting'), PARITY=cue(16, 'parity'),
    P17=pstart(17), KNOW=cue(17, 'know'), TURNS=cue(17, 'turns'), SHOWS=cue(17, 'shows'),
    P18=pstart(18), NOW=cue(18, 'now'),
    CTA=pstart(19), VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
if VAR == 'mtg': C.update(URL=cue(19, 'mtg'), STEP=cue(19, 'step'))
elif VAR == 'tiktok': C.update(URL=cue(19, 'link'), STEP=cue(19, 'step'))
elif VAR == 'site': C.update(URL=cue(19, 'join'), STEP=cue(19, 'step'), KEEP=cue(19, 'keep'))
else: C.update(URL=cue(19, 'ask'), STEP=cue(19, 'step'))
C['END'] = round(pend(18) + 0.3, 3)

# captions: phrases of up to 24 characters, cut at punctuation, the spoken address as it is written
SHOW = {'yes': 'YES', 'no': 'NO', 'mtg': 'MTG'}
toks, j, cw = [], 0, [w for w in cut_words if w['p'] < 19]
while j < len(cw):
    w = cw[j]; s = w['w']; base = re.sub(r'[,.?!:]+$', '', s)
    seq = [norm(z['w']) for z in cw[j:j + 2]]
    if seq == ['nineteen', 'eighty'] and j + 2 < len(cw): toks.append(dict(w='1988,', a=w['a'], b=cw[j + 2]['b'])); j += 3; continue
    num = {('seventy', 'cents'): '70¢', ('seventy', 'percent'): '70%', ('eighty', 'five'): None, ('forty', 'one'): None, ('fifty', 'five'): None, ('ninety', 'six'): None}
    if tuple(seq) in num:
        n3 = [norm(z['w']) for z in cw[j:j + 3]]
        m = {('eighty', 'five', 'cents'): '85¢', ('forty', 'one', 'cents'): '41¢', ('fifty', 'five', 'cents'): '55¢', ('ninety', 'six', 'cents'): '96¢'}.get(tuple(n3))
        if m:
            tail = re.sub(r'^[a-z]+', '', cw[j + 2]['w'].lower()); toks.append(dict(w=m + tail, a=w['a'], b=cw[j + 2]['b'])); j += 3; continue
        if num[tuple(seq)]:
            tail = re.sub(r'^[a-z]+', '', cw[j + 1]['w'].lower()); toks.append(dict(w=num[tuple(seq)] + tail, a=w['a'], b=cw[j + 1]['b'])); j += 2; continue
    if seq == ['one', 'dollar'] or (len(seq) == 2 and seq[0] == 'one' and seq[1] == 'dollar'):
        tail = re.sub(r'^[a-z]+', '', cw[j + 1]['w'].lower()); toks.append(dict(w='$1.00' + tail, a=w['a'], b=cw[j + 1]['b'])); j += 2; continue
    toks.append(dict(w=SHOW.get(norm(base), base) + s[len(base):], a=w['a'], b=w['b'])); j += 1
KEY = {'price', 'tomorrow', 'billions', 'prediction', 'market', 'yes', 'no', 'nothing', 'clever', 'guess', 'forecast', 'thousands', 'news', 'clouds',
       'anything', 'new', 'polls', 'kalshi', 'polymarket', 'blockchain', 'notice', 'different', 'gap', 'milliseconds', 'parity', 'question'}
caps = []
def kflag(z): return int(norm(z['w']) in KEY or '¢' in z['w'] or '$' in z['w'] or '%' in z['w'])
sents, cur = [], []
for z in toks:
    cur.append(z)
    if z['w'][-1] in '.?!:': sents.append(cur); cur = []
if cur: sents.append(cur)
def L(ws): return len(' '.join(y['w'] for y in ws))
lines = []
for s in sents:
    n = -(-L(s) // 24); per = L(s) / n; i0 = 0
    for k in range(n - 1):                    # break near an even share, after a comma if one is close
        best, bi = 1e9, None
        for j in range(i0 + 1, len(s)):
            d = abs(L(s[i0:j]) - per) - (5 if s[j - 1]['w'][-1] == ',' else 0)
            if L(s[i0:j]) <= 26 and d < best: best, bi = d, j
        if bi is None: break
        lines.append(s[i0:bi]); i0 = bi
    lines.append(s[i0:])
M = []
for ln in lines:                              # a short sentence joins the one before it when both fit on one line ("YES, or NO.")
    if M and L(M[-1] + ln) <= 22 and ln[0]['a'] - M[-1][-1]['b'] < 0.7: M[-1] = M[-1] + ln
    else: M.append(ln)
for ln in M: caps.append(dict(t0=ln[0]['a'] - 0.05, w=[dict(w=z['w'], a=z['a'], k=kflag(z)) for z in ln]))
for a, b in zip(caps, caps[1:]): a['t1'] = min(b['t0'] - 0.02, a['w'][-1]['a'] + 1.8)
caps[-1]['t1'] = caps[-1]['w'][-1]['a'] + 0.9

out = dict(fps=FPS, T=TOTAL, var=VAR, cue=C, caps=caps)
os.makedirs(os.path.join(HERE, 'stage'), exist_ok=True)
open(os.path.join(HERE, 'stage', f'timeline-{VAR}.js'), 'w').write('window.TLS=window.TLS||{};window.TLS[' + json.dumps(VAR) + ']=' + json.dumps(out) + ';\n')
json.dump(dict(voice=voice, C=C, T=TOTAL), open(os.path.join(W, f'timeline-{VAR}.json'), 'w'), indent=1)
print(VAR, 'total', TOTAL, 's; voice end', round(VOICE_END, 2), '; captions', len(caps))
