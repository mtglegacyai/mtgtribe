"""icons.js for the stage: brand icons (simple-icons 16.37.0, CC0) for the socials, Lucide 1.61.0 (ISC) line icons for the rest.
  python3 make_icons.py NPM_X_DIR stage/icons.js"""
import json, re, sys
X = sys.argv[1]
BRAND = ['tiktok', 'youtube', 'facebook', 'telegram', 'whatsapp']
LINE = ['house', 'menu', 'layout-dashboard', 'arrow-up', 'arrow-down', 'map', 'message-circle', 'play', 'pause', 'check', 'share-2', 'sparkles',
        'shield-check', 'pointer', 'heart', 'lock', 'refresh-cw', 'trophy', 'compass', 'search', 'map-pin', 'layers', 'users', 'chevron-right',
        'mouse-pointer-click', 'book-open', 'calculator', 'gauge', 'bookmark', 'rocket', 'thumbs-up', 'mic', 'list-checks', 'arrow-right']
out = {}
for n in BRAND:
    s = open(f'{X}/simple-icons-16.37.0/package/icons/{n}.svg').read()
    out[n] = {'t': 'b', 'd': re.search(r'<path d="([^"]+)"', s).group(1)}
for n in LINE:
    s = open(f'{X}/lucide-static-1.61.0/package/icons/{n}.svg').read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    out[n] = {'t': 'l', 'd': re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1).strip())}
open(sys.argv[2], 'w').write('window.ICONS=' + json.dumps(out) + ';\n')
print(len(out), 'icons')
