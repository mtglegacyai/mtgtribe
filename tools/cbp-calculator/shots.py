"""The calculator tutorial's shot list: what the phone does, tied to MTG's words (it re-times itself to the real voice).

  python3 shots.py TIMELINE.json OUT_screen.json

Same format as tools/cbp-tour/shots.py, plus
  sets   [{t, lvl?, first?, n?, date?}]   the calculator's answers from time t on (record.js applies them, the taps only show them)
  hide   [[t0, t1]]                       the phone is covered by a full-screen scene (Did you know, the staggering grid ...)
The calculator's "today" is fixed at Monday 4 January 2027 (DAY0), so a re-take gives the same picture whenever it is filmed."""
import json, re, sys

TL = json.load(open(sys.argv[1]))
P = {p['id']: p for p in TL['paras']}
DAY0, DAY7, DAY14 = '2027-01-04', '2027-01-11', '2027-01-18'


def norm(w):
    return re.sub(r'[^\w\']', '', w).lower()


def cue(pid, word, n=1, d=0.0):
    k = 0
    for w in P[pid]['words']:
        if norm(w['w']).startswith(word.lower()):
            k += 1
            if k == n:
                return round(w['t0'] + d, 3)
    raise KeyError((pid, word, n))


def T(pid, d=0.0): return round(P[pid]['t0'] + d, 3)
def E(pid, d=0.0): return round(P[pid]['t1'] + d, 3)


pages, scroll, side, drawer, rings, taps, zoom, sets, hide = [], [], [], [], [], [], [], [], []


def sc(t, to, off=70, dur=0.8, i=0): scroll.append({'t': round(t, 3), 'to': to, 'i': i, 'off': off, 'dur': dur})
def sd(t, to, off=10, dur=0.7, i=0): side.append({'t': round(t, 3), 'to': to, 'i': i, 'off': off, 'dur': dur})
def ring(t0, t1, sel, i=0, pad=6): rings.append({'t0': round(t0, 3), 't1': round(t1, 3), 'sel': sel, 'i': i, 'pad': pad})
def tap(t, sel, i=0): taps.append({'t': round(t, 3), 'sel': sel, 'i': i})
def zm(t, s, x=195, y=345, dur=0.8): zoom.append({'t': round(t, 3), 's': s, 'x': x, 'y': y, 'dur': dur})
def st(t, **k): sets.append({'t': round(t, 3), **k})


def go(t, url):
    pages.append({'t': round(t, 3), 'url': url}); sc(t, 0, 0, 0); zm(t, 1, dur=0)


LV, TOG, TILE = 'label.lv', 'label.tog', '.res .rtile'
CHIPS = ('fieldset.lvs', 70)          # the 7 level cards, all on screen
FORM = ('fieldset.opt', 64)          # question 2 (Yes / No), the campaigns and the date, all on screen
RES = ('.res', 70)                    # Pay today to the date tile


# ---- find it: the dashboard, Menu, Levels And Earnings, Calculator
t_in = T('find', -0.6)
go(t_in, '/dashboard/')
st(t_in, lvl=4, first=1, n=1, date=DAY0)
ring(cue('find', 'menu', d=-0.1), cue('find', 'under', d=-0.1), '.md-menu', pad=5)
zm(cue('find', 'menu', d=-0.3), 1.45, 0, 0, 0.6)
tap(cue('find', 'menu', d=0.25), '.md-menu')
zm(cue('find', 'menu', d=0.35), 1, dur=0.5)
drawer.append({'t': cue('find', 'menu', d=0.35), 'open': True, 'dur': 0.5})
L = '.md-side .md-label'
sd(T('find'), 0, 0, 0)
sd(cue('find', 'under', d=-0.2), {'sel': L, 'i': 1}, 12, 0.7)
ring(cue('find', 'levels'), cue('find', 'calculator', d=-0.05), L, 1, pad=6)
CALC = '.md-side a.md-nav[href="/calculator/"]'
ring(cue('find', 'calculator'), cue('find', 'calculator', d=0.75), CALC, pad=3)
t_tap = cue('find', 'calculator', d=0.55)
tap(t_tap, CALC)
drawer.append({'t': round(t_tap + 0.15, 3), 'open': False, 'dur': 0.4})
go(round(t_tap + 0.4, 3), '/calculator/')

# ---- the calculator, its four questions
ring(cue('here', 'here'), cue('here', 'free', d=-0.1), 'header.phead h1', pad=6)
ring(cue('here', 'free'), E('here', 0.3), 'header.phead .eye', pad=4)
sc(T('lvl', -0.5), *CHIPS)
ring(cue('lvl', 'choose'), cue('lvl', 'each', d=-0.1), 'fieldset.lvs legend', pad=6)
ring(cue('lvl', 'each'), cue('lvl', 'from', d=-0.1), 'fieldset.lvs', pad=4)
ring(cue('lvl', 'thirteen', d=-0.4), cue('lvl', 'all', d=-0.1), LV, 0, pad=3)
ring(cue('lvl', 'two', d=-0.4), cue('lvl', 'level', 4, -0.1), LV, 6, pad=3)
ring(cue('lvl', 'level', 4), E('lvl', 0.4), LV, 3, pad=3)

sc(T('first', -0.5), *FORM)
ring(T('first'), cue('first', 'activation', d=-0.1), 'fieldset.opt legend', pad=6)
ring(cue('first', 'yes'), cue('first', 'no', d=-0.1), TOG, 0, pad=3)
ring(cue('first', 'no'), E('first', 0.4), TOG, 1, pad=3)

ring(T('count'), cue('count', 'tap', d=-0.05), '.row2 .fld label', 0, pad=4)
ring(cue('count', 'tap'), cue('count', 'because', d=-0.1), '.step-in', pad=4)
tap(cue('count', 'plus', d=0.1), '[data-inc]'); st(cue('count', 'plus', d=0.15), n=2)
tap(cue('count', 'minus', d=0.15), '[data-dec]'); st(cue('count', 'minus', d=0.2), n=1)
ring(cue('count', 'because'), E('count', 0.4), '#c-n-h', pad=4)

ring(T('date'), cue('date', 'tap', d=-0.1), '#c-d', pad=4)
tap(cue('date', 'tap', d=0.1), '#c-d')
sc(T('reset', -0.4), '[data-reset]', 380, 0.6)
ring(cue('reset', 'reset', d=-0.1), E('reset', 0.4), '[data-reset]', pad=4)
tap(cue('reset', 'start', d=-0.1), '[data-reset]')

# ---- the results, Level 4, first campaign
sc(cue('res', 'scroll'), *RES, dur=1.0)
ring(cue('res', 'here'), E('res', 0.3), TILE, 0, pad=4)
ring(T('pay'), E('pay', 0.3), TILE, 0, pad=4)
ring(T('clicks'), E('clicks', 0.3), TILE, 1, pad=4)
ring(T('day'), E('day', 0.3), TILE, 2, pad=4)
ring(T('total'), E('total', 0.3), TILE, 3, pad=4)
ring(T('when'), E('when', 0.3), TILE, 4, pad=4)
sc(T('net', -0.5), {'sel': TILE, 'i': 5}, 250, 0.8)
ring(T('net'), E('net', 0.3), TILE, 5, pad=4)
ring(T('line'), E('line', 0.5), '.res .formula', pad=4)

# ---- did you know: the activation once per level
sc(T('dyk1', -0.4), *FORM)
ring(cue('dyk1', 'tap', d=-0.1), cue('dyk1', 'and', d=-0.1), TOG, 1, pad=3)
tap(cue('dyk1', 'tap', d=0.2), TOG, 1); st(cue('dyk1', 'tap', d=0.25), first=0)
sc(cue('dyk1', 'and', d=-0.2), *RES, dur=0.8)
ring(cue('dyk1', 'costs', d=-0.2), E('dyk1', 0.5), TILE, 0, pad=4)

# ---- every level, Level 1 to Level 7, as a first campaign
sc(T('levels', -0.2), *FORM)
ring(cue('levels', 'first', d=-0.1), E('levels', 0.2), TOG, 0, pad=3)
tap(cue('levels', 'activation', d=-0.2), TOG, 0); st(cue('levels', 'activation', d=-0.15), first=1)
for k in range(1, 8):
    pid = f'l{k}'
    prev = 'levels' if k == 1 else f'l{k - 1}'
    t_up = E(prev, 0.15)
    sc(t_up, *CHIPS, dur=0.45)
    t_tap = max(t_up + 0.5, T(pid, -0.15))
    tap(t_tap, LV, k - 1); st(t_tap + 0.05, lvl=k)
    ring(t_tap - 0.35, t_tap + 0.45, LV, k - 1, pad=3)
    sc(t_tap + 0.4, *RES, dur=0.55)
    ws = P[pid]['words']
    # the tiles light as each figure is said
    t_pay = ws[2]['t0'] if k != 7 else cue(pid, 'two')
    ring(t_pay - 0.1, cue(pid, 'clicks') - 0.4, TILE, 0, pad=4)
    ring(cue(pid, 'clicks') - 0.4, cue(pid, 'clicks') + 0.9, TILE, 1, pad=4)
    if k in (6, 7):
        ring(cue(pid, 'at') - 0.05, cue(pid, 'campaign') - 0.1, TILE, 2, pad=4)
        ring(cue(pid, 'campaign'), E(pid, 0.4), TILE, 3, pad=4)
    elif k != 4:
        ring(cue(pid, 'clicks') + 0.9, E(pid, 0.4), TILE, 3, pad=4)
hide.append([T('dyk2', -0.15), T('honest', -0.15)])

# ---- the honest note
sc(T('honest', -0.4), '.note', 120, 0.9)
ring(T('honest'), E('honest', 0.4), '.note', pad=4)

# ---- staggering: three Level 4 campaigns, a week apart
sc(T('stag', -0.3), *CHIPS)
ring(cue('stag', 'level', d=-0.2), E('stag', 0.3), LV, 3, pad=3)
tap(cue('stag', 'level', d=0.1), LV, 3); st(cue('stag', 'level', d=0.15), lvl=4, first=1, n=1, date=DAY0)
sc(T('s1', -0.3), *FORM)
ring(cue('s1', 'monday', d=-0.3), cue('s1', 'it', d=-0.1), '#c-d', pad=4)
ring(cue('s1', 'activation', d=-0.2), cue('s1', 'three', d=-0.5), TOG, 0, pad=3)
sc(cue('s1', 'three', d=-0.5), *RES, dur=0.6)
ring(cue('s1', 'three'), cue('s1', 'and', 2, -0.1), TILE, 0, pad=4)
ring(cue('s1', 'reaches'), E('s1', 0.4), TILE, 4, pad=4)

sc(T('s2', -0.3), *FORM)
ring(cue('s2', 'change'), cue('s2', 'tap', d=-0.1), '#c-d', pad=4)
tap(cue('s2', 'date', d=0.0), '#c-d'); st(cue('s2', 'date', d=0.2), date=DAY7)
ring(cue('s2', 'tap'), cue('s2', 'three', d=-0.5), TOG, 1, pad=3)
tap(cue('s2', 'no', d=0.1), TOG, 1); st(cue('s2', 'no', d=0.15), first=0)
sc(cue('s2', 'three', d=-0.5), *RES, dur=0.6)
ring(cue('s2', 'three'), cue('s2', 'and', 2, -0.1), TILE, 0, pad=4)
ring(cue('s2', 'its'), E('s2', 0.4), TILE, 4, pad=4)

sc(T('s3', -0.3), *FORM)
ring(T('s3'), cue('s3', 'three', d=-0.5), '#c-d', pad=4)
tap(cue('s3', 'monday', d=0.0), '#c-d'); st(cue('s3', 'monday', d=0.2), date=DAY14)
sc(cue('s3', 'three', d=-0.5), *RES, dur=0.6)
ring(cue('s3', 'three'), cue('s3', 'and', d=-0.1), TILE, 0, pad=4)
ring(cue('s3', 'its'), E('s3', 0.4), TILE, 4, pad=4)
hide.append([T('sres', -0.15), T('sall', -0.15)])

# ---- compare: all three on the first Monday
sc(T('sall', -0.3), *FORM)
ring(cue('sall', 'set'), cue('sall', 'tap', d=-0.1), '#c-d', pad=4)
st(cue('sall', 'back', d=0.1), date=DAY0); tap(cue('sall', 'back', d=0.0), '#c-d')
ring(cue('sall', 'tap'), cue('sall', 'and', d=-0.1), TOG, 0, pad=3)
tap(cue('sall', 'yes', d=0.05), TOG, 0); st(cue('sall', 'yes', d=0.1), first=1)
ring(cue('sall', 'plus', d=-0.1), cue('sall', 'nine', d=-0.5), '.step-in', pad=4)
tap(cue('sall', 'plus', d=0.15), '[data-inc]'); st(cue('sall', 'plus', d=0.2), n=2)
tap(cue('sall', '3', d=0.0), '[data-inc]'); st(cue('sall', '3', d=0.05), n=3)
sc(cue('sall', 'nine', d=-0.5), *RES, dur=0.6)
ring(cue('sall', 'nine'), cue('sall', '15', d=-0.1), TILE, 0, pad=4)
ring(cue('sall', '15'), cue('sall', 'campaign', d=-0.1), TILE, 1, pad=4)
ring(cue('sall', 'campaign'), cue('sall', 'date', 2, -1.1), TILE, 3, pad=4)
ring(cue('sall', 'date', 2, -1.0), E('sall', 0.4), TILE, 4, pad=4)
hide.append([T('sbest', -0.15), T('streams', -0.15)])

# ---- the end of the page: My Income Streams, Get This Website, Join
sc(T('streams', -0.6), '.endband', 70, 0.01)
ring(cue('streams', 'tap'), E('streams', 0.4), '.endband .eb-more', pad=4)
sc(T('copy', -0.2), '.endband .eb-own', 90, 0.9)
ring(T('copy'), E('copy', 0.3), '.endband .eb-own', pad=4)
ring(cue('copy', 'once', d=-0.2), E('copy', 0.3), '.endband .eb-own .btn-gold', pad=4)
sc(T('join', -0.3), '.endband .eb', 90, 0.9)
ring(cue('join', 'tap'), cue('join', 'invited', d=-0.1), '.endband a.btn-join', pad=4)
ring(cue('join', 'invited'), E('join', 0.5), '.endband .fair', pad=4)

span = [t_in, round(E('join') + 0.8, 3)]
for k in ('scroll', 'side', 'rings', 'taps', 'zoom', 'sets'):
    locals()[k].sort(key=lambda a: a.get('t', a.get('t0')))
json.dump({'span': span, 'pages': pages, 'scroll': scroll, 'side': side, 'drawer': drawer, 'rings': rings, 'taps': taps, 'zoom': zoom,
           'sets': sets, 'hide': hide}, open(sys.argv[2], 'w'), indent=1)
print('screen', span, 'pages', len(pages), 'scroll', len(scroll), 'rings', len(rings), 'taps', len(taps), 'sets', len(sets))
