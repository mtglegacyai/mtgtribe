"""The sign-in background (MTG, 22 Dec 2026, with a recording of Parity's own sign-in screen: "use the exact same background on my Parity
page ... the same background and the same colors, not everything else ... show me the preview"). A PREVIEW until he says yes: build.py
applies it only with PARITY_THEME set. It swaps the slate-teal for the sign-in screen's dark navy and the drawn sky for its moving
background (theme.css, theme.js). PARITY_THEME_BASE is where bg.mp4 and bg.webp are served from."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ON = bool(os.environ.get('PARITY_THEME'))
MARKET = os.environ.get('PARITY_THEME') == 'market'    # the fourth look: the Living Market, a real 3D scene (tools/parity/theme/market.py)
GAP = os.environ.get('PARITY_THEME') == 'gap'          # the third look: the story of the gap, drawn in code (theme-gap.*)
BASE = os.environ.get('PARITY_THEME_BASE', '/parity/img/theme/')

# the page's slate-teal, colour by colour, to the sign-in screen's navy (sampled from the recording: #040b17 top, #08121a, #08111e)
RGB = {(17,44,56): (17,31,52), (5,19,26): (7,14,27), (3,13,18): (4,10,22), (2,8,12): (2,6,14)}
HEX = {'#06141b': '#08111e', '#0b2430': '#0b1524', '#071821': '#08111e', '#050f15': '#040b17', '#04121a': '#050d19', '#09202a': '#0b1728',
       '#030d12': '#040b17', '#051219': '#060d19', '#091e28': '#0b1626', '#06161e': '#08111e', '#0a2230': '#0e1b30', '#0b2230': '#0e1b30',
       '#04131a': '#07101d'}


def colors(css):
    for (r, g, b), (R, G, B) in RGB.items(): css = css.replace(f'rgba({r},{g},{b},', f'rgba({R},{G},{B},')
    for old, new in HEX.items(): css = css.replace(old, new)
    return css


def read(name):
    s = open(os.path.join(HERE, name)).read()
    if name.endswith('.css'): s = re.sub(r'\s*\n\s*', '', re.sub(r'/\*.*?\*/', '', s, flags=re.S))
    return s


def apply(html):
    """The built page, in the sign-in screen's look."""
    head, style = html, read('theme-gap.css' if GAP else 'theme-market.css' if MARKET else 'theme.css')
    style = style.replace('BASE/', BASE)
    head, n1 = re.subn(r'(<style>@font-face\{font-family:Manrope.*?)(</style>)', lambda m: colors(m.group(1)) + style + m.group(2), head, count=1, flags=re.S)
    sky = (f'<div class="sky" aria-hidden="true"><video muted loop playsinline preload="none" disableremoteplayback '
           f'poster="{BASE}bg.webp" data-src="{BASE}bg.mp4"></video></div>')
    if MARKET:
        sky = (f'<div class="sky" aria-hidden="true"><video muted loop playsinline preload="none" disableremoteplayback '
               f'data-wide="{BASE}market-wide.mp4" data-tall="{BASE}market-tall.mp4"></video></div>')
    if GAP: sky = '<div class="sky" aria-hidden="true"><canvas></canvas></div>'     # its own canvas, drawn by theme-gap.js
    head, n2 = re.subn(r'<div class="sky" aria-hidden="true"><canvas></canvas></div>', sky, head)
    head = head.replace('<meta name="theme-color" content="#071821">', '<meta name="theme-color" content="#040b17">')
    assert n1 == 1 and n2 == 1, f'theme: the page changed ({n1}, {n2})'
    return head


def script():
    return read('theme-gap.js' if GAP else 'theme-market.js' if MARKET else 'theme.js')
