import re, sys
def t(s): h, m, x = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(x)
ev = []
for L in open(sys.argv[1] if len(sys.argv) > 1 else 'v2/captions.ass'):
    if not L.startswith('Dialogue:'): continue
    p = L.split(',', 9); a, b = t(p[1]), t(p[2]); txt = p[9]
    words = re.findall(r'\{([^}]*)\}([^{]+)', txt)
    ons = []
    for tags, w in words:
        m = re.search(r'\\t\((\d+),(\d+),\\alpha&H00&\)', tags); on = a + (int(m.group(1)) / 1000 if m else 0)
        calm = 'fscy55' not in tags; ons.append((on, w.strip(), calm))
    ev.append((a, b, ons))
vis = [(round(b - on, 3), w, round(on, 2), calm) for a, b, ons in ev for on, w, calm in ons]
fr = lambda x: int(x * 30 + 1e-6)
print('events', len(ev), '| words', len(vis))
for lim in (0.034, 0.067, 0.1, 0.134, 0.2):
    print(f'  visible < {lim:.3f}s:', sum(v[0] < lim for v in vis))
print('  <=0.1 s:', sorted([v for v in vis if v[0] <= 0.1])[:30])
gaps = [(round(ev[i][1], 2), round(ev[i + 1][0] - ev[i][1], 2)) for i in range(len(ev) - 1) if ev[i + 1][0] - ev[i][1] > 0.001]
print('blank gaps', len(gaps), [g for g in gaps if g[1] < 1.0])
short = [(round(a, 2), round(b - a, 2), ' '.join(w for _, w, _ in ons)) for a, b, ons in ev if b - a < 0.3]
print('lines under 0.3 s', short)
