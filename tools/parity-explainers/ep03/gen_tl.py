"""Parity explainer 3 (Why Now): the timeline. python3 gen_tl.py WORK   ->   stage/timeline-site.js and WORK/timeline-site.json

One cut ('site'): it plays on MTG's Parity page and on builders' copies alike. WORK: voice-raw.json and voice-take.wav (Leo, one request),
clips.json (the length of each of Papi's clips). Every word in full: each paragraph ends where the take really falls silent (80 ms under -50 dB).
Papi never speaks here: his clips (SIL) come in on Leo's words and react."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS
W = os.path.abspath(sys.argv[1]); VAR = 'site'
FPS, LEAD, TAIL = 30, 0.35, 3.6
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
TAGW = {'deep', 'voice', 'serious', 'warm', 'excited'}
raw = json.load(open(os.path.join(W, 'voice-raw.json')))['original_words']
words = [w for w in raw if norm(w['text']) and norm(w['text']) not in TAGW]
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
    for want in t.split():                    # HeyGen splits hyphenated words ("pre-launch" is "pre" + "launch"): join them back
        w = dict(words[i]); i += 1
        while norm(w['text']) != norm(want) and norm(want).startswith(norm(w['text'])):
            w = dict(text=w['text'] + words[i]['text'], start_time=w['start_time'], end_time=words[i]['end_time']); i += 1
        assert norm(want) == norm(w['text']), (k, want, w['text'])
        ws.append(w)
    nxt = words[i]['start_time'] if i < len(words) else len(x) / sr
    prv = words[i0 - 1]['end_time'] if i0 else 0.0
    P.append(dict(text=t, words=ws, src0=max(prv + 0.05, ws[0]['start_time'] - 0.06) - 0.03, src1=real_end(ws[-1]['end_time'], nxt) + 0.06))
assert i == len(words)
GAP = {1: 0.3, 2: 0.45, 3: 0.4, 4: 0.3, 5: 0.4, 6: 0.4, 7: 0.5, 8: 0.25, 9: 0.5, 10: 0.35, 11: 0.5, 12: 0.5}
voice, cw, t = [], [], LEAD
for k, p in enumerate(P):
    if k: t += 0.2 + GAP.get(k, 0)
    at = t; voice.append(dict(kind='N', k=k, at=round(at, 3), src=round(p['src0'], 3), dur=round(p['src1'] - p['src0'], 3), file='voice-take.wav', tempo=1.0))
    for w, sw in zip(p['words'], p['text'].split()): cw.append(dict(w=sw, a=round(at + w['start_time'] - p['src0'], 3), b=round(at + w['end_time'] - p['src0'], 3), p=k, who='N'))
    t = at + p['src1'] - p['src0']
VOICE_END = t; TOTAL = round(t + TAIL, 2)
def cue(p, word, n=1):
    for w in cw:
        if w['p'] == p and (norm(w['w']) == norm(word) or norm(w['w']).rstrip("'s") == norm(word).rstrip("'s")):
            n -= 1
            if n == 0: return round(w['a'], 3)
    raise KeyError((p, word))
ps = lambda p: [w for w in cw if w['p'] == p][0]['a']
C = dict(JAN=cue(0, 'january'), SEV=cue(0, 'seventy'), SEP=cue(0, 'september'),
         P1=ps(1), MONTH=cue(1, 'month'), THREE=cue(1, 'three'), NINE=cue(1, 'nine'), UNPACK=cue(1, 'unpack'), BEHIND=cue(1, 'behind'), WHOS=cue(1, "who's"), WHYNOW=cue(1, 'why'),
         P2=ps(2), VOLUME=cue(2, "it's", 1), FACE=cue(2, 'face'), TICKET=cue(2, 'ticket'), CONCERT=cue(2, 'concert'), BIG=cue(2, 'big'), POCKET=cue(2, 'pocket'),
         NOTD=cue(2, 'deposits'), REV=cue(2, 'revenue'), PROF=cue(2, 'profits'),
         P3=ps(3), TWENTY4=cue(3, 'twenty'), NINETY9=cue(3, 'ninety'), TWOPT4=cue(3, 'two'), PHONE=cue(3, 'phone'), ONEMSG=cue(3, 'one'), TWENTY4B=cue(3, 'twenty', 2),
         P4=ps(4), TEN=cue(4, 'ten'), SIX60=cue(4, 'six'), SIX8=cue(4, 'six', 2), STAD=cue(4, 'stadiums'), CITY=cue(4, 'city'),
         P5=ps(5), MORE=cue(5, 'more'), DIFF=cue(5, 'differences'), GAPS=cue(5, 'gaps'), FIND=cue(5, 'find'),
         P6=ps(6), BERN=cue(6, 'bernstein'), TRIL=cue(6, 'trillion'), Y2035=cue(6, 'twenty'), FORECAST=cue(6, 'forecast', 2), PROMISE=cue(6, 'promise'),
         P7=ps(7), WHO7=cue(7, "who's"), JD=cue(7, 'jd'), MECH=cue(7, 'mechanical'), TECH=cue(7, 'technology'), BINANCE=cue(7, 'binance'),
         P8=ps(8), MARCH=cue(8, 'march'), AUGUST=cue(8, 'august'), CHEF=cue(8, 'chef'), OCTOBER=cue(8, 'october'), OPENED=cue(8, 'opened'),
         P9=ps(9), PRE=cue(9, 'pre-launch'), MIN=cue(9, 'minimum'), THOUS=cue(9, 'thousand'), EXPECT=cue(9, 'expected'), FIVE=cue(9, 'five'), EARLY=cue(9, 'early-bird'),
         P10=ps(10), PANAMA=cue(10, 'panama'), QUAL=cue(10, 'qualifying'), LAUNCH=cue(10, 'launch'), MIDFEB=cue(10, 'mid'),
         P11=ps(11), BOOM=cue(11, 'booming'), TESTED=cue(11, 'tested'), EARLY11=cue(11, 'early'),
         CTA=ps(12), TAKE=cue(12, 'take'), TAP=cue(12, 'tap'), JOIN=cue(12, 'join'), REG=cue(12, 'register'), FUND=cue(12, 'fund'), CLAIM=cue(12, 'claim'),
         VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
clips = json.load(open(os.path.join(W, 'clips.json')))
# Papi's reactions: clip, the moment he comes in, the latest he leaves (his clip's own length at most)
SIL = [('mindblown', C['SEV'] - 0.1, C['P1'] + 3.2), ('filter', C['POCKET'] - 1.2, C['P3'] - 0.5), ('execute', C['TWENTY4'] - 0.2, C['PHONE'] - 0.2),
       ('visor', C['CITY'] - 3.0, C['P5'] - 0.3), ('find', C['GAPS'] - 0.6, C['P6'] - 0.4), ('mindblown', C['TRIL'] - 0.3, C['P7'] - 0.45),
       ('nod', C['MECH'] - 0.3, C['P8'] - 0.4), ('chef', C['CHEF'] - 0.4, C['OCTOBER'] - 0.2), ('dance', C['OPENED'] - 0.3, C['P9'] + 0.4),
       ('watch', C['EXPECT'] - 0.4, C['P10'] - 0.4), ('shades', C['PANAMA'] - 0.5, C['P11'] - 0.3), ('leftpoint', C['JOIN'] - 0.3, TOTAL)]
# version 2 (MTG, 19 Dec 2026: "he must be pointing with his left hand towards and closer to the CTA button ... he must play a huge role whenever he
# shows up"): a gaze over a huge crowd for "from a few packed stadiums, to a whole city" (was a wiggle), a chef tasting for "like a chef tasting the dish"
# (was popcorn), and his left hand on the gold button from the moment it appears to the last frame (was a point up and away, then a goodbye wave).
papi = []
for n, a, b in SIL:
    papi.append(dict(name=n, at=round(a, 3), out=round(b if n in ('bye', 'leftpoint') else min(b, a + clips[n]['len'] - 0.05), 3), len=clips[n]['len'], talk=False))
# captions: phrases of up to 24 characters, cut at punctuation; money as it is written
PHRASE = [(('twenty', 'seven', 'billion', 'dollars'), '$27 billion'), (('seventy', 'nine', 'and', 'a', 'half', 'billion'), '$79.5 billion'),
          (('twenty', 'four', 'times'), '24 times'), (('ninety', 'nine', 'million'), '99 million'), (('two', 'point', 'four', 'billion'), '2.4 billion'),
          (('to', 'twenty', 'four'), 'to 24'), (('ten', 'times'), '10 times'), (('six', 'hundred', 'and', 'sixty', 'thousand'), '660,000'),
          (('six', 'point', 'eight', 'million'), '6.8 million'), (('ten', 'trillion', 'dollars'), '$10 trillion'), (('twenty', 'thirty', 'five'), '2035'),
          (('one', 'thousand', 'dollars'), '$1,000'), (('five', 'and', 'ten', 'thousand'), '$5,000 and $10,000'), (('one', 'message'), '1 message')]
KEY = {'volume', 'growth', 'gaps', 'parity', 'founder', 'pre-launch', 'early-bird', 'forecast', 'concert', 'pocket', 'stadiums', 'city', 'chef',
       'panama', 'gold', 'join', 'booming', 'tested', 'early', 'start', 'minimum'}
toks, j = [], 0
while j < len(cw):
    w = cw[j]; hit = None
    for seq, rep in PHRASE:
        n = len(seq)
        if tuple(norm(z['w']).replace("'", '') for z in cw[j:j + n]) == seq: hit = (n, rep); break
    if hit:
        n, rep = hit; tail = re.sub(r'^[^,.?!:]*', '', cw[j + n - 1]['w'])
        toks.append(dict(w=rep + tail, a=w['a'], b=cw[j + n - 1]['b'], p=w['p'])); j += n; continue
    base = re.sub(r'[,.?!:]+$', '', w['w']); toks.append(dict(w={'jd': 'JD'}.get(norm(base), base) + w['w'][len(base):], a=w['a'], b=w['b'], p=w['p'])); j += 1
def kflag(z): return int(norm(z['w']) in KEY or '$' in z['w'] or any(c.isdigit() for c in z['w']))
def L(ws): return len(' '.join(y['w'] for y in ws))
caps = []
for pk in range(len(PARAS)):
    g = [z for z in toks if z['p'] == pk]; sents, cur = [], []
    for z in g:
        cur.append(z)
        if z['w'][-1] in '.?!:': sents.append(cur); cur = []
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
open(os.path.join(HERE, 'stage', 'timeline-site.js'), 'w').write('window.TLS=window.TLS||{};window.TLS["site"]=' + json.dumps(out) + ';\n')
json.dump(dict(voice=voice, C=C, T=TOTAL, papi=papi), open(os.path.join(W, 'timeline-site.json'), 'w'), indent=1)
print('site total', TOTAL, 's; captions', len(caps), '; papi', len(papi))
