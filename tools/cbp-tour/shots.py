"""The ClickBaitPays site tour's shot list: what the phone screen does, tied to MTG's words (it re-times itself to the real voice).

  python3 shots.py TIMELINE.json OUT_screen.json

Output (all times in video seconds), the same format as tools/site-tour/shots.py:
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


def go(t, url):
    pages.append({'t': t, 'url': url}); sc(t, 0, 0, 0); zm(t, 1, dur=0)


# ---- the home page (clickbaitpaysus.com): the promise, the welcome video, two buttons, the bottom bar
t_in = T('start', -0.6)
go(t_in, '/')
ring(cue('hero', 'promise'), cue('hero', 'just', d=-0.1), '#hero-h', pad=6)
ring(cue('hero', 'welcome'), cue('hero', 'then', d=-0.1), '.hero .vplay', pad=4)
sc(cue('hero', 'then', d=-0.1), '.hero a.btn-join', 330, 0.9)
ring(cue('hero', 'join'), cue('hero', 'and', d=-0.1), '.hero a.btn-join', pad=5)
ring(cue('hero', 'compensation'), E('hero', 0.4), '.hero a.btn-dash', pad=5)
ring(cue('bar', 'bottom'), cue('bar', 'home', d=-0.1), '.qbar', pad=2)
BAR = [('home', 1), ('videos', 1), ('join', 1), ('plan', 1), ('menu', 1)]
for k, (w, n) in enumerate(BAR):
    t1 = cue('bar', *BAR[k + 1]) - 0.05 if k < 4 else E('bar', 0.5)
    ring(cue('bar', w, n), t1, '.qbar .qb', k, pad=1)

# ---- scroll down the home page
sc(cue('scroll', 'promote'), 'section.flow', 70, 1.2)
sc(cue('scroll', 'moves'), {'sel': 'section.flow h3', 'i': 0}, 250, 1.1)
sc(cue('scroll', 'videos'), 'section.more', 70, 1.1)
sc(cue('scroll', 'back'), {'sel': 'section.more .vplay', 'i': 1}, 260, 1.0)
sc(cue('scroll', 'story'), 'section.proof', 90, 1.1)
sc(cue('scroll', 'streams'), 'section.sband', 90, 1.0)

# ---- Up and Down
ring(cue('updown', 'two'), cue('updown', 'down', d=-0.1), '.ud-b.on', pad=4)
tap(cue('updown', 'down'), '.ud-b', 1)
sc(cue('updown', 'down', d=0.15), 'section.dband', 70, 0.9)
sc(cue('updown', 'bottom', d=0.1), 'bottom', 0, 1.1)
ring(cue('updown', 'up', d=-0.5), cue('updown', 'up', d=0.1), '.ud-b', 0, pad=4)
tap(cue('updown', 'up', d=0.1), '.ud-b', 0)
sc(cue('updown', 'up', d=0.25), 0, 0, 1.4)

# ---- open the dashboard from the top bar
ring(cue('dash', 'tap'), cue('dash', 'top', d=0.1), 'header.top a.btn-dash', pad=4)
zm(cue('dash', 'tap', d=-0.2), 1.4, 390, 0, 0.7)
t_dash = cue('dash', 'top', d=0.15)
tap(t_dash, 'header.top a.btn-dash')
go(round(t_dash + 0.35, 3), '/dashboard/')

# ---- the dashboard: one topic per page, the arrows and the counter, the first four pages, every topic
ring(cue('board', 'dashboard'), cue('board', 'these', d=-0.1), 'header.phead h1', pad=6)
zm(cue('board', 'arrows', d=-0.2), 1.45, 390, 60, 0.7)
ring(cue('board', 'arrows'), cue('board', 'counter', d=-0.1), '.parr', pad=4)
ring(cue('board', 'counter'), E('board', 0.3), '.parr .pc', pad=6)
zm(E('board', 0.3), 1, dur=0.6)
sc(cue('first', 'begin'), '.sbox', 120, 1.1)
ring(cue('first', 'these'), E('first', 0.4), '.sbox', pad=5)
sc(cue('topics', 'below'), '#topics', 70, 1.1)
ring(cue('topics', 'groups'), cue('topics', 'big', d=-0.1), '.tgroup h3', 0, pad=6)
ring(cue('topics', 'big'), E('topics', 0.4), '.tgroup .tile', 0, pad=4)

# ---- the menu
ring(cue('menu', 'menu', 2), cue('menu', 'or', d=-0.05), '.md-menu', pad=5)
zm(cue('menu', 'menu', 2, -0.2), 1.45, 0, 0, 0.7)
zm(cue('menu', 'or', d=-0.1), 1.35, 390, 644, 0.6)
ring(cue('menu', 'menu', 3), cue('menu', 'and', d=-0.05), '.qbar .qb', 4, pad=1)
zm(cue('menu', 'and', d=-0.1), 1, dur=0.6)
tap(cue('menu', 'slides', d=-0.35), '.md-menu')
drawer.append({'t': cue('menu', 'slides', d=-0.25), 'open': True, 'dur': 0.5})
sd(T('menu'), 0, 0, 0)

# ---- the groups in the menu, then More From MTG, Get This Website and Member Login
L = '.md-side .md-label'
ring(cue('groups', 'start'), cue('groups', 'then', 1, -0.05), L, 0, pad=6)
sd(cue('groups', 'levels', d=-0.3), {'sel': L, 'i': 1}, 12, 0.8)
ring(cue('groups', 'levels'), cue('groups', 'calculator', d=-0.05), L, 1, pad=6)
ring(cue('groups', 'calculator'), cue('groups', 'every', d=-0.05), '.md-side a.md-nav[href="/calculator/"]', pad=3)
ring(cue('groups', 'every'), cue('groups', 'then', 2, -0.05), L, 2, pad=6)
sd(cue('groups', 'then', 2, -0.2), {'sel': L, 'i': 3}, 12, 0.8)
ring(cue('groups', 'tutorials'), cue('groups', 'help', d=-0.05), L, 3, pad=6)
sd(cue('groups', 'help', d=-0.3), {'sel': L, 'i': 4}, 12, 0.8)
ring(cue('groups', 'help'), E('groups', 0.3), L, 4, pad=6)
sd(T('more', -0.3), {'sel': L, 'i': 5}, 12, 0.8)
ring(T('more'), cue('more', 'if', d=-0.05), L, 5, pad=6)
t0, t1 = cue('more', 'if'), E('more', 0.2)
for k in range(6):
    a = t0 + (t1 - t0) * k / 6
    ring(round(a, 3), round(a + (t1 - t0) / 6 - 0.04, 3), '.md-side a.md-nav.ext', k, pad=3)
sd(T('copy', -0.3), 'bottom', 0, 0.9)
ring(cue('copy', 'get'), E('copy', 0.3), '.md-bot a.sbtn.gold', pad=4)
ring(cue('login', 'member'), E('login', 0.3), '.md-bot a.sbtn', 0, pad=4)

# ---- tap a menu item: the menu closes and the page opens
sd(cue('tap', 'tap'), {'sel': L, 'i': 0}, 12, 0.9)
ring(cue('tap', 'try'), E('tap', 0.55), '.md-side a.md-nav.gold', pad=3)
t_tap = E('tap', 0.6)
tap(t_tap, '.md-side a.md-nav.gold')
drawer.append({'t': round(t_tap + 0.15, 3), 'open': False, 'dur': 0.45})
go(round(t_tap + 0.45, 3), '/dashboard/compensation-plan/')

# ---- every page works the same way; good to know: any level, up to 3 campaigns, staggering
ring(cue('page', 'video'), cue('page', 'key', d=-0.1), 'figure.vid', 0, pad=4)
sc(cue('page', 'key', d=-0.1), {'sel': 'main section h2', 'i': 0}, 90, 1.0)
ring(cue('page', 'key'), cue('page', 'next', d=-0.1), 'main section h2', 0, pad=6)
sc(cue('page', 'next', d=-0.15), '.pager', 330, 1.3)
ring(cue('page', 'next', d=0.2), E('page', 0.4), '.pager .pg.next', pad=4)
sc(cue('good', 'level'), {'sel': 'main section h2', 'i': 1}, 90, 1.2)
sc(cue('good', 'this'), {'sel': 'figure.vid', 'i': 1}, 170, 1.2)
ring(cue('good', 'staggering', d=-0.3), E('good', 0.3), 'figure.vid', 1, pad=4)

# ---- Join Free, then the little house: home from anywhere
ring(cue('join', 'join'), cue('join', 'invited', d=-0.1), '.md-top .md-join', pad=4)
zm(cue('join', 'join', d=-0.25), 1.45, 390, 0, 0.7)
zm(cue('join', 'invited', d=-0.1), 1, dur=0.6)
ring(cue('home', 'little'), cue('home', 'brings', d=0.1), '.md-top .md-home', pad=4)
zm(cue('home', 'little', d=-0.2), 1.45, 390, 0, 0.7)
tap(cue('home', 'brings', d=0.1), '.md-top .md-home')
go(cue('home', 'brings', d=0.45), '/')

span = [t_in, round(E('home') + 0.8, 3)]
for k in ('scroll', 'side', 'rings', 'taps', 'zoom'):
    locals()[k].sort(key=lambda a: a.get('t', a.get('t0')))
json.dump({'span': span, 'pages': pages, 'scroll': scroll, 'side': side, 'drawer': drawer, 'rings': rings, 'taps': taps, 'zoom': zoom},
          open(sys.argv[2], 'w'), indent=1)
print('screen', span, 'pages', len(pages), 'scroll', len(scroll), 'rings', len(rings), 'taps', len(taps))
