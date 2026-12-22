# Checks on the finished clip: speech-to-text (every line heard, nothing clipped), loudness, length, and a contact sheet
# of frames at the key words.
import json, subprocess, sys, re
import numpy as np
from PIL import Image
F = 'movemint-founder-clip2.mp4'
d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', F], capture_output=True, text=True).stdout)
print('length', round(d, 2), 's')
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', F, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
from faster_whisper import WhisperModel
m = WhisperModel('medium.en', device='cpu', compute_type='int8', cpu_threads=4)
segs, _ = m.transcribe(a, beam_size=5, condition_on_previous_text=False)
txt = ' '.join(s.text.strip() for s in segs); print('heard:', txt)
out = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', F, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('loudness', re.findall(r'I:\s+(-?[\d.]+) LUFS', out)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', out)[-1])
ts = [0, 1.5, 2.6, 4.2, 7.0, 10.5, 12.0, 13.6, 15.8, 17.9, 19.6, 22.6, 24.0, 25.0, 26.8, 29.0, 31.0, 32.4, 34.8, 38.3, 40.5, 44.6]
ims = []
for t in ts:
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', F, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    import io; ims.append(Image.open(io.BytesIO(r)).convert('RGB').resize((360, 640)))
s = Image.new('RGB', (7 * 366, 4 * 646), 'white')
for i, im in enumerate(ims): s.paste(im, ((i % 7) * 366, (i // 7) * 646))
s.save('qa_sheet.jpg', quality=86); print('sheet qa_sheet.jpg', ts)
