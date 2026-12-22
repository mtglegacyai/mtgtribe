# scenes.js = video 3's helpers + this video's pieces (_mid.js) + confetti + R (_r.js) + captions and pill (_tail.js)
import os
D = os.path.dirname(os.path.abspath(__file__)); r = lambda f: open(os.path.join(D, f)).read()
conf = r('_conf.js').replace('const BY=[1270,1100];', 'const BY=[1250,1305];')
open(os.path.join(D, 'scenes.js'), 'w').write(r('_head.js') + r('_helpers.js') + r('_mid.js') + conf + r('_r.js') + r('_tail.js'))
