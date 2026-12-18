"""Frames for the stage: every AI shot as 1080x1920 JPEGs at its own frame rate (24 fps), and stage/data.js.
python3 tools/parity-game/prep.py WORK   (WORK holds a.mp4 ... f.mp4 from HeyGen; frames go to WORK/frames/<shot>/)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.abspath(sys.argv[1])
SHOTS = ['a', 'b', 'c', 'd', 'e', 'f', 's1']   # s1: HeyGen Video 1's test shot, the ball in the air (its first 1.5 s only)
data = {}
for k in SHOTS:
    src = os.path.join(WORK, k + '.mp4')
    if not os.path.exists(src): print('missing', k); continue
    out = os.path.join(WORK, 'frames', k); os.makedirs(out, exist_ok=True)
    if not os.path.exists(os.path.join(out, '0001.jpg')):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf',
                        'scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920',
                        '-q:v', '2', os.path.join(out, '%04d.jpg')], check=True)
    fps = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                                   '-of', 'csv=p=0', src]).decode().strip()
    n, d = fps.split('/')
    data[k] = {'dir': 'file://' + out + '/', 'n': len([f for f in os.listdir(out) if f.endswith('.jpg')]), 'fps': int(n) / int(d)}
    print(k, data[k]['n'], 'frames at', data[k]['fps'])
open(os.path.join(HERE, 'stage', 'data.js'), 'w').write('window.CLIP = ' + json.dumps(data) + ';\n')
