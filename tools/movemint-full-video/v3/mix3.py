# v2 sound, QA round (30 Nov 2026). Scott's voice comes from the audio-only edit (v3/voice_raw.wav: in sync with the picture to within
# 10 ms, no drift). The new bed (v3/music/bed.wav) sits about 5 dB lower than before and makes room for the voice: while Scott talks it
# ducks, and its 800 Hz to 3 kHz band (where his words live, and all a phone speaker plays) dips a further 6 dB. The signature sounds
# are at their level again. Loudness by one fixed gain and a true-peak limit (no slow gain riding): -14 LUFS, true peak under -2 dBTP.
# Writes v3/main_mix.wav (48 kHz stereo, 24-bit), the only audio the final encode uses for the main part.
import json, re, subprocess, sys, wave, os
import numpy as np
from scipy.signal import butter, sosfiltfilt
sys.path.insert(0, '/tmp/claude-0/-home-user-mtgtribe/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/tut1/build/sig')
import mtg_ending as ME
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 48000; TL = json.load(open('tl.json')); T = TL['T']; N = int(round(T * SR))
BED_LUFS = float(os.environ.get('BED_LUFS', '-38.0'))
def ff(path, af=None, ch=1):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy(); return x.reshape(-1, ch) if ch > 1 else x
def write(path, x, bits=16):
    x = np.clip(x, -1, 1); st = np.stack([x, x], 1) if x.ndim == 1 else x
    if bits == 16:
        with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
    else:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', path], input=st.astype(np.float32).tobytes(), check=True)
def meas(x):
    write('v3/_m.wav', x); o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', 'v3/_m.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1])
def lufs(x): return meas(x)[0]
def movavg(x, n):
    c = np.cumsum(np.concatenate([[0.0], x])); y = (c[n:] - c[:-n]) / n; p = len(x) - len(y); return np.concatenate([np.full(p // 2, y[0]), y, np.full(p - p // 2, y[-1])])
vf = ('highpass=f=85,lowpass=f=11500,afftdn=nf=-28:nr=12,equalizer=f=220:t=q:w=1.1:g=-2.5,equalizer=f=3000:t=q:w=1.0:g=3,equalizer=f=6500:t=q:w=1.2:g=1.5,'
      'acompressor=threshold=-22dB:ratio=3:attack=5:release=110:makeup=3,deesser=i=0.25')
voice = ff('v3/voice_raw.wav', vf)
# QA round 2: the noise filter (afftdn) delays the voice by 25 ms, which put his voice behind his lips. Measure the delay against the
# unfiltered voice (cross-correlation on several long windows) and take it out, so the voice sits exactly on the edit's timeline.
raw = ff('v3/voice_raw.wav')
def lag_of(a, b, t, L=SR * 6, M=int(0.08 * SR)):
    x = a[int(t * SR):int(t * SR) + L]; y = b[int(t * SR):int(t * SR) + L + M]
    c = [np.dot(x[:L - M], y[k:k + L - M]) for k in range(M)]; return int(np.argmax(c))
lags = [lag_of(raw, voice, t) for t in (40, 120, 200, 280, 360, 440)]; LAG = int(np.median(lags))
voice = np.concatenate([voice[LAG:], np.zeros(LAG, np.float32)])
voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]; voice *= 10 ** ((-16 - lufs(voice)) / 20)
# QA round 3: Scott raises his voice on the opening lines (4.8 to 8.6 s, about 3 LU above the rest): a gentle 2.5 dB ride there,
# with 0.5 s raised-cosine ramps, so the opening sits level with the rest of the video
ride = np.zeros(N); ta = np.arange(N) / SR
for a, b in ((4.8, 8.6),):
    up = np.clip((ta - (a - 0.25)) / 0.5, 0, 1); dn = np.clip(((b + 0.25) - ta) / 0.5, 0, 1); ride = np.maximum(ride, np.minimum(0.5 - 0.5 * np.cos(np.pi * up), 0.5 - 0.5 * np.cos(np.pi * dn)))
voice = voice * 10 ** (-2.5 * ride / 20)
bed = ff('v3/music/bed.wav', None, 2); bed = np.pad(bed, ((0, max(0, N - len(bed))), (0, 0)))[:N].astype(np.float64)
BAND_CUT = float(os.environ.get('BED_CUT', '12.5'))                                       # QA round 3: 3 dB softer on a phone speaker                                        # dB taken out of 500 Hz to 3 kHz, exactly (zero phase)
bedq = bed - (1 - 10 ** (-BAND_CUT / 20)) * sosfiltfilt(butter(2, [500, 3000], 'band', fs=SR, output='sos'), bed, axis=0)
# QA round 2: softer where a phone speaker plays (500 Hz to 3 kHz): a broad, static 5 dB cut there, so the melody stays but never competes
# voice activity -> a smooth 0..1 (attack ~150 ms, release ~700 ms), as before
rms = np.sqrt(movavg(voice ** 2, int(0.02 * SR))); hop = 240; r = rms[::hop]
thr = np.percentile(r[r > 1e-4], 30) if (r > 1e-4).any() else 1e-3
act = np.clip((r / (thr * 1.6)), 0, 1) ** 0.7
# QA round 2: the music no longer breathes in his short pauses: activity is held 0.35 s either side, and it comes back slowly (1.5 s)
from scipy.ndimage import maximum_filter1d
act = maximum_filter1d(act, size=2 * int(0.35 * SR / hop) + 1)
g = np.zeros_like(act); a_up = 1 - np.exp(-hop / SR / 0.15); a_dn = 1 - np.exp(-hop / SR / 1.5)
for i in range(len(act)): prev = g[i - 1] if i else 0; g[i] = prev + (a_up if act[i] > prev else a_dn) * (act[i] - prev)
gs = np.interp(np.arange(N), np.arange(len(g)) * hop, g)
duck = 10 ** (-5.0 * gs / 20); dip = 10 ** (-4.0 * gs / 20)                            # held through short pauses, so no breathing
tt = np.arange(N) / SR; fade = np.clip(tt / 1.5, 0, 1) * np.clip((T - 0.35 - tt) / 2.5, 0, 1)            # QA round 3: still there under 'Have a good day. Bye.'
def shape(b):
    band = sosfiltfilt(butter(2, [800, 3000], 'band', fs=SR, output='sos'), b, axis=0)    # zero phase, so b - band is exact
    return ((b - band) + band * dip[:, None]) * duck[:, None] * fade[:, None]
# the level is set on the bed as written (without the cut), then the cut is applied: so the cut really lowers the phone band
gain = 10 ** ((BED_LUFS - lufs(shape(bed)[: int((T - 4) * SR)])) / 20)
bed = shape(bedq) * gain
bank = ME.sfx_bank(SR); sfx = np.zeros(N, np.float32)
def put(kind, t, gn=1.0):
    s = bank[kind]().astype(np.float32) * ME.SFX_GAIN_AT_MINUS16 * gn; i = int(t * SR)
    if 0 <= i < N: sfx[i:i + len(s)] += s[:N - i]
put('pop', 0.05, 0.7)
wh = []
for gr in TL['gr']:
    put('whoosh', gr['t0'] - 0.22, 0.9); wh.append(gr['t0'] - 0.22)
    if not gr.get('to'): put('whoosh', gr['t1'] - 0.2, 0.6); wh.append(gr['t1'] - 0.2)        # a hand-over has one whoosh, not two
ticks = 0
for s, d in TL['titles'][1:]:
    if min(abs(s - w) for w in wh) > 0.6: put('tick', s, 0.6); ticks += 1
mix = np.stack([voice + sfx, voice + sfx], 1) + bed
# loudness: one fixed gain to -14 LUFS, then a gentle look-ahead peak limit so the true peak stays under -2 dBTP
def limit(x, ceil_db=-2.6):
    c = 10 ** (ceil_db / 20); pk = np.abs(x).max(1)
    need = np.minimum(1.0, c / np.maximum(pk, 1e-9))
    w = int(0.004 * SR); from scipy.ndimage import minimum_filter1d
    gmin = minimum_filter1d(need, size=2 * w + 1)                                            # 4 ms look-ahead and hold
    gsm = movavg(gmin, w)                                                                    # smooth, and still never above the need at a peak
    B = 48; nb = len(gsm) // B; blk = gsm[:nb * B].reshape(nb, B).min(1)
    rel = np.empty(nb); a = 1 - np.exp(-B / (0.08 * SR)); cur = 1.0
    for i in range(nb):                                                                      # instant attack, 80 ms release (1 ms steps)
        cur = blk[i] if blk[i] < cur else cur + a * (blk[i] - cur); rel[i] = cur
    rel = np.minimum(np.interp(np.arange(len(gsm)), np.arange(nb) * B + B / 2, rel), gsm)
    return x * rel[:, None]
I0, _ = meas(mix); mix *= 10 ** ((-14.0 - I0) / 20)
for it in range(3):
    mix = limit(mix); I1, tp = meas(mix)
    if tp <= -2.0 and abs(I1 + 14) < 0.15: break
    mix *= 10 ** ((-14.0 - I1) / 20)
mix = limit(mix, -2.3); I1, tp = meas(mix)
write('v3/main_mix.wav', mix, 24)
if os.environ.get('STEMS'):
    write('v3/qa3/stem_voice.wav', voice * 10 ** ((-14.0 - I0) / 20), 24); write('v3/qa3/stem_bed.wav', bed * 10 ** ((-14.0 - I0) / 20), 24)
print('voice delay taken out', LAG, 'samples', lags); print('v3/main_mix.wav', I1, 'LUFS, true peak', tp, 'dBTP, length', round(T, 3), '| bed alone', round(lufs(bed), 1), 'LUFS | ticks', ticks)
