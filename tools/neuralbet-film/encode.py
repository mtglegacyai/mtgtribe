#!/usr/bin/env python3
"""From the pictures to the films of one page: python3 tools/neuralbet-film/encode.py what FRAMES_DIR [wide-hd wide-lite wide-cover tall-hd tall-lite tall-cover | files]
Without the last words it makes everything; with them only those pieces (run several at once), then `files` writes the list.
FRAMES_DIR holds full_wide/, full_tall/, cov_wide/, cov_tall/ (render.js range). Writes neuralbet/media/what-is-neural-bet-explained-<shape>[-lite|-cover].mp4
(her voice inside, ready for the web), the covers in neuralbet/img/ and neuralbet/_build/voice/<page>.film.json, which build.py reads (addresses with a fingerprint)."""
import hashlib, json, os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); NB = ROOT + '/neuralbet'
PAGE = {'what': ('what-is-neural-bet-explained', 'what-is-neural-bet.mp3', [82.9, 96.8]),
        'how': ('how-neural-bet-works-explained', 'how-neural-bet-works.mp3', [67.0, 76.8667]),
        'team': ('who-is-behind-neural-bet-explained', 'who-is-behind-neural-bet.mp3', [59.5]),
        'app': ('how-the-neural-bet-app-works-explained', 'how-the-neural-bet-app-works.mp3', [57.55]),
        'track': ('neural-bet-daily-tracking-explained', 'neural-bet-daily-tracking.mp3', [62.0333]),
        'money': ('where-your-money-goes-in-neural-bet-explained', 'where-your-money-goes-in-neural-bet.mp3', [68.1333]),
        'io': ('how-neural-bet-deposits-and-withdrawals-work-explained', 'how-neural-bet-deposits-and-withdrawals-work.mp3', [73.7333])}
# the take in a film's file name: a new cut of a published film gets the next number, never the old name, or the live page would play it before MTG's OK (the storage is shared by the live website and the preview)
TAKE = {'what': '-2', 'how': '-2'}
page, F = sys.argv[1:3]; ONLY = sys.argv[3:]; name, voice, cuts = PAGE[page]; NT = name + TAKE.get(page, ''); M = NB + '/media/'; IMG = NB + '/img/'; os.makedirs(M, exist_ok=True)
run = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
X264 = lambda crf, lvl='4.1': ['-c:v', 'libx264', '-preset', os.environ.get('PRESET', 'slow'), '-profile:v', 'high', '-level', lvl, '-crf', str(crf), '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-x264-params', 'aq-mode=3:aq-strength=0.9:deblock=-1,-1', '-movflags', '+faststart']
VF = 'scale=%s:flags=lanczos:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p'
def film(shape, out, size, crf, rate, aud):
    run('-framerate', '30', '-i', f'{F}/full_{shape}/f%05d.jpg', '-i', f'{NB}/audio/{voice}', '-map', '0:v', '-map', '1:a', '-vf', VF % size, *X264(crf), '-maxrate', rate, '-bufsize', f'{int(rate[:-1]) * 2}k', '-g', '60', '-force_key_frames', ','.join(map(str, cuts)), '-c:a', 'aac', '-b:a', aud, '-ac', '1', '-shortest', M + out)
def cover(shape, out, size):                                                         # 7 seconds, the last one melts into the first: 6 seconds that begin again without a seam
    run('-framerate', '30', '-i', f'{F}/cov_{shape}/f%05d.jpg', '-filter_complex', f'[0]split[a][b];[a]trim=0:6,setpts=PTS-STARTPTS[a1];[b]trim=6:7,setpts=PTS-STARTPTS,format=yuva444p,fade=t=out:st=0:d=1:alpha=1[b1];[a1][b1]overlay=eof_action=pass,{VF % size}[v]', '-map', '[v]', '-an', *X264(25), '-g', '90', M + out)
    run('-i', M + out, '-frames:v', '1', '-quality', '84', IMG + out.replace('-cover.mp4', '-cover.webp'))
# s: a screen that shows fewer real dots than this gets the light film, every other one the full film (and a slow connection always the light one)
S = {'wide': dict(w=1600, h=900, lite='960:540', s=700), 'tall': dict(w=1080, h=1350, lite='720:900', s=900)}
jobs = {}
for sh, o in S.items():
    jobs[sh + '-hd'] = (film, sh, f'{NT}-{sh}.mp4', f"{o['w']}:{o['h']}", 21, '5200k', '96k'); jobs[sh + '-lite'] = (film, sh, f'{NT}-{sh}-lite.mp4', o['lite'], 26, '1100k', '64k'); jobs[sh + '-cover'] = (cover, sh, f'{name}-{sh}-cover.mp4', f"{o['w'] * 4 // 5 // 2 * 2}:{o['h'] * 4 // 5 // 2 * 2}")
for j in [x for x in jobs if not ONLY or x in ONLY]: jobs[j][0](*jobs[j][1:]); print(j, flush=True)
if ONLY and 'files' not in ONLY: sys.exit()
run('-i', f'{F}/cov_wide/f00000.jpg', '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '3', IMG + name + '-cover-1280.jpg')
md = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest()[:8]; out = {}
for sh, o in S.items():
    out[sh] = dict(w=o['w'], h=o['h'], s=o['s'], poster=f'{name}-{sh}-cover.webp?v=' + md(f'{IMG}{name}-{sh}-cover.webp'), **{k: f'{n}-{sh}{x}.mp4?v=' + md(f'{M}{n}-{sh}{x}.mp4') for k, n, x in (('hd', NT, ''), ('lite', NT, '-lite'), ('cover', name, '-cover'))})
json.dump(out, open(f'{NB}/_build/voice/{page}.film.json', 'w'), indent=1)
for f in sorted(os.listdir(M)) + sorted(os.listdir(IMG)):
    if f.startswith(name): p = (M if f.endswith('mp4') else IMG) + f; print(f'{f:58}{os.path.getsize(p) / 1e6:7.2f} MB')
