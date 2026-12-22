"""The PRENET menu, on mtgtribe.com/prenet and its guide (MTG, 3 Dec 2026).

MTG: "I really, really liked how you designed the mint ... hamburger menu ... design a same menu for the prenet pages as well. Even on
the bigger screen, I want that clean hamburger menu, when tapped or clicked, it must display the same way as the one you designed for
my mtgtribe.com/mint page."

So: one menu button in the top bar on every screen size; it opens /mint's floating glass panel in PRENET's navy and gold: the parts as
a grid of icon tiles (the one you are reading glows gold), then the actions, the gold Claim button last. menu.css and menu.js are
inlined by build.py (the capture page) and guide.py (the guide). A tap outside, Escape or any choice closes it.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))

# icons (lucide, ISC licence): only the ones a page does not have yet are added to its sprite (no repeated ids)
ICONS = {
 'menu': '<line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/>',
 'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 'play': '<polygon points="6 3 20 12 6 21 6 3"/>',
 'book': '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
 'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
 'net': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
 'layers': '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
 'userplus': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6"/><path d="M22 11h-6"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'scale': '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
 'spark': '<path d="M9.94 14.06 4 20"/><path d="m14.5 4.5 1.4 3.1 3.1 1.4-3.1 1.4-1.4 3.1-1.4-3.1-3.1-1.4 3.1-1.4z"/><path d="M5 3v4"/><path d="M3 5h4"/>',
 'award': '<circle cx="12" cy="8" r="6"/><path d="M15.48 12.89 17 22l-5-3-5 3 1.52-9.11"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 'help': '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
 'chat': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 'grid': '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>',
 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'login': '<path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/><polyline points="10 17 15 12 10 7"/><line x1="15" x2="3" y1="12" y2="12"/>',
 'home': '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
}

def ic(name, cls=''): return f'<svg class="ic{(" " + cls) if cls else ""}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'

def sprite(page_sprite):
    """The page's own sprite plus the menu icons it does not have yet."""
    have = set(re.findall(r'id="i-([\w-]+)"', page_sprite))
    add = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                  f'stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items() if k not in have)
    assert '</defs>' in page_sprite
    return page_sprite.replace('</defs>', add + '</defs>', 1)

def button():
    return ('<button class="menu-b" type="button" aria-label="Menu" aria-expanded="false" aria-controls="drop">'
            f'{ic("menu", "i-open")}{ic("x", "i-close")}</button>')

EN_PAGE, DE_PAGE = '/prenet/what-is-prenet/', '/prenet/was-ist-prenet/'

def lang_switch(cur):
    """English | Deutsch (MTG, 11 Dec 2026: the German page one tap away). Words, not flag emojis: Windows shows flags as letters."""
    a = lambda h, code, t: f'<a href="{h}" hreflang="{code}" lang="{code}"' + (' aria-current="true"' if cur == code else '') + f'>{t}</a>'
    return (f'<p class="dlang" role="group" aria-label="Language, Sprache">{ic("globe")}'
            + a(EN_PAGE, 'en', 'English') + a(DE_PAGE, 'de', 'Deutsch') + '</p>')

def panel(head, tiles, actions, gold, wide=False, lang=None):
    """tiles and actions: (icon, label, attributes); gold: (label, attributes). A tile with data-s lights up for the part you read.
    lang ('en' or 'de'): the English | Deutsch switch at the top."""
    out, i = [], 0
    if lang: out.append(lang_switch(lang))
    out.append(f'<p class="dhead">{head}</p>')
    for icon, label, attrs in tiles:
        tag = 'button' if attrs.startswith('type=') else 'a'
        out.append(f'<{tag} class="dt" {attrs} style="--i:{i}">{ic(icon)}<span>{label}</span></{tag}>'); i += 1
    out.append('<p class="dhead">Take Action</p>')
    for icon, label, attrs in actions:
        m = re.match(r'class="([^"]*)"\s*', attrs)          # an extra class (wa: the WhatsApp green) joins the item's own
        cls, attrs = ('da ' + m.group(1), attrs[m.end():]) if m else ('da', attrs)
        out.append(f'<a class="{cls}" {attrs} style="--i:{i}">{ic(icon)}<span>{label}</span></a>'); i += 1
    label, attrs = gold
    tag = 'button' if attrs.startswith('type=') else 'a'
    out.append(f'<{tag} class="dgo" {attrs} style="--i:{i}"><span>{label}</span>{ic("arrow")}</{tag}>')
    return f'<nav class="drop{" c4" if wide else ""}" id="drop" aria-label="Menu">{"".join(out)}</nav>'

# ------------------------------------------------------------------ the bottom bar (MTG, 6 Dec 2026)
# "Like the Mint page ... 4 primary buttons ... the one at the center, I want it to link to my registration link ... sleek, clean,
# themed ... look and feel like a premium app." Four tabs and the raised gold Join Free in the middle, on both PRENET pages: phones and
# tablets a full-width bar, bigger screens a floating dock. Join Free opens PRENET's registration with MTG as sponsor (REF, his choice:
# straight to the registration page, not the form). The tab of the page or part you are in glows gold (menu.js).
REF = 'https://prenet.world/ref/mtg'
GUIDE = '/prenet/what-is-prenet/'

def dock(here, preview=False):
    """here: 'home' (the capture page) or 'guide'. On the guide, its tabs jump inside the page."""
    g = '' if here == 'guide' else GUIDE
    tabs = [('home', 'Home', '/prenet/', 'home'), ('book', 'Guide', (g or '') + '#intro', 'guide')]
    tabs2 = [('spark', 'Roadmap', g + '#next', 'next'), ('help', 'FAQ', g + '#faq', 'faq')]
    def tab(i, t, h, k): return f'<a href="{h}" data-k="{k}"{" class=\"on\" aria-current=\"page\"" if k == here else ""}>{ic(i)}<span>{t}</span></a>'
    blank = ' target="_blank"' if preview else ''
    go = (f'<a class="go" href="{REF}" rel="sponsored noopener"{blank} aria-label="Join PRENET free with MTG: opens PRENET\'s registration page">'
          f'<span class="disc">{ic("userplus")}</span><span>Join Free</span></a>')
    return (f'<nav class="dock" aria-label="Quick links">{"".join(tab(*t) for t in tabs)}{go}{"".join(tab(*t) for t in tabs2)}</nav>')

def css():
    s = open(os.path.join(HERE, 'menu.css')).read()
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    return re.sub(r'\s*\n\s*', '', s)

def js(): return open(os.path.join(HERE, 'menu.js')).read()
