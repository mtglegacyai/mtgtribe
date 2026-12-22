"""Leo says Parity the new way in the older Parity videos (MTG, 19 Dec 2026: "Yes, revoice them and publish").

python3 reparity.py NEW_TAKE_DIR OUT_DIR

The approved videos keep every picture, caption and cue: only the sentences in which Leo says "Parity" are replaced. NEW_TAKE_DIR holds
new-take.wav and new-raw.json, one Leo request with each of those sentences in its own paragraph, the same delivery tags as the original,
and <pron ipa="/ˈpærɪti/">Parity</pron>. For every place below, the old sentence (from its first sound to where its last word really ends,
never HeyGen's early end time) is replaced by the new one, stretched with Rubber Band to the old length to the sample and matched in level,
so every timeline, mix and video stays valid. Writes OUT_DIR/<work>/<file>.wav (same length as the old file) and OUT_DIR/report.json.
No em or en dashes."""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf

NEW, OUT = sys.argv[1], sys.argv[2]
S = '/tmp/claude-0/s/959322630844/scratchpad'
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())

# work dir, file, its word list, the sentence to replace (as spoken), which occurrence in the old file, which in the new take
PLACES = [
    ('pe01', 'voice-take.wav', 'voice-raw.json', 'Finding them checking them and acting fast is exactly what Parity is built to do', 0, 0),
    ('pe01', 'voice-take.wav', 'voice-raw.json', "Want to see how Parity finds the gaps It's all explained step by step at MTG tribe dot com slash Parity", 0, 0),  # MTG's cut
    ('pe01', 'voice-take.wav', 'voice-raw.json', 'Want to see how Parity finds the gaps', 1, 0),        # the neutral cut (then "Ask the person ...")
    ('pe01', 'ctasite.wav', 'ctasite.json', 'Want to see how Parity finds the gaps', 0, 0),             # his page's cut
    ('pe02r', 'voice-take.wav', 'voice-raw.json', "That's where Parity comes in", 0, 0, {'take': '2'}),   # the retake heard as parity, never parody (11% faster: an excited line)
    ('pe02r', 'voice-take.wav', 'voice-raw.json', "So Parity doesn't need to know if the rocket lands", 0, 0),
    ('pe02r', 'voice-take.wav', 'voice-raw.json', 'Go to MTG tribe dot com slash Parity and see it for yourself', 0, 0, {'lead': 0.4}),   # starts up to 0.4 s into its pause
    ('game-leo', 'voice.wav', 'voice.json', "That's where Parity's technology comes into play", 0, 0),
    ('game-leo', 'voice.wav', 'voice.json', 'Parity finds the gap', 0, 0),
    ('game-leo', 'voice-cta.wav', 'voice-cta.json', 'Go to MTG tribe dot com slash Parity and claim your place today', 0, 0, {'take': '2'}),
]

def load(path):
    y, sr = sf.read(path); return (y.mean(1) if y.ndim > 1 else y).astype(np.float64), sr

def envelope(y, sr):
    h = int(sr * 0.01); n = len(y) // h
    return 20 * np.log10(np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)

def find(words, seq, occ):
    w = [norm(x['text']) for x in words]; s = [norm(x) for x in seq.split()]; hits = []
    for i in range(len(w) - len(s) + 1):
        if w[i:i + len(s)] == s: hits.append(i)
    assert len(hits) > occ, (seq, hits)
    return hits[occ], hits[occ] + len(s) - 1

TAGS = {'serious', 'warm', 'excited', 'deep', 'voice', 'like', 'a', 'sports', 'commentator'}
def spoken(words, k, step):
    """The neighbouring word that is really spoken: HeyGen times the delivery tags ([excited], [deep voice] ...) like words, and a tag must never
    count as the next word, or the cut lands inside the last word's real tail ("Parity" heard as "parry")."""
    k += step
    while 0 <= k < len(words) and norm(words[k]['text']) in TAGS and (step < 0 or k + 1 >= len(words) or words[k + 1]['text'][:1].isupper()
                                                                      or norm(words[k + 1]['text']) in TAGS):
        k += step
    return k

def bounds(words, i, j, env, total):
    """From the first sound of word i to where word j really ends, with a little air, never into the neighbours."""
    pi, ni = spoken(words, i, -1), spoken(words, j, 1)
    prv = words[pi]['end_time'] if pi >= 0 else 0.0
    nxt = words[ni]['start_time'] if ni < len(words) else total
    s = words[i]['start_time']
    on = None                                            # the onset: walking back from HeyGen's start, the end of the last 50 ms under -50 dB
    for k in range(int(s * 100) + 3, int(prv * 100), -1):  # (HeyGen's end times run early, so the previous word's tail is never taken for it)
        if (env[k - 5:k] < -50).all(): on = k / 100; break
    if on is None: on = max(prv + 0.02, s - 0.03)
    e = words[j]['end_time']; real = e                    # the real end: the first 80 ms after HeyGen's end that stay under -50 dB
    for k in range(int(e * 100), max(int(e * 100) + 1, int((nxt - 0.05) * 100) - 8)):
        if (env[k:k + 8] < -50).all(): real = k / 100; break
    else: real = max(e, nxt - 0.13)
    start = max(on - 0.02, (prv + on) / 2 if pi >= 0 else 0.0)
    end = min(real + 0.05, (real + nxt) / 2 if ni < len(words) else total)
    return start, end, on, real, prv, nxt

def stretch(y, sr, n_out):
    with tempfile.TemporaryDirectory() as t:
        a, b = os.path.join(t, 'a.wav'), os.path.join(t, 'b.wav'); sf.write(a, y, sr, subtype='FLOAT')
        tempo = len(y) / n_out
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', f'rubberband=tempo={tempo:.6f}:transients=smooth:window=standard:pitchq=quality:formant=preserved',
                        '-ar', str(sr), '-c:a', 'pcm_f32le', b], check=True)
        z, _ = sf.read(b)
    z = z[:n_out] if len(z) >= n_out else np.concatenate([z, np.zeros(n_out - len(z))])
    return z, tempo

def level(y, sr):
    e = envelope(y, sr); v = e[e > -40]
    return 10 * np.log10(np.mean(10 ** (v / 10))) if len(v) else -99

TAKES = {}   # '' = new-take.wav (every sentence); '2' = new-take2.wav (retakes of the lines first heard as "parody", the clearest one chosen)
def take(t):
    if t not in TAKES:
        y, r = load(os.path.join(NEW, f'new-take{t}.wav')); TAKES[t] = (json.load(open(os.path.join(NEW, f'new-raw{t}.json')))['original_words'], y, r, envelope(y, r))
    return TAKES[t]
files, report = {}, []
for work, f, wj, seq, occ, nocc, *opt in PLACES:
    opt = opt[0] if opt else {}
    nraw, ny, nsr, nenv = take(opt.get('take', ''))
    key = (work, f)
    if key not in files: files[key] = load(os.path.join(S, work, f))
    y, sr = files[key]; assert sr == nsr
    words = json.load(open(os.path.join(S, work, wj)))['original_words']
    env = envelope(y, sr)
    i, j = find(words, seq, occ); a0, a1, *oi = bounds(words, i, j, env, len(y) / sr)
    if opt.get('lead'):                                   # room taken from the pause before it: never before the silence there begins
        k = int(oi[0] * 100)
        while k > 0 and env[k - 1] < -50: k -= 1
        a0 = max(k / 100 + 0.03, a0 - opt['lead'])
    p, q = find(nraw, seq, nocc); b0, b1, *ni = bounds(nraw, p, q, nenv, len(ny) / nsr)
    old = y[int(a0 * sr):int(a1 * sr)]; new = ny[int(b0 * nsr):int(b1 * nsr)]
    z, tempo = stretch(new, sr, len(old))
    g = level(old, sr) - level(z, sr); z = z * 10 ** (g / 20)
    # the joins: 8 ms where they fall in silence, 30 ms (an equal-power crossfade) where the old take keeps sounding there
    def at(t): i = int(t * 100); return env[max(0, i - 1):i + 2].max()
    fa, fb = (int((0.03 if at(x) > -45 else 0.008) * sr) for x in (a0, a1))
    ra, rb = np.sin(np.linspace(0, np.pi / 2, fa)), np.sin(np.linspace(0, np.pi / 2, fb))
    z[:fa] *= ra; z[-fb:] *= rb[::-1]
    seg = y[int(a0 * sr):int(a1 * sr)].copy(); seg[:fa] *= ra[::-1]; seg[-fb:] *= rb
    seg[fa:-fb] = 0
    y[int(a0 * sr):int(a1 * sr)] = seg + z
    report.append(dict(work=work, file=f, text=seq, old=[round(a0, 3), round(a1, 3)], new=[round(b0, 3), round(b1, 3)],
                       stretch=round(tempo, 4), gain_db=round(g, 2), pause_before=round(oi[0] - oi[2], 3), pause_after=round(oi[3] - oi[1], 3)))
    print(f'{work}/{f} {a0:7.2f}-{a1:7.2f}  stretch {tempo:.3f}  gain {g:+.1f} dB  pauses {oi[0] - oi[2]:.2f}/{oi[3] - oi[1]:.2f}  {seq}')
for (work, f), (y, sr) in files.items():
    d = os.path.join(OUT, work); os.makedirs(d, exist_ok=True)
    sf.write(os.path.join(d, f), np.clip(y, -1, 1), sr, subtype='PCM_16')
json.dump(report, open(os.path.join(OUT, 'report.json'), 'w'), indent=1)
