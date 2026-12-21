"""Parity explainer 4 (the compensation plan): the timeline. python3 gen_tl.py WORK VARIANT   (mtg | neutral | site)
-> stage/timeline-VARIANT.js and WORK/timeline-VARIANT.json.

WORK: voice-raw.json and voice-take.wav (Leo, one request with all three calls to action), voice-raw2.json and voice-take2.wav (version 2: the
leadership chapter, a second Leo request), clips.json (the length of each of Papi's clips).
Every word in full: each paragraph ends where the take really falls silent (80 ms under -50 dB). Papi never speaks: he reacts on Leo's words.
No em or en dashes."""
import json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import PARAS, CTA, BODY, SEQ, LEAD as LEADP
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2]
FPS, LEAD, TAIL = 30, 0.35, 3.8
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
TAGW = {'deep', 'voice', 'serious', 'warm', 'excited'}
TAKES = {1: ('voice-raw.json', 'voice-take.wav', PARAS), 2: ('voice-raw2.json', 'voice-take2.wav', LEADP)}
def load(take):
    rj, wav, paras = TAKES[take]
    raw = [w for w in json.load(open(os.path.join(W, rj)))['original_words'] if norm(w['text'])]
    words, r = [], 0                         # the delivery tags ([deep voice] ...) are timed like words: drop them where they are, at each
    for tag, t in paras:                     # paragraph's start, never a real word ("three levels deep")
        for tw in tag.split():
            assert norm(raw[r]['text']) == norm(tw), (tag, raw[r]['text']); r += 1
        n = len(t.split()); words += raw[r:r + n]; r += n
    x, sr = sf.read(os.path.join(W, wav)); x = x.mean(1) if x.ndim > 1 else x
    h = int(sr * 0.01); m = len(x) // h; env = 20 * np.log10(np.sqrt((x[:m * h].reshape(m, -1) ** 2).mean(1)) + 1e-9)
    def real_end(e, nxt):
        a, b = int(e * 100), int((nxt - 0.05) * 100)
        for i in range(a, max(a, b - 8)):
            if (env[i:i + 8] < -50).all(): return max(e, i / 100)
        return max(e, b / 100)
    P, i = [], 0
    for k, (tag, t) in enumerate(paras):
        ws, i0 = [], i
        for want in t.split():
            w = dict(words[i]); i += 1
            while norm(w['text']) != norm(want) and norm(want).startswith(norm(w['text'])):
                w = dict(text=w['text'] + words[i]['text'], start_time=w['start_time'], end_time=words[i]['end_time']); i += 1
            assert norm(want) == norm(w['text']), (take, k, want, w['text'])
            ws.append(w)
        nxt = words[i]['start_time'] if i < len(words) else len(x) / sr
        prv = words[i0 - 1]['end_time'] if i0 else 0.0
        P.append(dict(text=t, words=ws, file=wav, src0=max(prv + 0.05, ws[0]['start_time'] - 0.06) - 0.03, src1=real_end(ws[-1]['end_time'], nxt) + 0.06))
    assert i == len(words)
    return P
PT = {k: load(k) for k in TAKES}
ORDER = SEQ + [(1, CTA[VAR])]                    # the body (version 1 with the leadership chapter after the proverb), then this cut's call to action
IX = {key: n for n, key in enumerate(ORDER)}
GAP = {1: .3, 2: .4, 3: .45, 4: .3, 5: .4, 6: .45, 7: .4, 8: .45, 9: .45, 10: .5, 11: .45, 12: .4, 13: .45,
       14: .75, 15: .45, 16: .45, 17: .4, 18: .45, 19: .5, 20: .5, 21: .45, 22: .6, 23: .5, 24: .5, 25: .55, 26: .5,
       27: .55, 28: .8, 29: .7}
# version 3 (MTG, 19 Dec 2026: "I want to see him sleeping in his little bed and jump off the bed and goes to work ... he must flip ... The clock is
# ringing. And then he goes to work on his computer because he can't sleep"): his bed clip's eyes open at 2.42 s (frame 58), a quarter second after
# "can"; the clip runs 6.54 s; then 3.3 s at his laptop before the call to action.
BED_EYES, BED_LEN, BED_TAIL, LAPTOP_SEC = 2.42, 6.54, 0.15 - 2.42 + 6.54, 3.3
NIGHT = {}
voice, cw, t = [], [], LEAD
for n, (tk, k) in enumerate(ORDER):
    p = PT[tk][k]
    if n: t += 0.2 + GAP.get(n, 0)
    if (tk, k) == (1, CTA[VAR]): t = max(t, NIGHT['can'] + BED_TAIL + LAPTOP_SEC)   # the night plays out before the call to action
    at = t; voice.append(dict(kind='N', k=n, at=round(at, 3), src=round(p['src0'], 3), dur=round(p['src1'] - p['src0'], 3), file=p['file'], tempo=1.0))
    for w, sw in zip(p['words'], p['text'].split()): cw.append(dict(w=sw, a=round(at + w['start_time'] - p['src0'], 3), b=round(at + w['end_time'] - p['src0'], 3), p=n, who='N'))
    if (tk, k) == (1, 15): NIGHT['can'] = [w['a'] for w in cw if w['p'] == n and norm(w['w']) == 'can'][0]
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
         VOICE_END=round(VOICE_END, 3), TOTAL=TOTAL)
H, S_, NC = IX[(1, 14)], IX[(1, 15)], IX[(1, CTA[VAR])]
L = lambda k: IX[(2, k)]
C.update(P14=ps(H), PROMISE=cue(H, 'promise'), PACE=cue(H, 'pace'), VARIES=cue(H, 'varies'), WHYB=cue(H, 'why'), BUILD14=cue(H, 'build'),
         P15=ps(S_), SLEEP=cue(S_, 'sleep'), IFCAN=cue(S_, 'if'), CAN=cue(S_, 'can'),
         CTA=ps(NC), START16=cue(NC, 'starts'), THEN16=cue(NC, 'then'), SAME16=cue(NC, 'same'))
for k in range(len(LEADP)): C[f'LP{k}'] = ps(L(k))
# version 2: the leadership chapter
C.update(LEADQ=cue(L(0), 'lead'), TITLE=cue(L(0), 'title'), SPEECH=cue(L(0), 'speech'), SMALLT=cue(L(0), 'small'), EVERYD=cue(L(0), 'every'),
         SHOW=cue(L(1), 'show'), ZOOM=cue(L(1), 'zoom'), PRES=cue(L(1), 'presentations'), ALONE1=cue(L(1), 'alone'), INVITE=cue(L(1), 'invite'),
         EVERYT=cue(L(1), 'every'),
         LIVEEV=cue(L(2), 'live'), ALONE2=cue(L(2), 'alone'), GOWITH=cue(L(2), 'go', 2), SIT=cue(L(2), 'sit'), LEARNT=cue(L(2), 'learn'),
         GROW=cue(L(2), 'grow'),
         SUPPORT=cue(L(3), 'support'), TRAIN=cue(L(3), 'trainings'), ALWAYS=cue(L(3), 'always'), ONTIME=cue(L(3), 'time'),
         EXAMPLE2=cue(L(4), 'example'), EXPECT=cue(L(4), 'expect'), YOURSELF=cue(L(4), 'yourself'), SAY=cue(L(4), 'say'),
         THEYLL=cue(L(4), "they'll"), DOLAST=cue(L(4), 'do', 5), THEYW=cue(L(4), 'they'),
         TIKTOK=cue(L(5), 'tiktok'), GOLIVE=cue(L(5), 'live'), EXPLAIN=cue(L(5), 'explain'), HOWW=cue(L(5), 'how'), TEACHM=cue(L(5), 'teach'),
         JOINY=cue(L(6), 'join'), WONT=cue(L(6), "won't"), NOTHING=cue(L(6), 'nothing'), SOMETH=cue(L(6), 'something'), BUILDW=cue(L(6), 'build'),
         SOME3=cue(L(6), 'some', 3), SOME4=cue(L(6), 'some', 4), SOME5=cue(L(6), 'some', 5),
         ONES=cue(L(7), 'ones'), TENSP=cue(L(7), 'ten'), STRONG=cue(L(7), 'strong'), PARTN=cue(L(7), 'partners'), BIGD=cue(L(7), 'big'),
         DREAMS=cue(L(7), 'dreams'),
         SICK=cue(L(8), 'sick'), SICK2=cue(L(8), 'sick', 2), HUNGRY=cue(L(8), 'hungry'), READY=cue(L(8), 'ready'), STORY=cue(L(8), 'story'),
         SALARY=cue(L(9), 'salary'), MONTHW=cue(L(9), 'month'), DOES=cue(L(9), 'does'), CHILDREN=cue(L(9), 'children'), PARENTS=cue(L(9), 'parents'),
         GIVE=cue(L(9), 'give'), LOOK=cue(L(9), 'look'),
         CARRIED=cue(L(10), 'carried'), DREAM=cue(L(10), 'dream'), TENY=cue(L(10), 'ten'), TWENTY=cue(L(10), 'twenty'), STILL=cue(L(10), 'still'),
         VEHICLE=cue(L(10), 'vehicle'),
         HUNDREDP=cue(L(11), 'hundred'), NEEDTEN=cue(L(11), 'ten'), RUNNING=cue(L(11), 'running'), SIDEW=cue(L(11), 'side'), EACHL=cue(L(11), 'each'),
         TEACHL=cue(L(11), 'teaching'), SAMEL=cue(L(11), 'same'),
         WAITING=cue(L(12), 'waiting'), HERE=cue(L(12), 'here'), TAKES=cue(L(12), 'takes'), UPTO=cue(L(12), 'up'), YOURTEN=cue(L(12), 'ten'))
C['ACT'] = cue(NC, {'mtg': 'go', 'neutral': 'ask', 'site': 'tap'}[VAR])
if VAR == 'mtg': C.update(URL=cue(NC, 'mtg'), CLAIM=cue(NC, 'claim'))
if VAR == 'neutral': C.update(PERSON=cue(NC, 'person'), HELP=cue(NC, 'help'))
if VAR == 'site': C.update(JOIN=cue(NC, 'join'), REG=cue(NC, 'register'), FUND=cue(NC, 'fund'))
C['BTN'] = round({'mtg': C.get('URL', 0) - 0.2, 'neutral': C['ACT'] - 0.15, 'site': C.get('JOIN', 0) - 0.25}[VAR], 3)   # when the gold button appears (stage.js END[3])
# the honest line under the math stays from the example to the end of the honest paragraph
clips = json.load(open(os.path.join(W, 'clips.json')))
# Papi's reactions: clip, the moment he comes in, the latest he leaves (his clip's own length at most)
# Papi's reactions, each on the very words it answers (MTG, 19 Dec 2026: "everything that Papi does congruent with the script ... exactly when he
# says it ... let him dance when something ... is actually making him dance"): clip, in, latest out, and (optional) the longest he stays.
SIL = [('mindblown', C['K1110'] - 0.25, C['P2'] - 0.4), ('build', C['BUILD'] - 0.4, C['P3'] - 0.45), ('nod', C['QUAL'] - 0.3, C['P5'] - 0.45),
       ('find', C['PNUM'] - 0.5, C['P6'] - 0.45), ('execute', C['NINETY'] - 0.2, C['P7'] - 0.45), ('wave', C['STRANGE'] - 0.4, C['FOURH'] - 0.3, 2.3),
       ('calc', C['HUNDK'] - 0.6, C['P10'] - 0.4), ('mindblown', C['BIGGEST'] - 0.3, C['P11'] - 0.45), ('dance', C['JUSTTEN'] - 0.4, C['P12'] - 0.35),
       ('teach', C['TEACHT'] - 0.5, C['P13'] - 0.4),
       ('lapels', C['LEADQ'] - 0.35, C['LP1'] - 0.4), ('zoomcall', C['ZOOM'] - 0.4, C['LP2'] - 0.4), ('beckon', C['GOWITH'] - 0.35, C['LP3'] - 0.4),
       ('watch', C['ALWAYS'] - 0.25, C['LP4'] - 0.4), ('example', C['EXAMPLE2'] - 0.45, C['LP5'] - 0.4), ('golive', C['GOLIVE'] - 0.4, C['LP6'] - 0.4),
       ('shrug', C['WONT'] - 0.35, C['SOME5'] - 0.3), ('nod', C['BUILDW'] - 0.35, C['LP7'] - 0.4), ('flex', C['STRONG'] - 0.4, C['LP8'] - 0.4),
       ('heart', C['SICK'] - 0.3, C['LP9'] - 0.35, 5.6), ('run', C['RUNNING'] - 0.4, C['LP12'] - 0.4), ('pointup', C['HERE'] - 0.35, C['P14'] - 0.4),
       ('build', C['WHYB'] - 1.0, C['P15'] - 0.45), ('bed', C['P15'] - 0.25, C['CAN'] + BED_TAIL - 0.05, 30),
       ('laptop', C['CAN'] + BED_TAIL - 0.05, C['CTA'] - 0.15, 30),
       ('leftpoint', C['BTN'] - 0.1, TOTAL, 300)]   # his LEFT hand points at the gold button from the moment it appears to the last frame
C.update(ALARM=round(C['CAN'] + 0.15, 3), LAPTOP=round(C['CAN'] + BED_TAIL - 0.05, 3))
SKIPS = {'bed': round(BED_EYES - (C['ALARM'] - (C['P15'] - 0.25)), 3), 'laptop': 0.3, 'leftpoint': 0.4}
papi = []
for n, a, b, *mx in SIL:
    if mx: o = min(b, a + mx[0])
    elif n == 'bye': o = b
    else: o = min(b, a + clips[n]['len'] - 0.05)
    papi.append(dict(name=n, at=round(a, 3), out=round(o, 3), len=clips[n]['len'], talk=False, **({'skip': SKIPS[n]} if n in SKIPS else {})))
# captions: phrases of up to 24 characters, cut at punctuation; money and counts as they are written
PHRASE = [(('one', 'thousand', 'one', 'hundred', 'and', 'ten'), '1,110'), (('two', 'thousand', 'four', 'hundred', 'and', 'ninety', 'dollars'), '$2,490'),
          (('one', 'thousand', 'times', 'one', 'hundred'), '1,000 × $100'), (('one', 'hundred', 'times', 'one', 'hundred'), '100 × $100'),
          (('ten', 'times', 'one', 'hundred'), '10 × $100'), (('one', 'hundred', 'thousand'), '$100,000'), (('ten', 'thousand'), '$10,000'),
          (('one', 'thousand', 'dollars'), '$1,000'), (('one', 'hundred', 'dollars'), '$100'), (('ninety', 'dollars'), '$90'),
          (('four', 'hundred', 'dollars'), '$400'), (('two', 'thousand', 'dollars'), '$2,000'), (('nine', 'percent'), '9%'), (('four', 'percent'), '4%'),
          (('two', 'percent'), '2%'), (('one', 'thousand', 'people'), '1,000 people'), (('one', 'hundred', 'people'), '100 people'),
          (('ten', 'people'), '10 people'), (('ninety', 'plus', 'four', 'hundred', 'plus', 'two', 'thousand'), '$90 + $400 + $2,000'),
          (('level', 'one'), 'Level 1'), (('level', 'two'), 'Level 2'), (('level', 'three'), 'Level 3'), (('teach', 'ten'), 'teach 10'),
          (('teaches', 'ten'), 'teaches 10'), (('your', 'ten'), 'your 10'), (('their', 'ten'), 'their 10'), (('need', 'ten'), 'need 10'),
          (('ten', 'strong', 'partners'), '10 strong partners'), (('ten', 'twenty', 'years'), '10, 20 years'), (('a', 'hundred', 'people'), '100 people'), (('just', 'ten'), 'just 10'), (('mtg', 'tribe', 'dot', 'com', 'slash', 'parity'), 'mtgtribe.com/parity')]
KEY = {'builders', 'bigger', 'picture', 'optional', 'daily', 'deposits', 'never', 'qualify', 'example', 'candle', 'brighter', 'strangers', 'smallest',
       'biggest', 'people', 'teaching', 'teach', 'together', 'promise', 'build', 'sleep', 'today', 'join', 'ten', 'recruiting',
       'lead', 'show', 'zoom', 'invite', 'alone', 'team', 'time', 'example', 'do', 'tiktok', 'live', 'strong', 'dreams', 'hungry', 'family',
       'salary', 'month', 'children', 'parents', 'dream', 'vehicle', 'partners', 'running', 'here'}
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
for pk in range(len(ORDER)):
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
