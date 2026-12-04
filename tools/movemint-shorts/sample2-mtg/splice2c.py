# Sample 2c: one full calm render (full.mp4) with three short calm patches, joined on pauses or scene changes.
# Global frame g = time g/25 in the voice. Each piece: (file, first global frame, last global frame, frame offset in file).
# Patches are colour matched (LAB mean and spread) to the full render's frames next to the join, then each piece gets
# its own virtual camera (reframe.py 230 670). Output: ../mmshort3/stage/av/fNNNNN.jpg
import cv2, numpy as np, os, subprocess, shutil, sys
K = np.array([0.8, 0.45, 0.45], np.float32)   # full match on brightness would over-warm his skin: partial match
W = os.path.dirname(os.path.abspath(__file__))
END = sys.argv[1] if len(sys.argv) > 1 else 'endA.mp4'
P = [('full.mp4', 0, 919, 0), ('testB.mp4', 920, 1079, -920), ('full.mp4', 1080, 1276, 0)]
HOLD = 1222   # every take smiles from 48.9 s ("slash mint"): hold the calm frame 48.84 s, slow push-in, until the end card covers him
def frames(fn):
    cap = cv2.VideoCapture(os.path.join(W, fn)); out = []
    while True:
        ok, f = cap.read()
        if not ok: return out
        out.append(f)
full = frames('full.mp4')
# he smiles in the pause after "your keys" (36.4 to 36.8 s): frames 900 to 919 are his calm frames 900 to 908, slowed 2.5x
slow = frames('slowkeys.mp4'); full1 = full[:900] + slow[:20] + full[920:]; assert len(slow) >= 20
def stats(fs):
    l = np.concatenate([cv2.cvtColor(f, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)[::7] for f in fs])
    return l.mean(0), l.std(0)
seq = os.path.join(W, 'seq'); shutil.rmtree(seq, ignore_errors=True); os.makedirs(seq); n = 0
for k, (fn, g0, g1, off) in enumerate(P):
    src = (full1 if g0 == 0 else full) if fn == 'full.mp4' else frames(fn)
    idx = [min(len(src) - 1, max(0, g + off)) for g in range(g0, g1 + 1)]
    piece = [src[i] for i in idx]
    if fn != 'full.mp4':
        ref = [full[min(len(full) - 1, g)] for g in list(range(max(0, g0 - 12), g0)) + list(range(g1 + 1, min(len(full), g1 + 13)))]
        if not ref: ref = full[g0:g0 + 12]
        mine = piece[:12] + piece[-12:]
        (m1, s1), (m0, s0) = stats(ref), stats(mine)
        def fix(f):
            l = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)
            l = (l - m0) / np.maximum(s0, 1) * s1 + m1
            l = l * K + cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32) * (1 - K)
            return cv2.cvtColor(np.clip(l, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
        piece = [fix(f) for f in piece]
        print(fn, 'colour', np.round(m0, 1), '->', np.round(m1, 1))
    tmp = os.path.join(W, f'piece{k}.mp4')
    vw = cv2.VideoWriter(tmp + '.avi', cv2.VideoWriter_fourcc(*'MJPG'), 25, (1080, 1920))
    for f in piece: vw.write(f)
    vw.release()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp + '.avi', '-c:v', 'libx264', '-crf', '10', '-preset', 'fast', tmp], check=True)
    rd = os.path.join(W, f'r{k}'); shutil.rmtree(rd, ignore_errors=True)
    subprocess.run(['python3', os.path.join(W, 'reframe.py'), tmp, rd, '230', '670'], check=True)
    for f in sorted(os.listdir(rd)):
        n += 1; shutil.move(os.path.join(rd, f), os.path.join(seq, f'f{n:05d}.jpg'))
print('total', n)
base = cv2.imread(os.path.join(seq, f'f{HOLD:05d}.jpg'))
for g in range(HOLD + 1, n + 1):
    z = 1 + 0.045 * (g - HOLD) / (n - HOLD)
    M = cv2.getRotationMatrix2D((540, 670), 0, z)
    cv2.imwrite(os.path.join(seq, f'f{g:05d}.jpg'), cv2.warpAffine(base, M, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT), [cv2.IMWRITE_JPEG_QUALITY, 95])
av = os.path.join(W, '..', 'mmshort3', 'stage', 'av'); shutil.rmtree(av, ignore_errors=True); shutil.move(seq, av)
