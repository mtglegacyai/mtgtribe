"""Records a page's lines with Kokoro (open voice model, Apache 2.0, free, runs here, no HeyGen): python record.py PAGE MODEL_DIR OUT_DIR [voice] [speed]
Lines that belong together are spoken in one go, then parted at the breaths between them and laid down with their pauses, so she flows like speech and the start and end of every line are known to the millisecond."""
import sys, json, re, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from script import LINES, EXTRA, SAID, SAY, LONG
page, M, O = sys.argv[1:4]; voice = sys.argv[4] if len(sys.argv) > 4 else 'af_heart'; speed = float(sys.argv[5]) if len(sys.argv) > 5 else .94
SR = 24000; LEAD = .35; H = 120; V = 'AIOWYaeiouæɐɑɒɔəɚɛɜɪʊʌᵊᵻ'
def phon(t):
    """The sounds of a line, word by word from SAY; a word that is not there stops the recording."""
    out = []; q = re.findall(r"[A-Za-z]+(?:'[a-z]*)?|[^A-Za-z\s]|\s+", t.replace('-', ' '))
    for i, w in enumerate(q):
        if not w[0].isalpha(): out.append(' ' if w.isspace() else w); continue
        assert w == w.lower() or w == w.capitalize(), ('never in capitals', w); k = w.lower(); n = next((SAY.get(x.lower(), x) for x in q[i + 1:] if x[0].isalpha()), 'x'); vow = n.lstrip('ˈˌ')[0] in V
        out.append({'a': 'ɐ', 'the': 'ði' if vow else 'ðə', 'to': 'tʊ' if vow else 'tə'}.get(k) or SAY[k])
    return ''.join(out)
def level(x): return np.array([np.sqrt(np.mean(x[i:i + 2 * H] ** 2)) for i in range(0, len(x) - 2 * H, H)])
def trim(x):
    e = level(x); on = np.where(e > .0032)[0]; a = max(0, on[0] * H - 480); b = min(len(x), on[-1] * H + 2200); y = x[a:b].copy(); y[:240] *= np.linspace(0, 1, 240); y[-1600:] *= np.linspace(1, 0, 1600) ** 1.5; return y
def part(x, L):
    """Cuts one spoken group into its lines, each at the breath nearest to where its share of the sounds puts it."""
    if len(L) == 1: return [x]
    e = level(x) < .0045; G = []; i = 0
    while i < len(e):
        j = i
        while j < len(e) and e[j]: j += 1
        if j > i and i and j < len(e) and (j - i) * H / SR > .07: G.append((i * H, j * H))
        i = max(j, i + 1)
    n = np.array([len(re.sub(r'[ˈˌ ]', '', p)) + 3 for p in L], float); want = np.cumsum(n)[:-1] / n.sum() * len(x); best = {(): 0}
    for k, w in enumerate(want):                                                                    # the cheapest row of breaths, in order: near its place, and long
        new = {}
        for row, c in best.items():
            for g, (a, b) in enumerate(G):
                if row and g <= row[-1]: continue
                v = c + abs((a + b) / 2 - w) / SR - 1.6 * min(.45, (b - a) / SR); r = row + (g,)
                if g not in new or v < new[g][0]: new[g] = (v, r)
        best = {r: v for v, r in new.values()}
    row = min(best, key=best.get); cut = [0] + [sum(G[g]) // 2 for g in row] + [len(x)]; return [x[a:b] for a, b in zip(cut, cut[1:])]
if __name__ == '__main__':
    K = Kokoro(M + '/kokoro.onnx', M + '/voices.bin'); parts = [np.zeros(int(LEAD * SR), np.float32)]; t = LEAD
    def lay(lines):
        """Records the lines and says when each starts and ends."""
        global t; cues = []; group = []
        for l in lines:
            group.append(l)
            if l[2] < LONG and l is not lines[-1]: continue
            P = [phon(q[0]) for q in group]; x, sr = K.create(' '.join(P), voice=voice, speed=speed, lang='en-us', is_phonemes=True, trim=False); assert sr == SR
            for (say, show, gap), y in zip(group, part(x, P)):
                y = trim(y); cues.append(dict(a=round(t, 3), b=round(t + len(y) / SR, 3), show=show)); parts.extend([y, np.zeros(int(gap * SR), np.float32)]); t += len(y) / SR + gap
            group = []
        return cues
    cues = lay(LINES[page]); D = round(t, 3); X2 = {k: lay(v) for k, v in EXTRA.get(page, {}).items()}
    for c in cues + [c for v in X2.values() for c in v]:                                             # a first guess of when each word is said, by its share of the sounds; align.py then sets it from a transcription
        ws = c['show'].split(' '); n = lambda w: len(re.sub(r'[ˈˌ ]', '', phon(SAID.get(w.strip(',.:?!'), w.replace('’', "'").lower())))) + .6 + (2.6 if w[-1] in ',:.' and w is not ws[-1] else 0)
        L = [n(w) for w in ws]; t0, k = c['a'], (c['b'] - c['a'] - .06) / sum(L); c['w'] = []
        for w, l in zip(ws, L): c['w'].append([round(t0, 2), w]); t0 += l * k
    X = np.concatenate(parts); sf.write(f'{O}/{page}.wav', X, SR); json.dump(dict(d=D, cues=cues, x=X2), open(f'{O}/{page}.json', 'w'), indent=0, ensure_ascii=False)
    print(page, voice, speed, 'narration', D, 's, with the extra lines', round(len(X) / SR, 1), 's')
