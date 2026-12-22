# Speech activity on the edit's voice track for caption timing (third QA round). A frame counts as speech only when it is voiced
# (periodic between 70 and 420 Hz, with real energy in the voice band) or part of a fricative held for at least 40 ms (s, f, sh).
# Breaths (noisy, no pitch), lip clicks and stop bursts (under 20 ms) are not speech, so a word never lights on an in-breath.
import numpy as np, subprocess
from scipy.signal import butter, sosfiltfilt
SR = 16000; HOP = 0.005
def load(path='v3/voice_raw.wav'):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True, check=True).stdout, np.float32).astype(np.float64)
def env(x, n=int(0.02 * SR)):
    hop = int(HOP * SR); c = np.cumsum(np.concatenate([[0], x ** 2])); idx = np.arange(0, len(x) - n, hop)
    return 10 * np.log10((c[idx + n] - c[idx]) / n + 1e-12), (idx + n / 2) / SR
def periodicity(x, n=int(0.03 * SR)):
    lp = sosfiltfilt(butter(4, [70, 1000], 'band', fs=SR, output='sos'), x); hop = int(HOP * SR)
    starts = np.arange(0, len(lp) - n, hop); w = np.hanning(n); nf = 1024
    wac = np.fft.irfft(np.abs(np.fft.rfft(w, nf)) ** 2)[:n]; wac /= wac[0]
    lo, hi = int(SR / 420), int(SR / 70); out = np.zeros(len(starts))
    for c0 in range(0, len(starts), 4000):
        fr = np.stack([lp[s:s + n] for s in starts[c0:c0 + 4000]]) * w
        ac = np.fft.irfft(np.abs(np.fft.rfft(fr, nf, axis=1)) ** 2, axis=1)[:, :n]
        ac = ac / (ac[:, :1] + 1e-12) / np.maximum(wac, 0.2)
        out[c0:c0 + 4000] = ac[:, lo:hi].max(1)
    return out
def activity(x):
    band, tt = env(sosfiltfilt(butter(4, [70, 3500], 'band', fs=SR, output='sos'), x))      # from 70 Hz: m, n, w, y onsets count
    hf, _ = env(sosfiltfilt(butter(4, 3000, 'hp', fs=SR, output='sos'), x))
    per = periodicity(x)[:len(band)]; band = band[:len(per)]; hf = hf[:len(per)]; tt = tt[:len(per)]
    fb, fh = np.percentile(band, 10), np.percentile(hf, 10)
    voiced = (per > 0.45) & (band > fb + 14)
    fric = hf > fh + 20; k = int(0.04 / HOP); run = np.zeros(len(fric), bool); i = 0
    while i < len(fric):
        if fric[i]:
            j = i
            while j < len(fric) and fric[j]: j += 1
            if j - i >= k: run[i:j] = True
            i = j
        else: i += 1
    sp = voiced | run
    # close 1-frame holes, drop 1 to 3-frame islands (clicks, bursts)
    sp2 = sp.copy(); sp2[1:-1] |= sp[:-2] & sp[2:]; i = 0
    while i < len(sp2):
        if sp2[i]:
            j = i
            while j < len(sp2) and sp2[j]: j += 1
            if j - i <= 3: sp2[i:j] = False
            i = j
        else: i += 1
    return sp2, tt, dict(band_floor=fb, hf_floor=fh, voiced=float(voiced.mean()), fric=float(run.mean()), speech=float(sp2.mean()))
