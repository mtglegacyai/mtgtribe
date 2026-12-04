# Video 3, "Picture A Pizza Shop" (MTG, 4 Dec 2026; presenter MTG since the same evening): his word timings -> stage/timeline.js and mixcues.json.
# One single HeyGen take (precision lip sync patched onto the sharp take): no splices, no held frames.
# words.json is HeyGen's word list shifted onto the audio with Whisper (fixwords.py): the TTS stamps run up to 0.3 s early.
import json, os, sys
W = os.path.dirname(os.path.abspath(__file__))
words = json.load(open(os.path.join(W, 'words.json')))
OFF = float(os.environ.get('VO_OFF', '0.023'))   # HeyGen places the voice 23 ms in; vo.wav carries the same pad
words = [[w[0], w[1] + OFF, w[2] + OFF] for w in words]
AVN = int(sys.argv[1]) if len(sys.argv) > 1 else 1100
def at(i): return words[i][1]
def end(i): return words[i][2]
assert len(words) == 127 and words[0][0] == 'Picture' and words[118][0] == 'MTG' and words[123][0] == 'mint' and words[124][0] == 'See', 'word list changed'
KEY = {'mint', 'pizza', 'pizzas', 'slice', 'pot', 'treats', 'stocks', 'gold', 'silver', 'cash', 'wallets', 'claim', 'bigger', 'busy',
       'quiet', 'fast', 'smaller', 'fuller', 'clever', 'sold', 'round'}
EM = {3: '🏪', 13: '🍕', 24: '🍲', 29: '💡', 33: '🎁', 35: '📈', 39: '💵', 54: '👛', 58: '✔️', 65: '🍕', 71: '🍕', 85: '🔥', 91: '🌙',
      100: '🔄', 110: '🍲', 115: '🎬'}
# caption groups by word index (short, 2 to 4 words); the address is spelled by the pill and "See you there" by the end card
groups = [(0, 3), (4, 6), (7, 8), (9, 11), (12, 13), (14, 16), (17, 19), (20, 22), (23, 24), (25, 27), (28, 29), (30, 33), (34, 35),
          (36, 39), (40, 42), (43, 45), (46, 47), (48, 49), (50, 51), (52, 54), (55, 58), (59, 61), (62, 65), (66, 67), (68, 71),
          (72, 75), (76, 78), (79, 80), (81, 82), (83, 85), (86, 89), (90, 91), (92, 94), (95, 96), (97, 100), (101, 104), (105, 106),
          (107, 110), (111, 114), (115, 117)]
caps = []
for gi, (a, b) in enumerate(groups):
    nxt = words[groups[gi + 1][0]][1] if gi + 1 < len(groups) else end(b) + 0.6
    t1 = min(nxt, end(b) + 0.7)
    ws = []
    for i in range(a, b + 1):
        raw = words[i][0]; key = raw.lower().strip(".,?!:'")
        ws.append(dict(w=raw.strip('.,?!:'), a=words[i][1], b=words[i][2], k=key in KEY, em=EM.get(i, '') if i == b else ''))
    caps.append(dict(t0=words[a][1] - 0.05, t1=t1, w=ws))
END_VO = words[-1][2]
iSee = 124
C = dict(
    hookOut=at(4) - 0.3,
    # A: every MINT trade is like a pizza sold
    sA0=at(4) - 0.1, trade=at(7), eq=at(10), pz=at(12), sold=at(13), sA1=at(14) - 0.15,
    # B: a slice of every sale goes into a shared pot; now here's the clever part
    sB0=at(14) - 0.1, slice=at(16), every=at(18), shared=at(23), pot=at(24), clever=at(28), sB1=at(30) - 0.15,
    # D: the pot buys treats
    sD0=at(30) - 0.1, buys=at(32), tr=[at(34), at(36), at(37), at(39)], sD1=at(40) - 0.15,
    # E: shared out to everyone holding MINT, straight into their wallets, nothing to claim
    sE0=at(40) - 0.1, out=at(44), holders=at(47), mintTag=at(49), drop=at(50), own=at(53), claim=at(56), sE1=at(59) - 0.15,
    # F: hold a little, get a little slice; hold more, get a bigger slice
    sF0=at(59) - 0.1, p1=at(59), w1=at(65), p2=at(66), w2=at(70), sF1=at(72) - 0.15,
    # G: busy night, quiet night
    sG0=at(72) - 0.1, busy=at(74), lots=at(77), fills=at(83), quiet=at(88), smaller=at(91), sG1=at(92) - 0.15,
    # H: the slices change from round to round
    sH0=at(92) - 0.1, chg=at(96), r=[at(97) - 0.05, at(98), at(100)], sH1=at(101) - 0.15,
    # I: the more MINT is traded, the fuller the pot
    sI0=at(101) - 0.1, more=at(103), traded=at(106), fuller=at(108), ipot=at(110), sI1=at(111) - 0.15,
    # call to action, end
    cta=at(111) - 0.1, spell=[at(118), at(118) + 0.42, at(120), at(122)], spellEnd=end(123) + 0.25,
    end=at(iSee) - 0.12, tap=end(123) + 0.02)
C['bursts'] = [C['claim'], C['fuller']]
# the pill flies up through the caption band at the call to action: the caption before it ends as it starts, the next waits until it has passed
for c in caps:
    if c['t0'] < C['cta'] < c['t1']: c['t1'] = C['cta']
    elif C['cta'] <= c['t0'] < C['cta'] + 0.35: c['t0'] = C['cta'] + 0.35
T = round(END_VO + 2.6, 3)
def st(t0, t1, small, big): return dict(t0=t0, t1=t1, html=(f'<div class="sm">{small}</div>' if small else '') + f'<div class="bg">{big}</div>')
titles = [
    st(C['sA0'], C['sA1'], 'Every MINT trade', 'Is A Pizza <span class="gold">Sold</span><span class="e">🍕</span>'),
    st(C['sB0'], at(25) - 0.15, 'A slice of every sale', 'Into A <span class="gold">Shared Pot</span><span class="e">🍲</span>'),
    st(at(25) - 0.1, C['sB1'], 'Now', 'The <span class="gold">Clever</span> Part<span class="e">💡</span>'),
    st(C['sD0'], C['sD1'], 'The pot buys', '<span class="gold">Treats</span><span class="e">🎁</span>'),
    st(C['sE0'], C['sE1'], 'Shared out to every holder', 'Into <span class="gold">Wallets</span><span class="e">👛</span>'),
    st(C['sF0'], C['sF1'], 'Your slice follows your hold', 'Hold More, <span class="gold">Bigger Slice</span>'),
    st(C['sG0'], at(86) - 0.15, 'On a busy night', 'The Pot <span class="gold">Fills Fast</span><span class="e">🔥</span>'),
    st(at(86) - 0.1, C['sG1'], 'On a quiet night', 'A <span class="gold">Smaller</span> Pot<span class="e">🌙</span>'),
    st(C['sH0'], C['sH1'], 'That is why the slices change', 'Round To <span class="gold">Round</span><span class="e">🔄</span>'),
    st(C['sI0'], C['sI1'], 'More MINT traded', 'A <span class="gold">Fuller Pot</span><span class="e">🍲</span>'),
    st(C['cta'], C['end'] - 0.05, 'Every step by step video', 'Free, Right Here<span class="e">👇</span>'),
]
# a zoom punch on every scene change and on every cut in edl.json (the re-cut take jumps there), alternating 1.0 / 1.05;
# a scene change within 0.1 s of a cut takes the cut's exact frame
EDL = json.load(open(os.path.join(W, 'edl.json'))); cuts = [round(r[0] * EDL['fps']) / EDL['fps'] for r in EDL['rows'][1:]]   # on the frame
pts = sorted(cuts + [t for t in (C['sA0'], C['sB0'], C['sD0'], C['sE0'], C['sF0'], C['sG0'], C['sH0'], C['sI0'], C['cta'])
                     if all(abs(t - c) > 0.1 for c in cuts)])
punch = [[0, 1.0]] + [[round(t, 3), 1.05 if k % 2 == 0 else 1.0] for k, t in enumerate(pts)]
TLd = dict(fps=25, T=T, avN=AVN, cue=C, caps=caps, titles=titles, punch=punch)
open(os.path.join(W, 'stage', 'timeline.js'), 'w').write('window.TL=' + json.dumps(TLd, ensure_ascii=False) + ';')
# the slices that drop into the pot in scene B (the stage uses the same times)
SL = [C['slice'] + 0.35 + 0.5 * k for k in range(40) if C['slice'] + 0.35 + 0.5 * k < C['sB1'] - 0.3]
sfx = dict(whoosh=[C['sA0'], C['sB0'], C['sD0'], C['sE0'], C['sF0'], C['sG0'], C['sH0'], C['sI0'], C['cta'], C['end'], C['pz'], C['drop']],
           pop=[C['trade'], C['eq'], C['sold'], C['shared'], C['clever']] + C['tr'] + [C['holders'], C['claim'], C['p1'], C['w1'], C['p2'], C['w2'],
                C['busy'], C['quiet'], C['smaller']] + C['r'] + [C['fuller']],
           tick=SL[:7] + [C['drop'] + 0.35 + 0.22 * k for k in range(4)] + [C['fills'] + 0.2 * k for k in range(3)],
           click=[C['tap']])
def clear(t):   # no sound on the first 150 ms of a key word (sounds on the address hid its consonants in video 1)
    for w in words:
        if w[1] - 0.12 <= t <= w[1] + 0.15 and w[0].strip(".,?!:").lower() in ('mint', 'mtg', 'tribe', 'dot', 'com', 'slash', 'pizza', 'pot'): return False
    return True
sfx = {k: [t for t in v if clear(t)] for k, v in sfx.items()}
json.dump(dict(T=T, end_vo=END_VO, sfx=sfx, spell=C['spell']), open(os.path.join(W, 'mixcues.json'), 'w'), indent=1)
print('T', T, 'caps', len(caps), 'end_vo', round(END_VO, 2), {k: len(v) for k, v in sfx.items()})
