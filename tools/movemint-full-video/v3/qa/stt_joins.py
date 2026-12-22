import glob, sys, subprocess, numpy as np
from faster_whisper import WhisperModel
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
src = sys.argv[1]; times = [float(x) for x in sys.argv[2:]]
X = load(src)
for name in ('medium.en', 'small.en'):
    m = WhisperModel(name, device='cpu', compute_type='int8', cpu_threads=4)
    for t in times:
        a = X[int((t - 2.2) * 16000):int((t + 2.0) * 16000)]
        segs, _ = m.transcribe(a, beam_size=5, word_timestamps=True, language='en', condition_on_previous_text=False)
        print(f'{name:9s} {t:7.2f}', ' '.join(f"{w.word.strip()}@{t - 2.2 + w.start:.2f}({w.probability:.2f})" for s in segs for w in s.words), flush=True)
