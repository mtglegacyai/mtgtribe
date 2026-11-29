# Soft, gentle closing music for the neutral client versions (replaces MTG's theme song): 51.36 s, F major,
# warm pad, a quiet bass, a slow music-box arpeggio and a little air, ending on F major and fading out on the last frame.
import numpy as np, wave, sys
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; DUR = 51.36; L = int(DUR * SR); tt = np.arange(L) / SR; rng = np.random.default_rng(11)
CH = 6.42
CHORDS = [  # (bass, pad notes, arpeggio notes)
 (87.31, [174.61, 220.0, 261.63, 329.63, 392.0], [349.23, 440.0, 523.25, 659.25, 783.99]),      # Fmaj9
 (73.42, [146.83, 174.61, 220.0, 261.63, 329.63], [293.66, 349.23, 440.0, 523.25, 659.25]),     # Dm9
 (116.54, [146.83, 174.61, 220.0, 261.63, 293.66], [233.08, 293.66, 349.23, 440.0, 523.25]),    # Bbmaj9
 (65.41, [196.0, 261.63, 293.66, 349.23], [261.63, 349.23, 392.0, 523.25, 587.33]),             # Csus
]
SEQ = [0, 1, 2, 3, 0, 1, 2, 0]
def tone(f, x, det=0.0018, h2=0.22, h3=0.05):
    ph = rng.random(3) * 6.283
    return np.sin(2 * np.pi * f * x + ph[0]) + np.sin(2 * np.pi * f * (1 + det) * x + ph[1]) + h2 * np.sin(2 * np.pi * 2 * f * x + ph[2]) + h3 * np.sin(2 * np.pi * 3 * f * x)
pad = np.zeros(L); bass = np.zeros(L); arp = np.zeros(L)
for k, ci in enumerate(SEQ):
    b, pn, an = CHORDS[ci]
    s0 = k * CH; last = k == len(SEQ) - 1
    a0 = max(0.0, s0 - 1.0); a1 = DUR if last else s0 + CH + 1.4          # overlapping, slow crossfades
    i0, i1 = int(a0 * SR), min(L, int(a1 * SR)); x = tt[i0:i1] - a0; n = i1 - i0
    env = np.clip(x / 1.8, 0, 1) ** 1.6 * (np.ones(n) if last else np.clip((a1 - a0 - x) / 2.0, 0, 1) ** 1.4)
    for f in pn: pad[i0:i1] += tone(f, x) * env * 0.22
    bass[i0:i1] += np.sin(2 * np.pi * b * x) * env * 0.45
    # music-box arpeggio: eight soft notes per chord, up and down
    pat = [0, 2, 4, 2, 1, 3, 2, 1] if not last else [0, 2, 4, 3]
    step = CH / 8 if not last else 1.2
    for j, idx in enumerate(pat):
        t_on = s0 + 0.35 + j * step
        i = int(t_on * SR)
        if i >= L: break
        y = tt[:L - i]; e = np.exp(-y / (1.6 if not last else 2.6)) * np.clip(y / 0.006, 0, 1)
        f = an[idx]; vel = (0.55 + 0.12 * (j % 2 == 0)) * (0.8 if last else 1.0)
        arp[i:] += (np.sin(2 * np.pi * f * y) + 0.25 * np.sin(2 * np.pi * 2 * f * y) * np.exp(-y / 0.4) + 0.08 * np.sin(2 * np.pi * 3.01 * f * y) * np.exp(-y / 0.15)) * e * vel
pad *= 0.9 + 0.1 * np.sin(2 * np.pi * 0.11 * tt)                                  # gentle breathing
pad = sosfilt(butter(2, 2000, 'low', fs=SR, output='sos'), pad)
bass = sosfilt(butter(2, 300, 'low', fs=SR, output='sos'), bass)
arp = sosfilt(butter(2, 5200, 'low', fs=SR, output='sos'), arp)
air = sosfilt(butter(2, [2500, 8000], 'band', fs=SR, output='sos'), rng.standard_normal(L)) * 0.02
dryL = pad * 0.34 + bass * 0.13 + arp * 0.17 + air; dryR = pad * 0.34 + bass * 0.13 + np.roll(arp, int(.012 * SR)) * 0.15 + air * 0.9
dry = np.stack([dryL, dryR], 1)
ir_n = int(3.2 * SR); irt = np.arange(ir_n) / SR
ir = np.stack([rng.standard_normal(ir_n), rng.standard_normal(ir_n)], 1) * np.exp(-irt / 0.9)[:, None]
ir = sosfilt(butter(2, 4500, 'low', fs=SR, output='sos'), ir, axis=0)
wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:L] for c in range(2)], 1)
wet /= np.abs(wet).max() + 1e-9; dry /= np.abs(dry).max() + 1e-9
out = 0.6 * dry + 0.5 * wet
out = sosfilt(butter(3, 70, 'high', fs=SR, output='sos'), out, axis=0)          # no rumble under the voice
out *= (np.clip(tt / 2.5, 0, 1) ** 2 * np.clip((DUR - tt) / 3.2, 0, 1) ** 1.5)[:, None]
out /= np.abs(out).max() + 1e-9; out *= 0.7
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('wrote', sys.argv[1], DUR, 's')
