"""The shot list: what the phone screen does, tied to MTG's words (so it re-times itself to the real voice).

  python3 shots.py TIMELINE.json OUT_screen.json

Output (all times in video seconds):
  pages   [{t, url}]                          page loads (the address bar in the video shows the url)
  scroll  [{t, to, off, dur}]                 window scroll: to = css selector, number, 'bottom' or {'sel','i'}
  side    [{t, to, off, dur}]                 the menu's own scroll (inside .md-side)
  drawer  [{t, open, dur}]                    the menu sliding in (open) or out
  rings   [{t0, t1, sel, i, pad}]             a lime ring around an element (the recorder measures it on every frame)
  taps    [{t, sel, i}]                       a tap: ripple and click sound, at the element's centre
  zoom    [{t, s, x, y, dur}]                 the video's camera on the phone screen (1 = whole screen; x, y in css px)
  span    [t0, t1]                            when the phone screen is on screen"""
import json, re, sys

TL = json.load(open(sys.argv[1]))
P = {p['id']: p for p in TL['paras']}


def norm(w):
    return re.sub(r'[^\w\']', '', w).lower()


def cue(pid, word, n=1, d=0.0):
    """time of the n-th word in paragraph pid that starts with `word`"""
    k = 0
    for w in P[pid]['words']:
        if norm(w['w']).startswith(word.lower()):
            k += 1
            if k == n:
                return round(w['t0'] + d, 3)
    raise KeyError((pid, word, n))


def T(pid, d=0.0): return round(P[pid]['t0'] + d, 3)
def E(pid, d=0.0): return round(P[pid]['t1'] + d, 3)


pages, scroll, side, drawer, rings, taps, zoom = [], [], [], [], [], [], []
HDR = 76     # room for the site's own top bar


def sc(t, to, off=HDR, dur=1.0, i=0): scroll.append({'t': t, 'to': to, 'i': i, 'off': off, 'dur': dur})
def sd(t, to, off=10, dur=0.7, i=0): side.append({'t': t, 'to': to, 'i': i, 'off': off, 'dur': dur})
def ring(t0, t1, sel, i=0, pad=6): rings.append({'t0': t0, 't1': t1, 'sel': sel, 'i': i, 'pad': pad})
def tap(t, sel, i=0): taps.append({'t': t, 'sel': sel, 'i': i})
def zm(t, s, x=195, y=345, dur=0.8): zoom.append({'t': t, 's': s, 'x': x, 'y': y, 'dur': dur})


t_in = T('start', -0.6)
pages.append({'t': t_in, 'url': '/'})
sc(t_in, 0, 0, 0)
zm(t_in, 1, dur=0)

# ---- the home page: two big buttons, the invite, the bottom bar
ring(cue('hero', 'enter'), cue('hero', 'join', d=-0.1), '.hero a.btn-gold', pad=5)
ring(cue('hero', 'join'), cue('hero', 'and', d=-0.1), '.hero a[href="/group/"]', pad=5)
ring(cue('hero', 'invite'), E('hero', 0.5), '.hero [data-invite]', pad=5)
zm(cue('hero', 'right'), 1.18, 195, 470, 0.9)
zm(E('hero', 0.3), 1, dur=0.7)
ring(cue('bar', 'bottom'), cue('bar', 'home', d=-0.1), '#tbar', pad=2)
for k, (w, n) in enumerate([('home', 1), ('streams', 1), ('join', 1), ('invite', 1), ('dashboard', 1)]):
    t0 = cue('bar', w, n)
    nxt = [('streams', 1), ('join', 1), ('invite', 1), ('dashboard', 1)]
    t1 = cue('bar', *nxt[k]) - 0.05 if k < 4 else E('bar', 0.5)
    ring(t0, t1, '#tbar .tb', k, pad=1)

# ---- scroll down the home page
sc(cue('scroll', 'works'), '#code', 0, 1.2)
sc(cue('scroll', 'engine'), '#engine', 0, 1.2)
sc(cue('scroll', 'price'), '#cc-live', 0, 1.1)
sc(cue('scroll', 'me'), '#mtg', 0, 1.1)

# ---- Up and Down
ring(cue('updown', 'gold'), cue('updown', 'down', d=-0.1), '.mtg-dn', pad=4)
tap(cue('updown', 'down'), '.mtg-dn')
sc(cue('updown', 'down', d=0.15), '#lead', 0, 0.9)
tap(cue('updown', 'bottom'), '.mtg-dn')
sc(cue('updown', 'bottom', d=0.15), 'bottom', 0, 1.0)
ring(cue('updown', 'links'), cue('updown', 'up', d=-0.1), 'footer .flinks', pad=6)
ring(cue('updown', 'up', d=-0.5), cue('updown', 'up', d=0.1), '#totop', pad=4)
tap(cue('updown', 'up', d=0.1), '#totop')
sc(cue('updown', 'up', d=0.25), 0, 0, 1.4)

# ---- open the dashboard from the bottom bar
ring(cue('dash', 'tap'), cue('dash', 'dashboard', 2, -0.05), '#tbar .tb', 4, pad=1)
zm(cue('dash', 'tap', d=-0.2), 1.35, 390, 644, 0.7)
t_dash = cue('dash', 'dashboard', 2)
tap(t_dash, '#tbar .tb', 4)
pages.append({'t': round(t_dash + 0.35, 3), 'url': '/dashboard/'})
zm(round(t_dash + 0.35, 3), 1, dur=0)
sc(round(t_dash + 0.35, 3), 0, 0, 0)
ring(cue('dash', 'command'), E('dash', 0.4), '#w-h', pad=8)

# ---- the menu
ring(cue('menu', 'three'), cue('menu', 'or', d=-0.05), '.md-menu', pad=5)
zm(cue('menu', 'three', d=-0.2), 1.45, 0, 0, 0.7)
zm(cue('menu', 'or', d=-0.1), 1.35, 390, 644, 0.6)
ring(cue('menu', 'menu', 2), cue('menu', 'and', 2, -0.05), '#tb-menu', pad=1)
zm(cue('menu', 'and', 2, -0.1), 1, dur=0.6)
tap(cue('menu', 'slides', d=-0.35), '.md-menu')
drawer.append({'t': cue('menu', 'slides', d=-0.25), 'open': True, 'dur': 0.5})
sd(T('menu'), 0, 0, 0)

# ---- the groups in the menu
L = '.md-side .md-label'
ring(cue('groups', 'command'), cue('groups', 'then', 1, -0.05), L, 0, pad=6)
sd(cue('groups', 'income', d=-0.2), {'sel': L, 'i': 1}, 12, 0.8)
ring(cue('groups', 'income'), cue('groups', 'then', 2, -0.05), L, 1, pad=6)
sd(cue('groups', 'crypto', d=-0.2), {'sel': L, 'i': 2}, 12, 0.8)
ring(cue('groups', 'crypto'), cue('groups', 'tutorials', d=-0.05), L, 2, pad=6)
sd(cue('groups', 'tutorials', d=-0.2), {'sel': L, 'i': 3}, 12, 0.6)
ring(cue('groups', 'tutorials'), cue('groups', 'my', d=-0.05), L, 3, pad=6)
sd(cue('groups', 'websites', d=-0.4), {'sel': L, 'i': 4}, 12, 0.7)
ring(cue('groups', 'websites'), cue('groups', 'go', d=-0.05), L, 4, pad=6)
ring(cue('groups', 'go'), cue('groups', 'our', d=-0.05), '.md-bot .md-home', pad=4)
ring(cue('groups', 'whatsapp'), cue('groups', 'and', 3, -0.05), '.md-bot a[href="/group/"]', pad=4)
ring(cue('groups', 'socials'), E('groups', 0.5), '.md-bot .row', pad=5)

# ---- tap a menu item: the menu closes and the page goes there
sd(cue('tap', 'tap'), {'sel': L, 'i': 1}, 12, 0.8)
ring(cue('tap', 'try'), E('tap', 0.55), '.md-side a[href="#bellver"]', pad=3)
t_tap = E('tap', 0.6)
tap(t_tap, '.md-side a[href="#bellver"]')
drawer.append({'t': round(t_tap + 0.15, 3), 'open': False, 'dur': 0.45})
sc(round(t_tap + 0.35, 3), '#bellver', 70, 1.1)

# ---- the streams, and why they can change
sc(cue('streams', 'these', d=-0.1), '#streams', 70, 1.0)
ring(cue('streams', 'ranked'), cue('streams', 'each', d=-0.1), '.sstack', pad=6)
sc(cue('streams', 'each', d=-0.1), '#bellver', 70, 1.0)
ring(cue('streams', 'guide'), cue('streams', 'join', d=-0.1), '#bellver .acts a', 0, pad=4)
ring(cue('streams', 'join'), E('streams', 0.4), '#bellver .acts a', 1, pad=4)
sc(cue('change', 'these', d=-0.2), '.sstack', 90, 1.0)
ring(cue('change', 'if'), E('change2', 0.3), '.policy', pad=6)

# ---- the rest of the dashboard, top to bottom
sc(cue('down1', 'wealth'), '#engine', 70, 1.1)
sc(cue('down1', 'portfolio'), '#portfolio', 70, 1.1)
sc(cue('down1', 'live'), '#market', 70, 1.1)
sc(cue('down2', 'tribe'), '#path', 70, 1.1)
sc(cue('down2', 'tutorial'), '#learn', 70, 1.1)
sc(cue('down2', 'tool'), '#tools', 70, 1.1)
sc(cue('ask', 'questions', d=-0.2), '#talk', 220, 1.1)
ring(cue('ask', 'tap'), E('ask', 0.4), '#talk a', pad=5)

# ---- Go Home, from anywhere
ring(cue('home', 'go'), cue('home', 'brings', d=0.1), '.md-top .md-home', pad=4)
zm(cue('home', 'go', d=-0.2), 1.45, 390, 0, 0.7)
tap(cue('home', 'brings', d=0.1), '.md-top .md-home')
t_home = cue('home', 'brings', d=0.45)
pages.append({'t': t_home, 'url': '/'})
sc(t_home, 0, 0, 0)
zm(t_home, 1, dur=0)

span = [t_in, round(E('home') + 0.8, 3)]
for k in ('scroll', 'side', 'rings', 'taps', 'zoom'):
    locals()[k].sort(key=lambda a: a.get('t', a.get('t0')))
json.dump({'span': span, 'pages': pages, 'scroll': scroll, 'side': side, 'drawer': drawer, 'rings': rings, 'taps': taps, 'zoom': zoom},
          open(sys.argv[2], 'w'), indent=1)
print('screen', span, 'pages', len(pages), 'scroll', len(scroll), 'rings', len(rings), 'taps', len(taps))
