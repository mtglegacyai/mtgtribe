"""The Neural Bet tutorial's sound (copied from tools/parity-deposit): MTG's voice (V3), the four signature sounds, and "They Call Me MTG" in the last 51.36 s.

  python3 mix.py TIMELINE.json SFX.json THEME.mp3 OUT.wav [VOICE.wav]

SFX.json is written by render.js (the stage lists every sound on its cue). The sounds are the 9:09 training's own four
(whoosh, tick, pop, click, copied verbatim from tools/movemint-clips/common/mtg_ending.py) at its level (+3.6 dB with the voice
at -16 LUFS). The closing track starts 51.36 s before the end, soft under speech (0.09), rises after his last word, as in
tools/jetup-5-checks-v5/mix.py. Without VOICE.wav (the silent preview with captions) the mix is not loudness-normalised."""
import json, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
TL, SFXJ, THEME, OUT = sys.argv[1:5]
VOICE = sys.argv[5] if len(sys.argv) > 5 else None
tl = json.load(open(TL)); sfx = json.load(open(SFXJ))
TOTAL = tl['total']; N = int(round(TOTAL * SR)); SPEECH_END = tl['paras'][-1]['t1']


def sfx_bank(SR=48000, seed=7):
    rng = np.random.default_rng(seed)
    def whoosh():
        n = int(0.5 * SR); x = rng.standard_normal(n).astype(np.float32); o = np.zeros(n, np.float32)
        for k in range(10):
            a, b = k * n // 10, (k + 1) * n // 10; fc = 500 + 3500 * (k / 9)
            o[a:b] = sosfilt(butter(2, [fc * 0.6, fc * 1.4], btype='band', fs=SR, output='sos'), x)[a:b]
        o *= np.sin(np.pi * np.linspace(0, 1, n)) ** 2; return o / np.abs(o).max() * 0.08
    def tick():
        n = int(0.08 * SR); tt = np.arange(n) / SR
        x = (np.sin(2 * np.pi * 1760 * tt) + 0.4 * np.sin(2 * np.pi * 3520 * tt)) * np.exp(-tt * 55); return x / np.abs(x).max() * 0.07
    def pop():
        n = int(0.12 * SR); tt = np.arange(n) / SR; f = 380 + 700 * tt / tt[-1]
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30); return x / np.abs(x).max() * 0.12
    def click():
        n = int(0.05 * SR); tt = np.arange(n) / SR
        x = rng.standard_normal(n) * np.exp(-tt * 180) + 0.6 * np.sin(2 * np.pi * 2200 * tt) * np.exp(-tt * 120)
        x = sosfilt(butter(2, [900, 6000], btype='band', fs=SR, output='sos'), x); return x / np.abs(x).max() * 0.10
    return dict(whoosh=whoosh, tick=tick, pop=pop, click=click)


G = 10 ** (3.6 / 20)


def ff(path, ch, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()


def write(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def lufs(x):
    p = OUT + '.tmp.wav'; write(p, x if x.ndim == 2 else np.stack([x, x], 1))
    o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])


# the four sounds, each on its cue; repeats of the same sound closer than 60 ms (whoosh 350 ms) are dropped
bank = sfx_bank(SR); s = np.zeros(N, np.float32); last = {}; cnt = {}
for e in sorted(sfx, key=lambda e: e['t']):
    k, t = e['name'], e['t']
    if t - last.get(k, -9) < (0.35 if k == 'whoosh' else 0.06): continue
    x = bank[k]() * G * e.get('gain', 1); i = int(t * SR)
    if 0 <= i < N: s[i:i + len(x)] += x[:N - i]; last[k] = t; cnt[k] = cnt.get(k, 0) + 1

# the closing track: soft under speech, rising after his last word, 2 s fade in, ending with the video
MS = max(0.0, TOTAL - 51.36)
# THEME 'none': the client cuts play without MTG's theme song (MTG, 20 Dec 2026: "remove my theme music. So they just play cleanly")
m = np.zeros((0, 2), np.float32) if THEME == 'none' else ff(THEME, 2)[: N - int(MS * SR)]
tt = np.arange(len(m)) / SR + MS
vol = np.where(tt < SPEECH_END, 0.09, np.minimum(0.9, 0.09 + (tt - SPEECH_END) * 0.6)) * np.clip((tt - MS) / 2, 0, 1)
music = np.zeros((N, 2), np.float32); music[int(MS * SR): int(MS * SR) + len(m)] = m * vol[:, None]

mix = music + s[:, None]
if VOICE:
    vf = ('highpass=f=70,equalizer=f=260:t=q:w=1.1:g=-2.2,equalizer=f=3300:t=q:w=1.0:g=2.6,equalizer=f=9500:t=q:w=0.9:g=1.6,'
          'acompressor=threshold=-21dB:ratio=2.4:attack=6:release=140:makeup=2.2,deesser=i=0.3:m=0.5:f=0.55')
    v = ff(VOICE, 1, vf)[:, 0]; v = np.pad(v, (0, max(0, N - len(v))))[:N]; v *= 10 ** ((-16 - lufs(v)) / 20)
    mix = mix + v[:, None]
    raw = OUT + '.raw.wav'; write(raw, mix)
    p1 = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(p1[p1.rindex('{'):p1.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-ar', str(SR), OUT], check=True)
else:
    write(OUT, mix * min(1.0, 0.89 / (np.abs(mix).max() + 1e-9)))
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', OUT, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print(OUT, re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], 'dBFS; sounds', cnt,
      '; music from', round(MS, 2), 'speech ends', round(SPEECH_END, 2), 'total', TOTAL)
