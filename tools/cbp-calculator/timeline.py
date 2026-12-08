"""Timeline of the ClickBaitPays calculator tutorial (copied from tools/cbp-tour; HOLD set for this script; words are the SPOKEN words, script.tokens): every paragraph and every word with its time in the finished video.

  python3 timeline.py est  OUT.json                 estimated from MTG Master Voice V3's measured pace (no voice yet)
  python3 timeline.py real OUT.json VOICE.json      from HeyGen's word timestamps of the real take (create_speech, V3)

The voice is placed as one take, cut only at the quietest point between two paragraphs, where a paragraph needs a longer pause
for the screen (HOLD). Measured V3 pace (MoveMint Part 1, 29 Nov 2026): about 0.07 s + 0.03 s per letter a word, a comma about
0.3 s, a full stop about 0.5 s, about 0.7 s between paragraphs."""
import json, re, sys
from script import PARAS, spoken

LEAD = 0.9          # seconds of picture before the first word
TAIL = 3.6          # the end card holds after the last word (MTG: about 3.4 s)
GAP = 0.7           # pause between two paragraphs in a V3 take
HOLD = {'find': 1.0, 'here': .4, 'lvl': .5, 'first': .5, 'count': .5, 'date': .4, 'reset': .4, 'res': .3, 'pay': .3, 'clicks': .3, 'day': .3,
        'total': .3, 'when': .4, 'net': .3, 'line': .5, 'dyk1': .6, 'levels': .7, 'l1': .8, 'l2': .8, 'l3': .8, 'l4': .8, 'l5': .8, 'l6': .8,
        'l7': .6, 'dyk2': .4, 'honest': .6, 'stag': .5, 's1': .5, 's2': .5, 's3': .5, 'sres': .4, 'sall': .5, 'sbest': .4, 'good': .3, 'tips': .3,
        'all': .3, 'streams': .4, 'copy': .3, 'join': .8, 'recap': .4, 'next': .5, 'save': .2, 'teach': .2, 'pays': .3, 'quote': .4, 'nfa': .2,
        'thanks': .3, 'best': .3, 'welcome': .1, 'what': .2, 'outline': .2, 'pause': .2, 'map': .4}


def words_of(text):
    return spoken(text).split()


def est():
    out, t = [], LEAD
    for pid, text in PARAS:
        ws = []
        for w in words_of(text):
            core = re.sub(r'[^\w\']', '', w)
            d = 0.07 + 0.03 * len(core)
            ws.append({'w': w, 't0': round(t, 3), 't1': round(t + d, 3)})
            t += d + 0.05
            if w.endswith((',', ':')):
                t += 0.3
            elif w.endswith(('.', '?', '!')):
                t += 0.5
        out.append({'id': pid, 'text': text, 't0': ws[0]['t0'], 't1': ws[-1]['t1'], 'words': ws})
        t = ws[-1]['t1'] + GAP + HOLD.get(pid, 0)
    return out


def real(voice_json):
    """voice_json: {'words': [[word, start, end], ...]} for the whole take (HeyGen timestamps, which end early: the cuts in
    mix.py use the real silence, these times only place captions and cues). Extra HOLD is added after each paragraph."""
    W = json.load(open(voice_json))['words']
    out, i, shift = [], 0, LEAD
    for pid, text in PARAS:
        n = len(words_of(text))
        seg = W[i:i + n]; i += n
        # HeyGen's words come without punctuation: the captions take the script's words (with their commas and full stops,
        # where the caption chunks break) and HeyGen's times; the two lists must match word for word
        sw = words_of(text)
        assert [re.sub(r'[^a-z0-9]', '', x.lower()) for x in sw] == [re.sub(r'[^a-z0-9]', '', x[0].lower()) for x in seg], pid
        ws = [{'w': w, 't0': round(a + shift, 3), 't1': round(b + shift, 3), 'src': [a, b]} for w, (_, a, b) in zip(sw, seg)]
        out.append({'id': pid, 'text': text, 't0': ws[0]['t0'], 't1': ws[-1]['t1'], 'words': ws, 'shift': shift})
        shift += HOLD.get(pid, 0)
    assert i == len(W), (i, len(W))
    return out


if __name__ == '__main__':
    mode, dst = sys.argv[1], sys.argv[2]
    paras = est() if mode == 'est' else real(sys.argv[3])
    total = round(paras[-1]['t1'] + TAIL, 3)
    json.dump({'mode': mode, 'lead': LEAD, 'tail': TAIL, 'total': total, 'paras': paras}, open(dst, 'w'), indent=1)
    print(mode, 'total', total, 's =', f'{int(total // 60)}:{total % 60:04.1f}')
    for p in paras:
        print(f"  {p['id']:9s} {p['t0']:7.2f} {p['t1']:7.2f}")
