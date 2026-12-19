"""Parity explainer 2 (One Question, Two Prices): the timeline (from explainer 1). python3 gen_tl.py WORK [VARIANT]   (VARIANT: mtg | neutral | tiktok)

WORK holds voice-raw.json (HeyGen create_speech with word timestamps, Leo) and voice-take.wav. Writes stage/timeline-<VARIANT>.js
(window.TL: cues, captions, total length) and WORK/timeline-<VARIANT>.json (where each voice paragraph sits, for mix.py).

Every word in full (MTG, 18 Dec 2026): HeyGen's end time for the last word before a pause runs 0.2 to 0.6 s early, so each paragraph's
end is measured in the take itself (the last 10 ms above -50 dB before the next word starts), and each paragraph is cut after that."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS, CTA, BODY
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2] if len(sys.argv) > 2 else 'mtg'
FPS, LEAD, TAIL = 30, 0.45, 4.0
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
RETAKE = {10: 'fix10'}   # the first take swallowed "Here's the catch": paragraph 10 recorded again
IN_TAKE = {10: 32}       # how many words that paragraph has in the first take (the retake adds "Well,")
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
        env = env_m; i += IN_TAKE.get(k, n); continue
    for want, w in zip(t.split(), ws): assert norm(want) == norm(w['text']), (want, w['text'])
    nxt = words[i + n]['start_time'] if i + n < len(words) else len(x) / sr
    prv = words[i - 1]['end_time'] if i else 0.0
    P.append(dict(k=k, text=t, words=ws, src0=real_start(ws[0]['start_time'], prv) - 0.03, src1=real_end(ws[-1]['end_time'], nxt) + 0.06))
    i += n

# the cut: the body (paragraphs 0 to 18) and this variant's call to action, each paragraph after the last one's real end plus a breath
ORDER = list(range(BODY)) + [CTA[VAR]]
GAP = {1: 0.25, 2: 0.3, 3: 0.25, 4: 0.25, 5: 0.12, 6: 0.12, 7: 0.3, 8: 0.12, 9: 0.12, 10: 0.3, 11: 0.25, 12: 0.2, 13: 0.12, 14: 0.12,
       15: 0.12, 16: 0.3, 17: 0.25, 18: 0.3, 19: 0.45}   # MTG's cut stays under 3:00 (YouTube Shorts)
voice, cut_words, t = [], [], LEAD
for j, k in enumerate(ORDER):
    p = P[k]
    if j: t += 0.2 + GAP.get(j if k < BODY else 19, 0.0)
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
    TWO=cue(0, 'two'), GAP0=cue(0, 'gap'),
    P1=pstart(1), STAY=cue(1, 'stay'),
    P2=pstart(2), SIDES=cue(2, 'sides'), YES2=cue(2, 'yes'), NO2=cue(2, 'no'), RIGHT=cue(2, 'right'), ZERO=cue(2, 'zero'),
    P3=pstart(3), RULE=cue(3, 'rule'), PLUS=cue(3, 'plus'), SIXTY=cue(3, 'sixty'), FORTY=cue(3, 'forty'), SUM3=cue(3, 'one', 4), BAL=cue(3, 'perfectly'),
    P4=pstart(4), NOBODY=cue(4, 'nobody'), MANY=cue(4, 'many'), CROWD=cue(4, 'crowd'),
    P5=pstart(5), BREAD=cue(5, 'loaf'), SAMEB=cue(5, 'same', 3), DIFF=cue(5, 'different'), CUST=cue(5, 'customers'),
    P6=pstart(6), TWOP=cue(6, 'two'), MOMENT=cue(6, 'moment'),
    P7=pstart(7), CAPE=cue(7, 'will'), A41=cue(7, 'forty'), B55=cue(7, 'fifty'),
    P8=pstart(8), S96=cue(8, 'ninety'), FULL=cue(8, 'full'),
    P9=pstart(9), GAPW=cue(9, 'gap'), HOLD=cue(9, 'hold'), WEATHER=cue(9, 'weather'), RAIN=cue(9, 'rain'), SHINE=cue(9, 'shine'),
    P10=pstart(10), CATCH=cue(10, 'catch'), MS=cue(10, 'milliseconds'), THOUS=cue(10, 'thousands'), MOVING=cue(10, 'moving'), NOPERSON=cue(10, 'no'),
    P11=pstart(11), PARITY=cue(11, 'parity'), FOUR=cue(11, 'four'),
    ST1=pstart(12), WATCH=cue(12, 'watch'),
    ST2=pstart(13), RULES=cue(13, 'rules'),
    ST3=pstart(14), FEES=cue(14, 'fees'), THIN=cue(14, 'thin'), DIFFR=cue(14, 'different'), SWALLOW=cue(14, 'swallow'),
    ST4=pstart(15), REAL=cue(15, 'real'), BOTH=cue(15, 'both'), FAST=cue(15, 'fast'), CLOSES=cue(15, 'closes'),
    P16=pstart(16), NOTG=cue(16, 'guessing'), NOTC=cue(16, 'crypto'), TWOPR=cue(16, 'two'),
    P17=pstart(17), PAPIW=cue(17, 'papi'),
    P18=pstart(18), NOW=cue(18, 'now'),
    CTA=pstart(19), VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
if VAR == 'mtg': C.update(URL=cue(19, 'mtg'), STEP=cue(19, 'step'))
elif VAR == 'site': C.update(URL=cue(19, 'join'), STEP=cue(19, 'step'), KEEP=cue(19, 'keep'))
else: C.update(URL=cue(19, 'ask'), STEP=cue(19, 'step'))
C['END'] = round(pend(BODY - 1) + 0.3, 3)

# captions: phrases of up to 24 characters, cut at punctuation, the spoken address as it is written
SHOW = {'mtg': 'MTG', 'papi': 'Papi'}   # YES and NO stay as the script writes them (capitals only for the two sides)
PHRASE = [(('forty', 'one', 'cents'), '41¢'), (('fifty', 'five', 'cents'), '55¢'), (('ninety', 'six', 'cents'), '96¢'), (('sixty', 'cents'), '60¢'),
          (('forty', 'cents'), '40¢'), (('one', 'dollar'), '$1.00'), (('four', 'cent'), '4¢')]
toks, j, cw = [], 0, [w for w in cut_words if w['p'] < BODY]
while j < len(cw):
    w = cw[j]; s_ = w['w']; base = re.sub(r'[,.?!:]+$', '', s_)
    hit = None
    for seq, rep in PHRASE:
        n = len(seq)
        if tuple(norm(z['w']) for z in cw[j:j + n]) == seq: hit = (n, rep); break
    if hit:
        n, rep = hit; tail = re.sub(r'^[^,.?!:]*', '', cw[j + n - 1]['w'])
        toks.append(dict(w=rep + tail, a=w['a'], b=cw[j + n - 1]['b'])); j += n; continue
    toks.append(dict(w=SHOW.get(norm(base), base) + s_[len(base):], a=w['a'], b=w['b'])); j += 1
KEY = {'prices', 'gap', 'papi', 'rule', 'balanced', 'nobody', 'platforms', 'crowd', 'different', 'customers', 'interesting', 'catch',
       'milliseconds', 'parity', 'watch', 'match', 'check', 'act', 'fast', 'question', 'settles', 'bread', 'same'}
caps = []
def kflag(z): return int(norm(z['w']) in KEY or re.sub(r'[,.?!:]', '', z['w']) in ('YES', 'NO') or '¢' in z['w'] or '$' in z['w'] or '%' in z['w'])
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
