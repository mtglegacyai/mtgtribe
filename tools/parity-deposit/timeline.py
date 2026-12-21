"""Timeline of MTG's Parity deposit tutorial (from tools/parity-2fa/timeline.py): every paragraph and every word with its time.

  python3 timeline.py real OUT.json NEW_VOICE.json

Two takes of MTG Master Voice V3: the new lines (NEW_VOICE.json: {'words': [[word, start, end], ...]}, HeyGen's timestamps, one
request) and the banked lines of the proof of payment take (their words and take times from tools/parity-proof/stage/data.js).
Each paragraph keeps its own take's pace and breathing; between two paragraphs of the same take the take's own pause stays, between
takes the pause is GAP, and a paragraph that needs time for the screen gets HOLD after it."""
import json, os, re, sys
from script import PARAS, TAKE, NEW, spoken

HERE = os.path.dirname(os.path.abspath(__file__))
LEAD = 0.9          # seconds of picture before the first word (the proof video's own)
TAIL = 3.6          # the end card holds after the last word
GAP = 0.62          # pause between two paragraphs from different takes (V3's own pause is about 0.56 to 0.66 s)
HOLD = {'welcome': .2, 'careful': .4, 'outline': .3, 'pause': .5, 'funds': .9, 'review': .4, 'coin': .8, 'rule': .3, 'gas': .5, 'open': .9,
        'intend': 1.0, 'qr': .7, 'check': .5, 'binance': .9, 'paste': .7, 'network': .8, 'fee': .6, 'web3': .4, 'withdraw': .9, 'confirm': 1.0,
        'wait': .5, 'txid': .4, 'find': .1, 'safe': .5, 'form': .8, 'submit': .8, 'pending': .4, 'habits': .5, 'credited': 1.0, 'next': .3,
        'cutoff': .5, 'more': .6, 'recap': .4}
# the banked paragraphs keep the proof video's pauses after them (its HOLD), so the ending plays exactly as it does there
PROOF_HOLD = {'hi': 0, 'cta': .5, 'share': .2, 'teach': .2, 'pays': .3, 'nfa': .2}


def proof_tl():
    s = open(os.path.join(HERE, '..', 'parity-proof', 'stage', 'data.js')).read()
    return json.loads(re.search(r'window\.TL=(\{.*?\});\n', s).group(1))


def words_of(text):
    return spoken(text).split()


def real(new_json):
    norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
    NW = json.load(open(new_json))['words']; i = 0; src = {}
    for pid, text in NEW:
        n = len(words_of(text)); seg = NW[i:i + n]; i += n
        assert [norm(x) for x in words_of(text)] == [norm(x[0]) for x in seg], pid
        src[pid] = [(a, b) for _, a, b in seg]
    assert i == len(NW), (i, len(NW))
    # the new minimums (21 Dec 2026): the 'more' take, more_voice.json beside NEW_VOICE.json
    MW = json.load(open(os.path.join(os.path.dirname(os.path.abspath(new_json)), 'more_voice.json')))['words']; j = 0
    for pid, text in PARAS:
        if TAKE[pid] != 'more': continue
        n = len(words_of(text)); seg = MW[j:j + n]; j += n
        assert [norm(x) for x in words_of(text)] == [norm(x[0]) for x in seg], pid
        src[pid] = [(a, b) for _, a, b in seg]
    assert j == len(MW), (j, len(MW))
    P = {p['id']: p for p in proof_tl()['paras']}
    for pid, text in PARAS:
        if TAKE[pid] == 'proof':
            assert [norm(x) for x in words_of(text)] == [norm(w['w']) for w in P[pid]['words']], pid
            src[pid] = [tuple(w['src']) for w in P[pid]['words']]
    order = {'new': [k for k, _ in NEW], 'proof': [p['id'] for p in proof_tl()['paras']], 'more': [k for k, _ in PARAS if TAKE[k] == 'more']}
    out, prev = [], None
    for pid, text in PARAS:
        s = src[pid]
        if prev is None:
            t0 = LEAD + s[0][0]
        else:
            take, ptake = TAKE[pid], TAKE[prev['id']]
            seq = order[take]
            if take == ptake and seq.index(pid) == seq.index(prev['id']) + 1:
                gap = s[0][0] - src[prev['id']][-1][1]          # the take's own pause
            else:
                gap = GAP
            t0 = prev['t1'] + gap + HOLD.get(prev['id'], PROOF_HOLD.get(prev['id'], 0))
        shift = t0 - s[0][0]
        ws = [{'w': w, 't0': round(a + shift, 3), 't1': round(b + shift, 3), 'src': [a, b]} for w, (a, b) in zip(words_of(text), s)]
        p = {'id': pid, 'take': TAKE[pid], 'text': text, 't0': ws[0]['t0'], 't1': ws[-1]['t1'], 'words': ws, 'shift': round(shift, 4)}
        out.append(p); prev = p
    return out


if __name__ == '__main__':
    mode, dst = sys.argv[1], sys.argv[2]
    paras = real(sys.argv[3])
    total = round(paras[-1]['t1'] + TAIL, 3)
    json.dump({'mode': mode, 'lead': LEAD, 'tail': TAIL, 'total': total, 'paras': paras}, open(dst, 'w'), indent=1)
    print(mode, 'total', total, 's =', f'{int(total // 60)}:{total % 60:04.1f}')
    for p in paras:
        print(f"  {p['id']:9s} {p['take']:5s} {p['t0']:7.2f} {p['t1']:7.2f}")
