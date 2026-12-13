"""Builds mtgtribe.com/prenet/what-is-prenet/: MTG's PRENET guide, the page that answers every search about PRENET (MTG, 3 Dec 2026).

python3 prenet/_build/guide.py                       writes prenet/what-is-prenet/index.html (build.py's sitemap step adds its entry)
PN_PREVIEW=1 python3 prenet/_build/guide.py <dir>    writes the private preview copy

MTG, 3 Dec 2026: "optimize the search engine optimization ... when people search for anything to do with prenet ... What is prenet?
How does prenet works? Is it a scam? ... outrank whatever else ... Google search results and AI search results ... optimize the videos".
The capture page (mtgtribe.com/prenet) stays ONE clean screen (MTG, 2 Dec 2026: never add sections, FAQs or long copy back), so the
answers live here, on their own page, and every button here leads to the capture page's form (/prenet/#claim).

How it is built to be found (the skill library's ai-search.md): every section is a question people type, answered in its first
sentence; facts are dated and sourced (the German company and trade mark registers, PRENET's back office, its official videos and
presentation); MTG's first-hand experience (registered 22 Nov 2026); PRENET's four longer official videos with key moments;
structured data for the article, the FAQ, the steps to join, both videos (with their moments) and the breadcrumb. Nothing hidden,
no keyword lists. PRENET's own rules apply to every line: never income, earnings or money (members who talk income can be excluded).
The total member count is left out (the capture page keeps MTG's 100,000+), and so is the managing director's name.
No em or en dashes anywhere."""
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B   # the capture page's helpers: a(), esc(), bar(), SPRITE, VIDEOS, REF, MEDIA
import menu as M    # the menu button and its glass panel, shared with the capture page (MTG, 3 Dec 2026: like /mint)

SITE, REF, MEDIA, esc, a = B.SITE, B.REF, B.MEDIA, B.esc, B.a
URL = SITE + '/prenet/what-is-prenet/'
CLAIM = '/prenet/#claim'
PDF = '/prenet/pdf/prenet-nex-presentation.pdf'   # PRENET's newest presentation, Infinite Worlds and NEX Generation Systems, 30 slides (MTG, 13 Dec 2026), made light for phones
PDF_OLD = '/prenet/pdf/prenet-business-presentation.pdf'   # the earlier business presentation, 23 slides (MTG, 3 Dec 2026)
LOGIN = 'https://prenet.world/login'                   # PRENET's official login page (members who already have an account)
PREVIEW = os.environ.get('PN_PREVIEW') == '1'
PUBLISHED = '2026-12-03'
MODIFIED = '2026-12-13'
CHECKED = '12 December 2026'
SHORT = '12 Dec 2026'
UPDATED = '13 December 2026'   # the visible Updated line: keep it in step with MODIFIED (Google compares the two)  # the badge: one line on a phone

TITLE = "What Is PRENET? A Member's Review: How It Works, Is It Legit"   # 'review' in the title (MTG, 11 Dec 2026: outrank PRENET reviews)
DESC = ("A PRENET member's review in plain words: what it is, how one free registration places you in four structures, "
        'who runs it, is it legit, and how to join free.')
OG_T = 'What Is PRENET? How it works, is it legit, how to join free'
OG_D = 'PRENET in plain words: one free registration, four structures, the company behind it, and the steps to join with MTG.'

# ------------------------------------------------------------------ the four videos on this page (PRENET's own, all 16:9)
# PRENET's 10:10 film "One Community. Infinite Worlds." (MTG, 8 Dec 2026: "put it in the perfect section") sits in #next, after the 4 Sleeping Giants: the roadmap shows the phases, the film shows the worlds.
# The 6:48 "What is Prenet" explainer (MTG, 6 Dec 2026: "insert it exactly where it will make sense") sits in #what, PRENET's own answer to the page's question.
# moments: (second, title) in this page's own words, from each video's transcript (Whisper, 3 Dec 2026)
VIDS = {
 'intro': dict(B.VIDEOS['intro'], fig='v-intro', uploaded=B.UPLOADED,
   name='What is PRENET? The official PRENET intro video (2:54)',
   desc=("PRENET's official intro: why networks start again with every new project, how one free registration places you in four "
         "structures (Matrix, Global Line, Unilevel and Binary), 32 languages, and the projects on the way, NEX Generation Systems and PAIOS."),
   moments=[(0, 'Why every new project makes you start again'), (20, 'PRENET, a pre-networking platform'),
            (54, 'Build once: a position designed to remain'), (63, 'Four structures: Matrix, Global Line, Unilevel, Binary'),
            (80, 'Global from day one, in 32 languages'), (96, 'You decide what you take part in'),
            (111, 'What comes next: NEX Generation Systems and PAIOS'), (133, 'New projects connect to the network'),
            (158, "Build once. Connect to what's next.")]),
 'what': dict(file='prenet-what-is-prenet.mp4', hd='prenet-what-is-prenet-1080p.mp4', cover='prenet-whatisprenet', d='6:48', iso='PT6M48S', sec=408,
   fig='v-what', uploaded='2026-12-06T19:00:00+02:00', t='What Is PRENET? The Official Explainer', bar='PRENET · What Is PRENET?',
   name='What is PRENET? The full official PRENET explainer (6:48)',
   desc=("PRENET's official explainer: why the old model makes you start again, PRENET's answer (community first, projects later), the four "
         "structures (Unilevel, Binary, Matrix, Global Powerline), how opt-in and mirroring connect new projects such as NEX Generation Systems, "
         "and why you build your community once."),
   moments=[(0, 'What is PRENET? A platform built around community'), (13, 'The old model: product first, network second'),
            (37, 'Three problems with starting again'), (61, 'PRENET changes the order: community first'),
            (79, 'Build individually, grow collectively'), (111, 'Four structures, starting with the Unilevel'),
            (133, 'The Binary: two main teams'), (145, 'The Matrix: three positions wide'),
            (168, 'The Global Powerline: one shared line'), (191, 'One community, projects connect on top'),
            (212, 'Opt-in: each person decides'), (239, 'Mirroring: a project builds on your structure'),
            (271, 'Example: NEX Generation Systems'), (317, 'Then another project may come'),
            (374, "Build once. Connect to what's next.")]),
 'worlds': dict(file='prenet-one-community-infinite-worlds.mp4', hd=None, cover='prenet-worlds', d='10:10', iso='PT10M10S', sec=610,
   fig='v-worlds', uploaded='2026-12-08T09:00:00+02:00', t='PRENET: One Community. Infinite Worlds. (Official Film)', bar='PRENET · Infinite Worlds',
   name='PRENET: One Community, Infinite Worlds. The official film of what is coming (10:10)',
   desc=("PRENET's official film: one global community and an expanding set of opt-in digital worlds, from NEX Generation's AI creative tools "
         "to learning, creative competitions, health and fitness, lifestyle, travel and gaming. You choose which worlds to enter, and your community "
         "stays connected, so you never start from zero."),
   moments=[(0, 'What if everything was one door away?'), (36, 'A community designed to move with change'),
            (64, 'Collective dynamics: a community that never sleeps'), (80, 'No compulsory purchases: connect, discover, grow'),
            (110, 'Independent digital worlds, and you choose'), (130, 'One opt-in, a new door opens'),
            (152, 'NEX Generation: create with AI from your phone'), (213, 'Where learning meets entertainment'),
            (294, 'The competition world'), (360, 'Health and fitness with an AI coach'),
            (398, 'Fashion, beauty and lifestyle'), (429, 'Travel, stadiums, festivals and gaming'),
            (504, 'New technologies, products and experiences'), (535, 'Together, a world without borders'),
            (577, 'One community. Infinite worlds.')]),
 'how': dict(file='prenet-how-it-works.mp4', hd=None, cover='prenet-howitworks', d='4:12', iso='PT4M12S', sec=252, fig='v-how',
   uploaded='2026-12-03T11:42:00+02:00', t='How PRENET Works: The Official Explainer', bar='PRENET · How It Works',
   name='How does PRENET work? The official PRENET explainer (4:12)',
   desc=("PRENET's official explainer: free registration, why the timing of your entry matters, one registration in four structures, "
         "one international community, how partner companies connect to the network, the back office, and the project areas to come."),
   moments=[(0, 'Community, network and shared buying power'), (10, 'Free registration, no fees'),
            (21, 'Why the timing of your entry matters'), (38, 'One registration, four structures'),
            (69, 'One international community'), (92, 'Companies come to the network'),
            (119, 'Partner companies are checked first'), (126, 'Your structure is carried into new projects'),
            (141, 'Your back office and your four positions'), (162, 'Project areas: AI, software, health, gaming, learning'),
            (183, 'What registering alone does and does not include'), (219, 'Build your community once'),
            (238, 'Get started for free')]),
}

def mmss(s): return f'{s // 60}:{s % 60:02d}'
def tc(t):
    """Every word capitalised, as on /mint (MTG, 28 Nov 2026); names and addresses (PRENET, PreNet, prenet.world) kept as they are."""
    return ' '.join(w if (w[:1].isupper() or not w[:1].isalpha() or '.' in w.rstrip('.?!,:')) else w[:1].upper() + w[1:] for w in t.split(' '))
for _v in VIDS.values(): _v['moments'] = [(s_, tc(t_)) for s_, t_ in _v['moments']]

# ------------------------------------------------------------------ icons (lucide, ISC licence), added to the capture page's sprite
MORE = {
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
 'chev': '<path d="m6 9 6 6 6-6"/>',
 'chl': '<path d="m15 18-6-6 6-6"/>',
 'chr': '<path d="m9 18 6-6-6-6"/>',
 'book': '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
 'spark': '<path d="M9.94 14.06 4 20"/><path d="m14.5 4.5 1.4 3.1 3.1 1.4-3.1 1.4-1.4 3.1-1.4-3.1-3.1-1.4 3.1-1.4z"/><path d="M5 3v4"/><path d="M3 5h4"/>',
 'chat': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 'quote': '<path d="M16 3a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2 1 1 0 0 1 1 1v1a2 2 0 0 1-2 2 1 1 0 0 0-1 1v2a1 1 0 0 0 1 1 6 6 0 0 0 6-6V5a2 2 0 0 0-2-2z"/><path d="M5 3a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2 1 1 0 0 1 1 1v1a2 2 0 0 1-2 2 1 1 0 0 0-1 1v2a1 1 0 0 0 1 1 6 6 0 0 0 6-6V5a2 2 0 0 0-2-2z"/>',
 'up': '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'layers': '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
 'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/>',
 'flag': '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><path d="M4 22v-7"/>',
 'userplus': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6"/><path d="M22 11h-6"/>',
 'lang': '<path d="m5 8 6 6"/><path d="m4 14 6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="m22 22-5-10-5 10"/><path d="M14 18h6"/>',
 'building': '<rect width="16" height="20" x="4" y="2" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01"/><path d="M16 6h.01"/><path d="M12 6h.01"/><path d="M12 10h.01"/><path d="M12 14h.01"/><path d="M16 10h.01"/><path d="M16 14h.01"/><path d="M8 10h.01"/><path d="M8 14h.01"/>',
 'award': '<circle cx="12" cy="8" r="6"/><path d="M15.48 12.89 17 22l-5-3-5 3 1.52-9.11"/>',
 'help': '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
 'refresh': '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>',
 'net': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
 'file': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>',
 'map': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
 'video': '<path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
 'radio': '<path d="M4.9 19.1C1 15.2 1 8.8 4.9 4.9"/><path d="M7.8 16.2c-2.3-2.3-2.3-6.1 0-8.5"/><circle cx="12" cy="12" r="2"/><path d="M16.2 7.8c2.3 2.3 2.3 6.1 0 8.5"/><path d="M19.1 4.9C23 8.8 23 15.1 19.1 19"/>',
 'ext': '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
}
SPRITE = B.SPRITE.replace('</defs>', ''.join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>'
    for k, v in MORE.items()) + '</defs>', 1)
def ic(name, cls=''): return f'<svg class="ic{(" " + cls) if cls else ""}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'
def tick(): return '<span class="tick" aria-hidden="true">' + ic('check') + '</span>'
def badge(name): return f'<span class="badge" aria-hidden="true">{ic(name)}</span>'
def sh(icon, hid, text): return f'<div class="sh">{badge(icon)}<h2 id="{hid}">{text}</h2></div>'

def media(f): return MEDIA + f   # the preview plays the same public files

# ------------------------------------------------------------------ a video in the laptop; its key moments are a row of cards to swipe
def video_fig(k, eager=False):
    v = VIDS[k]
    s640, s960, s1280 = (f'/prenet/img/{v["cover"]}-cover-{w}.webp' for w in (640, 960, 1280))
    img = (f'<img src="{a(s640)}" srcset="{a(s640)} 640w, {a(s960)} 960w, {a(s1280)} 1280w" sizes="(max-width:980px) 86vw, {580 if eager else 780}px" width="1280" height="720" '
           f'loading="{"eager" if eager else "lazy"}"{" fetchpriority=\"high\"" if eager else ""} decoding="async" alt="{esc(v["t"])}: the video\'s cover">')
    hd = f' data-src-hd="{media(v["hd"])}"' if v.get('hd') else ''
    btn = (f'<button type="button" class="vplay pulse" data-code="{k}" data-src="{media(v["file"])}"{hd} aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}">'
           '<span class="pbtn"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-pf"/></svg></span></button>')
    return (f'<figure class="vid mtgp" id="{v["fig"]}"><div class="pl pl-h"><div class="pl-dev">{B.bar(v["bar"], v["d"])}<div class="pl-scr">{img}{btn}</div></div>'
            f'<i class="pl-deck" aria-hidden="true"><i></i></i></div><figcaption class="sr">{esc(v["name"])}</figcaption></figure>')

def arrows(rid, what):
    return ''.join(f'<button type="button" class="ab" data-rail="{rid}" data-dir="{d}" aria-label="{"Previous" if d < 0 else "Next"} {what}">{ic("chl" if d < 0 else "chr")}</button>' for d in (-1, 1))

def moments(k):
    v, rid = VIDS[k], 'mo-' + k
    lis = ''.join(f'<li><a href="?t={s}#{v["fig"]}" data-at="{s}" data-for="{v["fig"]}"><span class="mt"><span class="mp">{ic("pf")}</span>'
                  f'<time datetime="PT{s // 60}M{s % 60}S">{mmss(s)}</time></span><span class="mx">{esc(t)}</span></a></li>' for s, t in v['moments'])
    return (f'<div class="moments"><div class="rh"><p class="mh">{ic("play")}<span>Key Moments</span><small>Tap One To Jump There</small></p>'
            f'<div class="arw" data-ctl="{rid}">{arrows(rid, "moments")}</div></div>'
            f'<ol class="rail mo" id="{rid}" tabindex="0" aria-label="Key moments of {esc(v["t"])}">{lis}</ol></div>')

def card_rail(rid, cls, items, what):
    """Cards in a row to swipe on phones (arrows and dots under it); on wider screens the same cards sit in a grid."""
    dots = ''.join('<i></i>' for _ in range(len(items)))
    return (f'<div class="rail cards {cls}" id="{rid}" role="region" tabindex="0" aria-label="{esc(what)}: swipe to see them all">{"".join(items)}</div>'
            f'<div class="rd {cls}" data-ctl="{rid}">{arrows(rid, "card").replace("</button><button", "</button><span class=\"dots\" aria-hidden=\"true\" data-dots=\"" + rid + "\">" + dots + "</span><button", 1)}</div>')

# ------------------------------------------------------------------ the four structures, drawn small (gold = you)
def struct_svg(kind):
    W, H, cx, top = 220, 132, 110, 20
    L, N = [], []
    def nd(x, y, r=7, g=False): N.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="{"g" if g else "n"}"/>')
    def ln(x1, y1, x2, y2): L.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    if kind == 'matrix':
        for k in (cx - 64, cx, cx + 64):
            ln(cx, top, k, top + 48); nd(k, top + 48)
            for j in (-20, 0, 20): ln(k, top + 48, k + j, top + 96); nd(k + j, top + 96, 5)
    elif kind == 'line':
        for i in range(1, 6): ln(cx, top + (i - 1) * 19, cx, top + i * 19); nd(cx, top + i * 19, 5.5)
        N.append(f'<text x="{cx}" y="{top + 122}" class="tx m">+ everyone who joins after you</text>')
    elif kind == 'uni':
        for i, k in enumerate((cx - 80, cx - 40, cx, cx + 40, cx + 80)):
            ln(cx, top, k, top + 48); nd(k, top + 48, 6)
            if i in (1, 3):
                for j in (-13, 13): ln(k, top + 48, k + j, top + 96); nd(k + j, top + 96, 5)
    else:
        for k in (cx - 52, cx + 52):
            ln(cx, top, k, top + 48); nd(k, top + 48)
            for j in (-26, 26): ln(k, top + 48, k + j, top + 96); nd(k + j, top + 96, 5.5)
        N.append(f'<text x="{cx - 52}" y="{top + 122}" class="tx m">Left</text><text x="{cx + 52}" y="{top + 122}" class="tx m">Right</text>')
    nd(cx, top, 9.5, True)
    h = H + (16 if kind in ('binary', 'line') else 0)
    return f'<svg class="st" viewBox="0 0 {W} {h}" aria-hidden="true">{"".join(L)}{"".join(N)}</svg>'

# ------------------------------------------------------------------ the 4 Sleeping Giants (PRENET's slide, 5 Dec 2026; MTG: "mind-boggling ... 3D ...
# impossible to miss"). Each giant is one of the member's four structures; each phase wakes one up with a project. Drawn here, the slide is not used.
GIANTS = [
 dict(n=1, s='Matrix', kind='matrix', proj='NEX Generation Systems', tag='First In Line', tone='b',
      line='Your structured growth. Depth and stability.', note='3, 9, 27, 81: it fills level by level. The project: an AI workspace in preparation.'),
 dict(n=2, s='Unilevel', kind='uni', proj='AURIVA', tag='Phase 2', tone='o',
      line='Your personal level. Your direct build.', note='Everyone you invite, side by side. Details follow as soon as PRENET shares them.'),
 dict(n=3, s='Powerline', kind='power', proj='PAIOS', tag='Phase 3', tone='b',
      line='Your strong second system. Dynamics and balance.', note='Your Global Line: everyone who joins after you, worldwide.'),
 dict(n=4, s='Binary', kind='binary', proj='Future Project', tag='Coming Soon', tone='o',
      line='Your global network. Unlimited reach.', note='Two team sides, left and right. PRENET names the project later.'),
]
def giant_svg(kind):
    """The structure as a lit-up network: every node carries --k, so it wakes node by node when the card comes into view."""
    L, N, k = [], [], [0]
    def nd(x, y, r=6.5, g=False):
        N.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="{"y" if g else "d"}" style="--k:{k[0]}"/>'); k[0] += 1
    def ln(x1, y1, x2, y2): L.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    cx = 120
    if kind == 'matrix':
        nd(cx, 16, 9, True)
        for a in (cx - 66, cx, cx + 66):
            ln(cx, 16, a, 58)
            for b in (a - 20, a, a + 20): ln(a, 58, b, 100)
        for a in (cx - 66, cx, cx + 66): nd(a, 58)
        for a in (cx - 66, cx, cx + 66):
            for b in (a - 20, a, a + 20): nd(b, 100, 5)
    elif kind == 'uni':
        nd(cx, 16, 9, True); xs = [cx - 96 + i * 32 for i in range(7)]
        for x in xs: ln(cx, 16, x, 62)
        for x in xs: nd(x, 62, 6)
        for x in (xs[1], xs[3], xs[5]):
            for b in (x - 12, x + 12): ln(x, 62, b, 102); nd(b, 102, 4.5)
    elif kind == 'power':
        L.append(f'<ellipse cx="{cx}" cy="62" rx="98" ry="50" class="gl"/><ellipse cx="{cx}" cy="62" rx="44" ry="50" class="gl"/><line x1="{cx}" y1="12" x2="{cx}" y2="112" class="gl"/>')
        ln(cx - 96, 62, cx + 96, 62); nd(cx - 96, 62, 9, True)
        for i in range(1, 9): nd(cx - 96 + i * 24, 62, 5.5)
    else:
        nd(cx, 16, 9, True)
        for a in (cx - 56, cx + 56):
            ln(cx, 16, a, 56)
            for b in (a - 28, a + 28):
                ln(a, 56, b, 92)
                for c in (b - 12, b + 12): ln(b, 92, c, 116)
        for a in (cx - 56, cx + 56): nd(a, 56, 7)
        for a in (cx - 56, cx + 56):
            for b in (a - 28, a + 28): nd(b, 92, 5.5)
        for a in (cx - 56, cx + 56):
            for b in (a - 28, a + 28):
                for c in (b - 12, b + 12): nd(c, 116, 3.8)
    return f'<svg class="gsv" viewBox="0 0 240 126" aria-hidden="true">{"".join(L)}{"".join(N)}</svg>'
def giants():
    cards = []
    for g in GIANTS:
        cards.append(
            f'<li class="giant t{g["tone"]} rv" style="--d:{(g["n"] - 1) * .12:.2f}s"><div class="gin">'
            f'<div class="gstage" aria-hidden="true"><span class="zz"><i>z</i><i>z</i><i>z</i></span>{giant_svg(g["kind"])}<span class="ped"></span></div>'
            f'<p class="gph"><span class="gnum">{g["n"]}</span>Phase {g["n"]} · {g["s"]} Activated</p>'
            f'<div class="gproj"><span class="portal" aria-hidden="true"></span><h3>{g["proj"]}</h3></div>'
            f'<p class="gline"><b>{g["n"]}. {g["s"]}:</b> {g["line"]}</p><p class="gnote">{g["note"]}</p>'
            f'<span class="gtag">{g["tag"]}</span></div></li>')
    four = [('net', 'One Ecosystem.', 'Endless opportunities.'), ('users', 'With Every New Person,', 'all 4 giants become stronger.'),
            ('shield', 'Full Control', 'over your participation.'), ('up', 'Your Structure.', 'Your future.')]
    fl = ''.join(f'<li>{badge(i)}<span><b>{a}</b> {b}</span></li>' for i, a, b in four)
    return (f'<ol class="giants" aria-label="PRENET\'s four phases: the 4 Sleeping Giants">{"".join(cards)}</ol>'
            f'<p class="grow rv"><span class="inf" aria-hidden="true">∞</span><span>In your <b>PRENET back office</b>, your 4 sleeping giants grow further, with every new person who joins.</span></p>'
            f'<ul class="gfour rv">{fl}</ul>')

# ------------------------------------------------------------------ the stadium picture: earlier arrivals in front, you in gold, later arrivals behind
def stadium_svg():
    import math
    cx, cy, out = 160, 178, []
    out.append(f'<path class="fld" d="M{cx - 36} {cy} A36 36 0 0 1 {cx + 36} {cy} Z"/><path class="fl2" d="M{cx - 16} {cy} A16 16 0 0 1 {cx + 16} {cy}"/>')
    for row, r in enumerate((56, 78, 100, 122, 144)):
        n = max(5, round(r * math.radians(156) / 15))
        for k in range(n):
            th = 12 + k * 156 / (n - 1)
            x, y = cx + r * math.cos(math.radians(th)), cy - r * math.sin(math.radians(th))
            if row == 2 and abs(th - 90) < 1: continue
            cls = 'b' if row < 3 else ('o' if row == 4 and abs(th - 90) > 46 else 'a')
            out.append(f'<circle class="{cls}" cx="{x:.1f}" cy="{y:.1f}" r="3.7"/>')
    out.append(f'<circle class="you" cx="{cx}" cy="{cy - 100}" r="11"/><circle class="g" cx="{cx}" cy="{cy - 100}" r="6"/>')
    return f'<svg class="stad" viewBox="0 26 320 158" role="img" aria-label="A stadium: you in gold, earlier arrivals in the rows in front, later arrivals in the rows behind">{"".join(out)}</svg>'

# ------------------------------------------------------------------ the words
# At a glance: six tiles (the numbers count up as they come into view), then who runs it
TILES = [
 ('gift', 'Cost To Join', 'Free', 'No purchase needed', None),
 ('layers', 'Structures', '4', 'At once: Matrix, Global Line, Unilevel, Binary', 4),
 ('globe', 'Countries', '232', 'Members on 6 continents', 232),
 ('lang', 'Languages', '38', 'The presentation in 32', 38),
 ('flag', 'Stage', 'Pre-Launch', 'Free registration open', None),
 ('userplus', 'Sponsor', 'Needed', "A member's invitation link", None),
]
WHO = [
 ('Who Runs It', 'PreNet Enterprise Systems UG (haftungsbeschränkt), Berlin, Germany'),
 ('Company Register', 'Amtsgericht Charlottenburg, HRB 284602 B'),
 ('Trade Mark', 'PRENET, registered 6 August 2026 (DPMA, Germany)'),
 ('Official Website', 'prenet.world'),
]

# the section bar in the top bar (swipe it left and right; the part you are reading lights up)
# the menu's tiles: (icon, words, where it goes, the part that lights it up while you read it)
MENU = [('play', 'Watch The Intro', 'v-intro', 'intro'), ('book', 'At A Glance', 'glance', 'glance'), ('info', 'What Is It?', 'what', 'what'),
        ('net', 'How It Works', 'how', 'how'), ('layers', '4 Structures', 'structures', 'structures'), ('userplus', 'How To Join', 'join', 'join'),
        ('shield', 'Is It Legit?', 'legit', 'legit'), ('scale', 'Does It Pay?', 'pay', 'pay'), ('spark', "What's Next", 'next', 'next'),
        ('award', 'Ranks', 'ranks', 'ranks'), ('globe', 'Countries', 'countries', 'countries'), ('help', 'FAQ', 'faq', 'faq')]

# the live presentations (MTG, 10 Dec 2026: "a ... compact section for PRENET presentations that take place on Google meets and Zoom.
# Don't link directly to the meeting rooms, but link the CTA to my WhatsApp group: mtgtribe.com/group"). Times in South Africa time first.
LIVE = [('video', 'Google Meet', ('9:00 AM', '3:00 PM'), '8 AM &amp; 2 PM West Africa · 12:30 PM &amp; 6:30 PM India'),
        ('video', 'Zoom', ('11:00 AM', '8:00 PM'), '10 AM &amp; 7 PM West Africa · 2:30 PM &amp; 11:30 PM India')]
GROUP = '/group/'

STEPS = [
 ('Claim your free place', 'Tap Claim My Free Place on mtgtribe.com/prenet and type your first name, email and WhatsApp number, so I can send you '
  'your links and help you. It takes about 20 seconds.'),
 ("Open PRENET's registration page", "PRENET opens by itself, with me (mtg) as your sponsor. PRENET needs one: to register you need a personal "
  "sponsor or a valid invitation link, and PRENET itself is not a sponsor."),
 ('Create your free account', "Fill in PRENET's short registration form and choose a password. There is nothing to pay: registration is free."),
 ('Confirm your email', "Open the email PRENET sends you and confirm your address. Can't find it? Look in your spam folder."),
 ('Log in and look around', 'Log in at prenet.world. Your back office shows your four structures, the members who joined after you, your rank '
  'and your personal invitation link.'),
 ('Share your link, if you want to', "Building a team is your choice. When you invite people, use your own link from the back office, and keep it "
  "honest: PRENET's fair use rules ask every member to avoid spam, false promises and aggressive advertising."),
]

NORTH = 'https://www.northdata.de/PreNet%20Enterprise%20Systems%20UG,%20Berlin/Amtsgericht%20Charlottenburg%20(Berlin)%20HRB%20284602%20B'
DPMA = 'https://register.dpma.de/DPMAregister/marke/register/3020262065201/DE?lang=en'
REGS = [
 ('building', 'A Registered German Company', 'PreNet Enterprise Systems UG (haftungsbeschränkt), Berlin, in the company register of the Amtsgericht '
  'Charlottenburg under HRB 284602 B, first entered on 4 March 2026.', 'Check The Company Register', NORTH),
 ('award', 'A Registered Trade Mark', 'The word mark PRENET, German Patent and Trade Mark Office (DPMA) file 3020262065201, registered on 6 August 2026.',
  'Check The Trade Mark Register', DPMA),
]
CHECKS = [
 ('Free To Join', 'No purchase is needed to register.'),
 ('No Income Promise', "PRENET's own small print says signing up is not a promise of income."),
 ('Not An Investment', 'PRENET says no money is invested in it and no returns are promised.'),
 ('Your Choice, Every Time', 'Each partner project opens only if you opt in.'),
 ('A Clean Community', 'PRENET\'s fair use rules keep it friendly: no spam, no false promises, no aggressive advertising.'),
]

STRUCTS = [
 ('matrix', 'Matrix', 'Three places under each member, filled level by level. The people you invite and the people placed from above fill it. '
  "The back office shows it as a 3x3 matrix, and PRENET's newest presentation draws it 3 wide and 10 levels deep."),
 ('line', 'Global Line', 'One line of every member in the world, in the order they registered. Everyone who registers after you is in your line, '
  'wherever they live. The back office counts them as Joined After Me.'),
 ('uni', 'Unilevel', 'Your direct partners, the people you invite yourself, and the people they invite. It shows your own effort.'),
 ('binary', 'Binary', 'Two teams, left and right. You choose where a new partner goes, or PRENET places them automatically in the smaller team, '
  'which keeps both sides growing.'),
]

POINTS = [
 ('clock', 'Your Place Is Set By Time', 'Your place is set by the moment you register: everyone who registers after you is added below you.'),
 ('users', 'Your Team Comes With You', 'When partner projects open, the structure built in PRENET is carried into them, so your team comes with you.'),
 ('shield', 'You Choose Every Project', 'You only take part in a project if you opt in. Nothing opens for you without your yes.'),
]
PHASES = [
 ('Build Phase (Pre-Launch)', 'Invite people, build your structure, and see spillover place members in your team.'),
 ('Structure Transfer', 'When the pre-launch time ends, every structure that was built is carried over in full into the new system.'),
 ('One Login For Everything', 'Your PRENET account becomes your login for every partner project. No new sign-up each time.'),
]

RANKS = [('Fusor', 'Start', 'Start', 'Start'), ('Starter', '50', '3 + 25', '5'), ('Builder', '200', '8 + 100', '10'), ('Leader', '800', '15 + 400', '25'),
         ('Diamond', '2,000', '25 + 1,000', '50'), ('Titan', '10,000', '35 + 5,000', '100'), ('Supreme', '20,000', '50 + 10,000', '200'),
         ('Architect', '50,000', '75 + 25,000', '350'), ('Legend', '100,000', '100 + 50,000', '500'), ('Imperator', '200,000', '150 + 100,000', '1,000'),
         ('Network Icon', '500,000', '250 + 250,000', '2,000'), ('Mastermind', '1,000,000', '500 + 500,000', '5,000'),
         ('Apex of PreNet', '2,000,000', '1,000 + 1,000,000', '10,000')]
CAREERS = [
 ('users', 'Team Career', "Your whole team, counted by PRENET's 40/40/20 principle across your legs."),
 ('net', 'Network Career', 'Your direct partners and your team size together.'),
 ('userplus', 'Firstline Career', 'Only the people you registered yourself.'),
]
STEPS = [(tc(t), d) for t, d in STEPS]

COUNTRIES = [('Philippines', 12503), ('South Africa', 11473), ('India', 10824), ('Nigeria', 9899), ("Côte d'Ivoire", 7214), ('Germany', 7045),
             ('United States', 4807), ('Benin', 3363), ('Bangladesh', 3173)]   # back office, 12 December 2026

FAQ = [
 ('Is PRENET free?', 'Yes. Registering with PRENET is free and no purchase is needed. Partner projects that open later can have their own prices '
  'and conditions, and you only join the ones you choose.'),
 ('Do I need a sponsor to join PRENET?', 'Yes. To register you need a personal sponsor or a valid invitation link, and PRENET itself is not a sponsor. '
  'You can join with MTG as your sponsor at mtgtribe.com/prenet.'),
 ('Who is behind PRENET?', 'PRENET is run by PreNet Enterprise Systems UG (haftungsbeschränkt), a German limited company in Berlin, listed in the '
  'company register of the Amtsgericht Charlottenburg under HRB 284602 B. The same company owns the PRENET trade mark in Germany.'),
 ('Is PRENET an MLM or a pyramid scheme?', 'PRENET uses team structures known from network marketing: Matrix, Unilevel, Binary and a global line. '
  'But PRENET sells nothing and pays nothing itself: registration is free, there are no products and no payouts inside PRENET, and it promises no '
  'income. Prices and plans belong to the partner projects that connect later, so judge each project on its own (what it offers, what it costs and '
  'how it works) before you opt in.'),
 ('How do I log in to PRENET?', 'Go to prenet.world/login and sign in with the email address and password you registered with. Your back office '
  'opens there, with your four structures side by side. If you forgot your password, use the reset option on the login page, and never share '
  'your password with anyone, your sponsor included.'),
 ('What is the PRENET Global Line?', 'The Global Line is one line of every PRENET member worldwide, in the order they registered. Everyone who '
  'registers after you is in your Global Line, whoever invited them. The dashboard calls it OneLine and counts these members as Joined After Me. '
  "PRENET's videos and slides also call it the Powerline (Power Line) or the Monoline."),
 ('What is spillover in PRENET?', 'Spillover is when someone above you places a new member in your team, so your team grows from your own '
  'invitations and from above. You see it in the Matrix and the Binary, and in the Global Line everyone who joins after you counts.'),
 ('When does PRENET launch?', 'Public registration opened worldwide in November 2026, and PRENET still calls this stage the pre-launch. During '
  'the pre-launch, members build their structures. When it ends, every structure is carried over in full into the new system, where partner projects '
  'open by opt-in.'),
 ('Is prenet.world the official PRENET website?', "Yes. prenet.world is PRENET's official website, where you register and log in "
  '(prenet.world/login). The older address prenet.io forwards there. mtgtribe.com/prenet is MTG\'s own page as an independent member.'),
 ('What are the 4 Sleeping Giants in PRENET?', "PRENET calls the four structures every member is placed in (Matrix, Unilevel, Powerline and Binary) its "
  '4 Sleeping Giants. They keep growing in the back office with every new person, and they wake up one by one, in four phases, as partner '
  'projects launch: Phase 1 activates the Matrix with NEX Generation Systems, Phase 2 the Unilevel with AURIVA, Phase 3 the Powerline with PAIOS, '
  'and Phase 4 the Binary with a future project (5 December 2026). Each project opens by opt-in, with its own terms.'),
 ('What is NEX Generation Systems?', 'NEX Generation Systems (also searched as Next Generation Systems) is the first project PRENET names, and the '
  'project of Phase 1, which activates the Matrix: an AI workspace in preparation, where you describe what you need in everyday words and an AI '
  'Director picks the right AI tools to write, design and make videos. PRENET\'s newest presentation (13 December 2026) adds templates, a NEX Generation '
  'Systems University for learning AI and digital skills by doing, and a Global Gallery with creative challenges. It is separate from PRENET and opens by opt-in only.'),
 ('When does NEX Generation Systems launch?', "PRENET's back office (The Principle, 12 December 2026) plans NEX Generation Systems for Q4 2026 to "
  'Q1 2027, after PRENET\'s international launch. It connects to the Matrix as a balanced 3x3 matrix with sponsor-forced placement and fair '
  'round-robin spillover. Only partners who actively opt in are transferred, and PRENET can change the timing.'),
 ('What is AURIVA in PRENET?', "AURIVA (sometimes searched as Oriva) is the Phase 2 project on PRENET's 4 Sleeping Giants roadmap: the project "
  'that activates the Unilevel. PRENET has not shared its details yet; MTG adds them to this page as soon as it does. It opens by opt-in, with its own terms.'),
 ('What is PAIOS in PRENET?', "PAIOS (sometimes searched as PIOS) is the Phase 3 project on PRENET's 4 Sleeping Giants roadmap: the project that "
  "activates the Powerline, the line of everyone who joins after you. PRENET's official intro names it as one of the next projects, and the "
  'company behind PRENET has registered PAIOS as a trade mark. Its details are not public yet. It opens by opt-in, with its own terms.'),
 ('In which languages is PRENET available?', "PRENET's back office says it is available worldwide in 38 languages, and its business "
  'presentation can be viewed or downloaded in 32 of them (12 December 2026): in the back office under Tools, PreNet Media, Presentations.'),
 ('Can I join if someone else invited me?', 'Yes, and please use their link: it keeps you with the person who told you about PRENET. '
  'This page is for people who would like MTG as their sponsor.'),
 ('How do I contact PRENET support?', "PRENET's support email, shown in the back office, is support@prenet.world. For help with registering "
  'through MTG, leave your WhatsApp number on mtgtribe.com/prenet and MTG contacts you there.'),
 ('Are there live PRENET presentations?', 'Yes, every day and free: on Google Meet at 9:00 AM and 3:00 PM, and on Zoom at 11:00 AM and 8:00 PM, '
  'South Africa time. The meeting links and the schedule are shared in the free MTG TRIBE WhatsApp group at mtgtribe.com/group.'),
 ('Does PRENET have official webinars?', 'Yes. Members see them on their dashboard under Webinars, Live with PreNet: official calls in many '
  'languages (among them English, Hindi, German, French and Spanish), each with its date, its time in your own time zone and a Join button.'),
]

FAQ = [(tc(q), ans) for q, ans in FAQ]

NEX = [
 ('spark', 'NEX Generation Systems', 'An AI workspace in preparation. Describe what you need in everyday words, and its AI Director picks the right AI '
  "tools and agents to write emails, flyers and social posts, and to make presentations, websites, images and videos. PRENET's newest presentation "
  'adds templates, the NEX Generation Systems University (learn AI by doing, with practice that uses virtual funds) and a Global Gallery with creative '
  'challenges. Phase 1: it activates your Matrix.'),
 ('award', 'AURIVA', "Phase 2 on PRENET's 4 Sleeping Giants roadmap: the project that activates your Unilevel. PRENET has not shared its details "
  'yet: I will add them here as soon as it does.'),
 ('shield', 'PAIOS', "Phase 3 on the roadmap: the project that activates your Powerline. Named in PRENET's official intro as one of the next projects, "
  'and registered as a trade mark by the company behind PRENET. The details are not public yet: I will add them here as soon as PRENET shares them.'),
 ('globe', 'Project Areas', "PRENET's presentation names the areas it is preparing: artificial intelligence, software and SaaS, health and wellness, "
  'tech innovations, gaming and entertainment, and immersive learning.'),
]

SOURCES = [
 ('PRENET, the official website', 'https://prenet.world'),
 ('German company register entry: PreNet Enterprise Systems UG (haftungsbeschränkt), HRB 284602 B (via North Data)', NORTH),
 ('German trade mark register (DPMA): the PRENET word mark, file 3020262065201', DPMA),
 ("MTG's PRENET back office: Getting Started, Network Plans, Career and Ranks, Partners per Country (seen on 3 December 2026)", None),
 ("PRENET's official videos (the 2:54 intro, the 6:48 What Is PRENET explainer, the 4:12 explainer, the 10:10 film One Community. Infinite Worlds., the 1:33 teaser) its business presentation (23 slides) and its newest presentation, Infinite Worlds and NEX Generation Systems (30 slides, 13 December 2026)", None),
]

def page():
    css = open(os.path.join(HERE, 'guide.css')).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '', css)
    css += M.css()
    js = open(os.path.join(HERE, 'guide.js')).read()
    sky = open(os.path.join(HERE, 'sky.js')).read()
    mtgv = {k: {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': 'h'} for k, v in VIDS.items()}
    claim = lambda txt='Claim My Free Place', cls='cta': f'<a class="{cls}" href="{CLAIM}">{txt} {ic("arrow", "go")}</a>'
    face = a('/assets/tribe/mtg-face-200.webp')
    drop = M.panel('Jump To', [(i, t, f'href="#{h}" data-s="{s_}"') for i, t, h, s_ in MENU],
                   [('login', 'Log In To PRENET', f'class="li" href="{LOGIN}" target="_blank" rel="noopener"'), ('download', 'Presentation (PDF)', 'href="#presentation"'),
                    ('radio', 'Daily Live Calls', 'class="wa lvm" href="#live"'), ('grid', "MTG's Income Streams", 'href="/dashboard/"')],
                   ('Claim My Free Place', f'href="{CLAIM}"'), wide=True, lang='en')
    tiles = ''.join(f'<div class="tile rv"><dt>{ic(i)}<span>{t}</span></dt><dd><b class="big"{(" data-n=\"" + str(n) + "\"") if n else ""}>{esc(v)}</b>'
                    f'<span>{esc(note)}</span></dd></div>' for i, t, v, note, n in TILES)
    who = ''.join(f'<div><dt>{t}</dt><dd>{esc(d) if t != "Official Website" else "<a href=\"https://prenet.world\" target=\"_blank\" rel=\"noopener\">prenet.world</a>"}</dd></div>' for t, d in WHO)
    points = ''.join(f'<div class="pt card lift rv">{badge(i)}<p class="ct" role="heading" aria-level="3">{t}</p><p>{esc(d)}</p></div>' for i, t, d in POINTS)
    phases = ''.join(f'<li class="rv"><span class="num" aria-hidden="true">{i + 1}</span><div class="pc card"><h4>{t}</h4><p>{esc(d)}</p></div></li>' for i, (t, d) in enumerate(PHASES))
    steps = ''.join(f'<li id="step-{i + 1}" class="rv"><span class="num" aria-hidden="true">{i + 1}</span><div class="pc card lift"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>' for i, (t, d) in enumerate(STEPS))
    regs = ''.join(f'<div class="reg card lift rv">{badge(i)}<div><h4>{t}</h4><p>{esc(d)}</p><a class="chk" href="{u}" target="_blank" rel="noopener">{l} {ic("ext")}</a></div></div>' for i, t, d, l, u in REGS)
    checks = ''.join(f'<li class="card lift rv">{tick()}<div><h4>{t}</h4><p>{esc(d)}</p></div></li>' for t, d in CHECKS)
    structs = [f'<article class="card sc lift rv"><h3>{t}</h3>{struct_svg(k)}<p>{esc(d)}</p></article>' for k, t, d in STRUCTS]
    careers = ''.join(f'<li class="card lift rv">{badge(i)}<div><p class="ct" role="heading" aria-level="3">{t}</p><p>{esc(d)}</p></div></li>' for i, t, d in CAREERS)
    ranks = ''.join(f'<tr{" class=\"me\"" if r == "Builder" else (" class=\"x\"" if i > 4 else "")}><th scope="row"><span class="rn">{i + 1}</span>{esc(r)}</th><td data-s="Team">{tc_}</td>'
                    f'<td data-s="Network">{nc}</td><td data-s="Firstline">{fc}</td></tr>' for i, (r, tc_, nc, fc) in enumerate(RANKS))
    top = COUNTRIES[0][1]
    bars = ''.join(f'<li{" class=\"za\"" if n == "South Africa" else ""} style="--bd:{i * 90}ms"><span class="cn">{esc(n)}</span><span class="bar"><i style="width:{v / top * 100:.1f}%"></i></span>'
                   f'<span class="cv">{v:,}</span></li>' for i, (n, v) in enumerate(COUNTRIES))
    faq = ''.join(f'<details class="rv"{" open" if i == 0 else ""}><summary><h3>{esc(q)}</h3>{ic("chev", "cv")}</summary><p>{esc(ans)}</p></details>' for i, (q, ans) in enumerate(FAQ))
    nex = [f'<article class="card nx lift rv">{badge(i)}<h3>{t}</h3><p>{esc(d)}</p></article>' for i, t, d in NEX]
    src = ''.join(f'<li>{(f"<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">{esc(t)}</a>") if u else esc(t)}</li>' for t, u in SOURCES)
    lives = ''.join(f'<div class="lv-c"><div class="lv-h">{badge(i)}<h3>{t}</h3></div><p class="lv-t"><b>{a1}</b><span aria-hidden="true">&amp;</span><b>{a2}</b></p>'
                    f'<p class="lv-z">{ic("clock")}South Africa time, every day</p><p class="lv-o">{o}</p></div>' for i, t, (a1, a2), o in LIVE)
    spill = ''.join('<i></i>' for _ in range(13)) + '<i class="up"></i><i class="up"></i>'
    R = f'href="{REF}" rel="sponsored noopener" target="_blank"'
    import topics as T   # the focused pages (topics.py, 11 Dec 2026): one tap away, before the last call to action
    more = T.related_guide()
    body = f'''<a class="skip" href="#main">Skip to the guide</a>
<div class="sky" aria-hidden="true"><canvas></canvas></div>
{M.sprite(SPRITE)}
<header class="top">
 <a class="home" href="/prenet/" aria-label="MTG's PRENET page"><img class="logo" src="{a('/prenet/img/prenet-logo-176.webp')}" srcset="{a('/prenet/img/prenet-logo-176.webp')} 1x, {a('/prenet/img/prenet-logo-352.webp')} 2x" width="176" height="44" alt="PRENET, The Ultimate Network"></a>
 <span class="inv"><img src="{face}" width="28" height="28" alt=""><span class="it">Invited By </span><b>MTG</b></span>
 {claim('Join Free', 'cta sm')}
 {M.button()}
 <i class="prog" aria-hidden="true"></i>
</header>
{drop}
{M.dock("guide", PREVIEW)}

<main id="main">
<article>
<header class="hero" id="intro">
 <div class="wrap hg">
  <div class="h-head">
   <nav class="crumbs" aria-label="Breadcrumb"><a href="/">MTG TRIBE</a><span aria-hidden="true">/</span><a href="/prenet/">PRENET</a><span aria-hidden="true">/</span><span aria-current="page">What Is PRENET?</span></nav><a class="langsw" href="/prenet/was-ist-prenet/" hreflang="de" lang="de">{ic('globe')}Auf Deutsch lesen</a>
   <p class="tag"><i aria-hidden="true"></i>Independent Guide · {SHORT}</p>
   <h1>What Is PRENET? <span class="g">How It Works, Is It Legit, And How To Join Free</span></h1>
  </div>
  <div class="h-vid">{video_fig('intro', True)}<p class="vcap">{ic('pf')}<span><b>Watch first, it is 2:54.</b> PRENET's own intro, in under three minutes.</span></p></div>
  <div class="h-acts acts">{claim()}<a class="alt" href="#legit">{ic('shield')}Is It Legit? See The Facts</a><a class="lvlink" href="#live"><i aria-hidden="true"></i>Live Presentations Daily</a></div>
  <p class="answer h-ans"><b>PRENET (also written PreNet) is a free community network, run by a registered company in Berlin, Germany.</b> You register once, for free, and PRENET places you in four team structures at the same time: Matrix, Global Line, Unilevel and Binary. New projects connect to the network later, and you decide which ones you join. PRENET is in pre-launch: there is nothing to buy, and no payouts, inside PRENET.</p>
  <p class="by h-by"><img src="{face}" width="40" height="40" alt="MTG"><span>By <b>MTG</b>, Your Digital Architect, an independent PRENET member since 22 November 2026. <time datetime="{MODIFIED}">Updated {UPDATED}</time>.</span></p>
  <div class="h-mom">{moments('intro')}</div>
 </div>
</header>

<section class="sec glance" id="glance" aria-labelledby="glance-h">
 <div class="wrap">
  {sh('book', 'glance-h', 'PRENET At A Glance')}
  <dl class="tiles">{tiles}</dl>
  <div class="who card rv"><p class="wh">{ic('building')}<span>The Company Behind PRENET</span></p><dl>{who}</dl></div>
 </div>
</section>

<section class="sec live" id="live" aria-labelledby="live-h">
 <div class="wrap">
  <div class="lv rv">
   <p class="lv-tag"><i aria-hidden="true"></i>Live Every Day · Free</p>
   <h2 id="live-h">Join A Live PRENET Presentation</h2>
   <p class="lv-sub">See PRENET explained live, ask your questions and meet the community. Twice a day on Google Meet, twice a day on Zoom.</p>
   <div class="lv-grid">{lives}</div>
   <a class="cta lv-go" href="{GROUP}" target="_blank" rel="noopener">{ic('chat')}Get The Links On WhatsApp {ic('arrow', 'go')}</a>
   <p class="lv-note">{ic('info')}<span>The links and the daily schedule are shared in the free MTG TRIBE WhatsApp group. Same links every day.</span></p>
  </div>
 </div>
</section>

<section class="sec dv" id="what" aria-labelledby="what-h">
 <div class="wrap">
  {sh('info', 'what-h', 'What Is PRENET, In Plain Words?')}
  <p class="lead rv"><b>PRENET is a place to build your network before the next project arrives.</b> Normally a network is built around one company. When that company changes or closes, everyone starts again from zero with the next one. PRENET turns that order around: first the community, then the projects.</p>
  <div class="vs">
   <div class="card old rv l"><p class="vh">{ic('refresh')}</p><h3>The Old Way</h3><ol><li>A company launches a product.</li><li>You build a team around it.</li><li>The company changes or closes.</li><li>You start again from zero: same contacts, same doubts.</li></ol></div>
   <div class="vs-arrow rv z" aria-hidden="true">{ic('arrow')}</div>
   <div class="card new rv r"><p class="vh">{ic('spark')}</p><h3>The PRENET Way</h3><ol><li>You join free and take your position.</li><li>The community grows across countries.</li><li>New projects open inside the network.</li><li>You choose the ones that fit you. Your community stays.</li></ol></div>
  </div>
  <h3 class="sub rv">Watch: What Is PRENET? (Official Explainer, 6:48)</h3>
  <div class="vwrap rv">{video_fig('what')}</div>
  {moments('what')}
  <div class="pic card rv">
   <div class="pic-art">{stadium_svg()}<ul class="lg" aria-hidden="true"><li><i class="g"></i>You</li><li><i class="b"></i>Before You</li><li><i class="a"></i>After You</li><li><i class="o"></i>Still To Come</li></ul></div>
   <div class="pic-txt"><h3 class="ph">{ic('info')}Picture It Like This</h3>
    <p>Think of a big new stadium that opens its doors before the first match is even announced. Walking in is free, and the seat you take is yours. Everyone who arrives after you sits in the rows behind you. When matches are announced later, you decide which ones you want to watch, from the seat you already have.</p>
    <p class="diff">One difference: a stadium seat is about the view, while a PRENET position is about people, the members who join after you and the people you invite. And nothing is sold at the door.</p></div>
  </div>
  <div class="strip rv"><p><b>Your seat is free today.</b> Everyone who joins after you sits after you in the Global Line, so the sooner you take your place, the more people join after you.</p>{claim()}</div>
 </div>
</section>

<section class="sec band" id="how" aria-labelledby="how-h">
 <div class="wrap">
  {sh('net', 'how-h', 'How Does PRENET Work?')}
  <p class="lead rv"><b>You register once, free, with a member's invitation link, and PRENET places you in four structures at the same time.</b></p>
  <div class="pts">{points}</div>
  <h3 class="sub rv">The Three Phases</h3>
  <ol class="phases">{phases}</ol>
  <h3 class="sub rv">Watch: How PRENET Works (Official Explainer, 4:12)</h3>
  <div class="vwrap rv">{video_fig('how')}</div>
  {moments('how')}
 </div>
</section>

<section class="sec dv" id="structures" aria-labelledby="structures-h">
 <div class="wrap">
  {sh('layers', 'structures-h', 'What Are The Four PRENET Structures?')}
  <p class="lead rv"><b>One free registration places you in all four at once: Matrix, Global Line, Unilevel and Binary.</b> Each one counts your team in a different way, and your back office shows all four side by side. In the drawings, the gold circle is you.</p>
  {card_rail('r-structs', 'c4', structs, 'The four structures')}
  <p class="mlink rv"><a href="/prenet/global-line-matrix/">The Global Line and the Matrix, explained in detail</a></p>
  <div class="duo">
   <div class="card spill rv l"><h3 class="ph">{ic('users')}What Is Spillover?</h3>
    <p>Spillover is when someone above you places a new member in your team. In my own back office on 3 December 2026, my Binary team had 15 people, but only 13 came through my own invitations. The other 2 were placed there from above.</p>
    <p class="sp" role="img" aria-label="My Binary team of 15: 13 invited by me, 2 placed from above">{spill}</p>
    <ul class="lg" aria-hidden="true"><li><i class="a"></i>Invited By Me: 13</li><li><i class="up"></i>Placed From Above: 2</li></ul></div>
   <div class="card stat rv r"><h3 class="ph">{ic('globe')}And The Global Line</h3>
    <p class="big2"><b data-n="93401">93,401</b></p><p class="stl">Joined PRENET After Me</p>
    <p>I registered on 22 November 2026. By 12 December 2026, 20 days later, <b>93,401 people had joined PRENET after me</b>, and every one of them sits after me in the Global Line.</p></div>
  </div>
 </div>
</section>

<section class="sec band" id="join" aria-labelledby="join-h">
 <div class="wrap">
  {sh('userplus', 'join-h', 'How Do I Join PRENET For Free?')}
  <p class="lead rv"><b>It is free, it takes about 2 minutes, and you need a sponsor's link.</b> Here are the steps, with me as your sponsor.</p>
  <ol class="steps">{steps}</ol>
  <p class="fair rv">{ic('info')}<span>Invited by someone else? Please use their link. That is fair, and it keeps you with the person who told you about PRENET.</span></p>
  <p class="mlink rv"><a href="/prenet/login/">Already registered? PRENET login help, step by step</a></p>
  <div class="acts c rv">{claim()}</div>
 </div>
</section>

<section class="sec dv" id="legit" aria-labelledby="legit-h">
 <div class="wrap">
  {sh('shield', 'legit-h', 'Is PRENET Legit? Here Are The Facts')}
  <p class="lead rv"><b>Here are the facts you can check yourself, today.</b> PRENET is run by a company in the German company register, its name is a registered German trade mark, registration is free, and PRENET does not ask you to invest or promise you income.</p>
  <p class="lead2 rv">It is also brand new: the company was registered in March 2026 and PRENET is in pre-launch. That is exactly why the people who join today are the early members, with everyone who registers later after them in the Global Line.</p>
  <h3 class="sub rv">Facts You Can Check</h3>
  <div class="regs">{regs}</div>
  <ul class="checks">{checks}</ul>
  <div class="duo">
   <div class="pic card good rv l"><h3 class="ph">{ic('spark')}What You Get The Day You Join</h3>
    <ul class="plain"><li>A free PRENET account in your own name, with your own back office.</li>
    <li>Your place in all four structures at once: Matrix, Unilevel, Binary and the Global Line, visible from day one.</li>
    <li>Your own invitation link, so everyone you introduce joins your team.</li>
    <li>Me as your sponsor: live presentations every day, and help on WhatsApp whenever you need it.</li></ul></div>
   <figure class="me card rv r"><blockquote><p>{ic('quote')}I registered on 22 November 2026. It cost me nothing, nobody asked me for money, and I can see my four structures in my back office every day.</p></blockquote><figcaption><img src="{face}" width="44" height="44" alt=""><span><b>MTG</b>, Your Digital Architect</span></figcaption></figure>
  </div>
  <div class="strip rv"><p><b>Checked the facts?</b> Joining is free, it takes about 2 minutes, and there is nothing to buy.</p>{claim()}</div>
 </div>
</section>

<section class="sec dv" id="pay" aria-labelledby="pay-h">
 <div class="wrap">
  {sh('help', 'pay-h', 'Does PRENET Pay You?')}
  <div class="pay card rv z">
   <p class="pay-a"><b>Not inside PRENET itself, and that is by design.</b> PRENET is where you build your position and your network first. There are no products, commissions or payouts inside PRENET, and signing up is not a promise of income: the opportunities come with the partner projects that connect later.</p>
   <div class="pay-g">
    <div class="pay-i"><span class="pn">{ic('users')}</span><div><p class="ct" role="heading" aria-level="3">What You Build In PRENET</p><p>Your position and your network.</p></div></div>
    <div class="pay-i"><span class="pn">{ic('layers')}</span><div><p class="ct" role="heading" aria-level="3">Partner Projects, Later</p><p>Each comes with its own products and plan, and you choose, project by project, which ones you want to join. Your network is already in place when they arrive.</p></div></div>
   </div>
  </div>
 </div>
</section>

<section class="sec band" id="next" aria-labelledby="next-h">
 <div class="wrap">
  {sh('spark', 'next-h', 'What Is Coming To PRENET? The 4 Sleeping Giants')}
  <p class="lead rv"><b>One network. Four growth dimensions.</b> Your one free registration already placed you in four structures. PRENET calls them the <b>4 Sleeping Giants</b>: they grow with every new person, and they wake up one by one, in four phases, as the projects launch: <b>NEX Generation Systems</b>, <b>AURIVA</b>, <b>PAIOS</b>, and a future project.</p>
  {giants()}
  <h3 class="sub rv">Watch: One Community. Infinite Worlds. (PRENET's Official Film, 10:10)</h3>
  <div class="vwrap rv">{video_fig('worlds')}</div>
  {moments('worlds')}
  <h3 class="nxh rv">The Projects, In Detail</h3>
  {card_rail('r-next', 'c4', nex, 'What is coming to PRENET')}
  <p class="mlink rv"><a href="/prenet/nex-generation-systems/">NEX Generation Systems, PRENET's first project, explained</a></p>
  <p class="note rv">{ic('info')}<span>From PRENET's own roadmap slide, The 4 Sleeping Giants (5 December 2026). Each project opens by opt-in, with its own terms; dates and details follow when PRENET announces them, and I add them here.</span></p>
 </div>
</section>

<section class="sec dv" id="presentation" aria-labelledby="presentation-h">
 <div class="wrap">
  {sh('file', 'presentation-h', 'PRENET Presentation: Infinite Worlds And NEX (PDF)')}
  <div class="pres card rv">
   <a class="deck" href="{PDF}" download="PRENET-NEX-Presentation.pdf" aria-label="Download PRENET's newest presentation: PDF, 30 slides, 6.4 MB">
    <img class="s3" src="{a('/prenet/img/prenet-nex-slide-09-640.webp')}" width="640" height="360" loading="lazy" decoding="async" alt="">
    <img class="s2" src="{a('/prenet/img/prenet-nex-slide-17-640.webp')}" width="640" height="360" loading="lazy" decoding="async" alt="">
    <img class="s1" src="{a('/prenet/img/prenet-nex-slide-01-640.webp')}" srcset="{a('/prenet/img/prenet-nex-slide-01-640.webp')} 640w, {a('/prenet/img/prenet-nex-slide-01-1280.webp')} 1280w" sizes="(max-width:860px) 80vw, 480px" width="640" height="360" loading="lazy" decoding="async" alt="The cover of PRENET's newest presentation: Infinite Worlds. Build once. Connect to what's next.">
    <span class="pdfb" aria-hidden="true">PDF</span><span class="dlb" aria-hidden="true">{ic('download')}</span><span class="cnt" aria-hidden="true">30 Slides</span>
   </a>
   <div class="pres-t">
    <p class="pres-l"><b>Prefer to read it, or want to share it?</b> This is PRENET's newest presentation (13 December 2026): the whole idea and its first project, NEX Generation Systems, in 30 slides, ready to save on your phone or send to a friend.</p>
    <ul class="pres-k">
     <li>{tick()}<span>Reverse the model: the community first, then the opportunities</span></li>
     <li>{tick()}<span>The 4 Sleeping Giants: your four structures and their four phases</span></li>
     <li>{tick()}<span>NEX Generation Systems: the AI workspace, the University and the Global Gallery</span></li>
    </ul>
    <p class="pres-m"><span>{ic('file')}PDF</span><span>30 Slides</span><span>6.4 MB</span><span>English</span></p>
    <div class="pres-a"><a class="dl" href="{PDF}" download="PRENET-NEX-Presentation.pdf">{ic('download')}Download The Presentation</a><a class="op" href="{PDF}" target="_blank" rel="noopener">Open It In A New Tab {ic('ext')}</a></div>
    <p class="pres-o">Looking for the earlier business presentation (23 slides)? <a href="{PDF_OLD}" download="PRENET-Business-Presentation.pdf">Download it here</a>.</p>
    <p class="note">{ic('info')}<span>PRENET's own slides, shared as they are. Some show how partner projects may reward a team later: each project has its own terms. Inside PRENET there are no payouts, and signing up is not a promise of income.</span></p>
   </div>
  </div>
 </div>
</section>

<section class="sec dv" id="ranks" aria-labelledby="ranks-h">
 <div class="wrap">
  {sh('award', 'ranks-h', 'What Are The PRENET Ranks?')}
  <p class="lead rv"><b>PRENET has 13 ranks and three careers. Your main rank is the highest rank you reach in any of the three.</b> A rank is recognition inside PRENET, not a payout.</p>
  <ul class="careers">{careers}</ul>
  <div class="tw rv"><table class="rt" id="ranks-t"><caption class="sr">The 13 PRENET ranks and what each career asks for</caption>
   <thead><tr><th scope="col">Rank</th><th scope="col">Team Career<small>team</small></th><th scope="col">Network Career<small>direct + team</small></th><th scope="col">Firstline Career<small>direct</small></th></tr></thead>
   <tbody>{ranks}</tbody></table><button type="button" class="more" aria-expanded="false" aria-controls="ranks-t">{ic('chev')}<span>Show All 13 Ranks</span></button></div>
  <p class="note rv">{ic('info')}<span>From PRENET's back office, 12 December 2026. My own rank that day: <b>Leader</b> (rank 4 of 13), reached in the Firstline Career with 35 people I registered myself.</span></p>
 </div>
</section>

<section class="sec band" id="countries" aria-labelledby="countries-h">
 <div class="wrap">
  {sh('map', 'countries-h', 'Where Is PRENET Growing?')}
  <p class="lead rv"><b>Almost everywhere: on 12 December 2026, PRENET's back office showed over 124,000 partners in 232 countries on 6 continents.</b> These were the biggest countries that day, with South Africa second in the world:</p>
  <ol class="bars rv" aria-label="PRENET members per country, 12 December 2026">{bars}</ol>
 </div>
</section>

<section class="sec dv" id="faq" aria-labelledby="faq-h">
 <div class="wrap">
  {sh('help', 'faq-h', 'PRENET Questions And Answers')}
  <div class="faq">{faq}</div>
 </div>
</section>

{more}<section class="sec" id="start" aria-labelledby="start-h">
 <div class="wrap">
  <div class="end card rv z">
   <h2 id="start-h">Ready To Take Your Free Place?</h2>
   <p>Registration is free and takes about 2 minutes. Leave your details, and PRENET opens with me as your sponsor. I'll help you find your way around your back office.</p>
   <div class="acts c">{claim()}<a class="alt" href="/group/">{ic('chat')}Get PRENET News On WhatsApp</a></div>
  </div>
 </div>
</section>

<section class="sec" id="sources" aria-labelledby="sources-h">
 <div class="wrap">
  {sh('file', 'sources-h', 'Sources')}
  <p>Checked on {CHECKED}. PRENET's website refuses automated reading, so its facts here come from PRENET's back office, its official videos and its business presentation.</p>
  <ul class="src">{src}</ul>
 </div>
</section>
</article>
</main>

<footer class="foot">
 <p class="fl"><a href="/">MTG TRIBE Home</a><a href="/prenet/">PRENET Free Place</a><a href="/dashboard/">Dashboard</a><a {R}>prenet.world</a></p>
 <p>MTG's own guide as an independent PRENET member, not PRENET's official website (prenet.world). PRENET registration is free. PRENET is not an investment and not an income system, and signing up is not a promise of income. Invited by someone else? Please use their link. <a href="{B.PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p>
 <p class="brand">MTG 👑 | Your Digital Architect</p>
</footer>
<script>window.MTGV={json.dumps(mtgv, separators=(',', ':'))};{'window.MTG_PREVIEW=1;' if PREVIEW else ''}</script>
<script src="{a('/assets/tribe/mtg-player.js')}" defer></script>
<script>{sky}</script>
<script>{js}</script>
<script>{M.js()}</script>
<script src="{a('/assets/video-return.js')}" defer></script>
<script src="{a('/assets/updown.js')}" defer></script>'''
    og = SITE + a('/prenet/img/og-prenet-guide.jpg')
    FONT = a('/prenet/fonts/manrope-latin.woff2')   # Manrope (SIL Open Font Licence), latin, all weights in one file
    head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="author" content="MTG">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}"><link rel="alternate" hreflang="de" href="{SITE}/prenet/was-ist-prenet/"><link rel="alternate" hreflang="x-default" href="{URL}">
<meta name="theme-color" content="#070c22">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="article"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(OG_T)}">
<meta property="og:description" content="{esc(OG_D)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{og}"><meta property="og:image:secure_url" content="{og}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="What is PRENET? One registration, four structures: MTG's guide at mtgtribe.com/prenet/what-is-prenet">
<meta property="article:published_time" content="{PUBLISHED}T09:00:00+02:00"><meta property="article:modified_time" content="{MODIFIED}T09:00:00+02:00">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(OG_T)}">
<meta name="twitter:description" content="{esc(OG_D)}">
<meta name="twitter:image" content="{og}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preload" href="{FONT}" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://media.bitcoinwealthpays.com">
<link rel="stylesheet" href="{a('/assets/tribe/mtg-player.css')}">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))document.documentElement.classList.add('js');setTimeout(function(){{if(!window.__rvok)document.documentElement.classList.add('rv-all')}},2500);</script>
<style>@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({FONT}) format('woff2')}}{css}</style>
<script type="application/ld+json">{jsonld()}</script>
</head>
<body>
'''
    return head + body + '\n</body>\n</html>\n'

def video_ld(k):
    v = VIDS[k]; ms = v['moments']
    return {'@type': 'VideoObject', '@id': URL + '#video-' + k, 'name': v['name'], 'description': v['desc'],
            'thumbnailUrl': [SITE + f'/prenet/img/{v["cover"]}-cover-1280.webp'], 'uploadDate': v['uploaded'], 'duration': v['iso'],
            'contentUrl': MEDIA + v['file'], 'embedUrl': URL + '#' + v['fig'], 'inLanguage': 'en',
            'author': {'@id': URL + '#prenet'}, 'publisher': {'@id': SITE + '/#tribe'},
            'hasPart': [{'@type': 'Clip', 'name': t, 'startOffset': s, 'endOffset': ms[i + 1][0] if i + 1 < len(ms) else v['sec'],
                         'url': f'{URL}?t={s}#{v["fig"]}'} for i, (s, t) in enumerate(ms)]}

def jsonld():
    mtg = {'@id': SITE + '/altruva/#mtg'}
    img = {'@type': 'ImageObject', 'url': SITE + '/prenet/img/og-prenet-guide.jpg', 'width': 1200, 'height': 630}
    prenet = {'@type': 'Organization', '@id': URL + '#prenet', 'name': 'PRENET', 'alternateName': ['PreNet', 'PRENET, The Ultimate Network'],
              'legalName': 'PreNet Enterprise Systems UG (haftungsbeschränkt)', 'url': 'https://prenet.world',
              'address': {'@type': 'PostalAddress', 'addressLocality': 'Berlin', 'addressCountry': 'DE'},
              'identifier': {'@type': 'PropertyValue', 'propertyID': 'Handelsregister', 'value': 'Amtsgericht Charlottenburg HRB 284602 B'},
              'slogan': "Build once. Connect to what's next.",
              'description': 'A free community network in pre-launch: one free registration places members in four structures (Matrix, Global Line, '
                             'Unilevel and Binary), and partner projects connect later by opt-in.'}
    g = [
     {'@type': 'Article', '@id': URL + '#article', 'headline': 'What Is PRENET? How It Works, Is It Legit, And How To Join Free',
      'description': DESC, 'url': URL, 'mainEntityOfPage': {'@id': URL + '#webpage'}, 'image': img, 'inLanguage': 'en',
      'datePublished': PUBLISHED + 'T09:00:00+02:00', 'dateModified': MODIFIED + 'T09:00:00+02:00', 'author': mtg, 'publisher': {'@id': SITE + '/#tribe'},
      'about': {'@id': URL + '#prenet'}, 'video': [{'@id': URL + '#video-' + k} for k in VIDS],
      'keywords': 'PRENET, PreNet, what is PRENET, how PRENET works, is PRENET legit, PRENET registration, join PRENET free, PRENET review, PRENET presentation PDF, '
                  'PRENET 4 Sleeping Giants, PRENET roadmap, PRENET One Community Infinite Worlds, PRENET official film, PRENET digital worlds, PRENET phases, NEX Generation Systems, Next Generation Systems, AURIVA, PAIOS, PRENET Powerline'},
     {'@type': 'WebPage', '@id': URL + '#webpage', 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en', 'isPartOf': {'@id': SITE + '/#website'},
      'breadcrumb': {'@id': URL + '#breadcrumb'}, 'primaryImageOfPage': img, 'datePublished': PUBLISHED, 'dateModified': MODIFIED,
      'author': mtg, 'about': {'@id': URL + '#prenet'}, 'mainEntity': {'@id': URL + '#article'}, 'hasPart': {'@id': URL + '#presentation'}},
     {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'PRENET', 'item': B.URL},
        {'@type': 'ListItem', 'position': 3, 'name': 'What Is PRENET?', 'item': URL}]},
     {'@type': 'ItemList', '@id': URL + '#roadmap', 'name': "PRENET roadmap: the 4 Sleeping Giants", 'itemListOrder': 'https://schema.org/ItemListOrderAscending',
      'description': 'The four phases in which partner projects activate the four PRENET structures.', 'url': URL + '#next',
      'itemListElement': [{'@type': 'ListItem', 'position': g['n'], 'url': URL + '#next',
                           'name': f"Phase {g['n']}: {g['s']} activated, {g['proj']}", 'description': g['line'] + ' ' + g['note']} for g in GIANTS]},
     {'@type': 'FAQPage', '@id': URL + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in FAQ]},
     {'@type': 'HowTo', '@id': URL + '#join', 'name': 'How to join PRENET for free', 'description': "Register with PRENET free, with MTG as your sponsor.",
      'totalTime': 'PT2M', 'estimatedCost': {'@type': 'MonetaryAmount', 'currency': 'USD', 'value': '0'},
      'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': t, 'text': d, 'url': f'{URL}#step-{i + 1}'} for i, (t, d) in enumerate(STEPS)]},
     prenet,
     {'@type': 'DigitalDocument', '@id': URL + '#presentation', 'name': 'PRENET Presentation: Infinite Worlds and NEX Generation Systems (PDF)',
      'description': "PRENET's newest presentation in 30 slides (13 December 2026): why PRENET builds the community first, the 4 Sleeping Giants "
                     "(Matrix, Unilevel, Powerline and Binary), and its first project, NEX Generation Systems: the AI workspace, templates, "
                     "the NEX Generation Systems University and the Global Gallery.", 'datePublished': '2026-12-13',
      'url': SITE + PDF, 'encodingFormat': 'application/pdf', 'inLanguage': 'en', 'creator': {'@id': URL + '#prenet'},
      'thumbnailUrl': SITE + '/prenet/img/prenet-nex-slide-01-1280.webp', 'isPartOf': {'@id': URL + '#webpage'}},
     {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'MTG TRIBE', 'publisher': {'@id': SITE + '/#tribe'}},
     {'@type': 'Person', '@id': SITE + '/altruva/#mtg', 'name': 'MTG', 'alternateName': ['MusaTheGiant', 'Musa the Giant'],
      'jobTitle': 'Your Digital Architect', 'url': 'https://www.musathegiant.com', 'image': SITE + '/assets/tribe/mtg-photo-720.jpg?v=2',
      'sameAs': ['https://www.musathegiant.com', 'https://www.tiktok.com/@joinmtgtribe', 'https://www.youtube.com/@mtgtribe', 'https://www.facebook.com/mtgtribe', 'https://t.me/mtgtribe']},
     {'@type': 'Organization', '@id': SITE + '/#tribe', 'name': 'MTG TRIBE', 'url': SITE + '/',
      'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/icon-512.png', 'width': 512, 'height': 512}, 'founder': mtg,
      'sameAs': ['https://www.tiktok.com/@joinmtgtribe', 'https://www.youtube.com/@mtgtribe', 'https://t.me/mtgtribe', 'https://www.facebook.com/mtgtribe']},
    ] + [video_ld(k) for k in VIDS]
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')

def sitemap_url():
    def x(s): return html.escape(s, quote=False)
    vs = ''.join(f'<video:video><video:thumbnail_loc>{SITE}/prenet/img/{v["cover"]}-cover-1280.webp</video:thumbnail_loc><video:title>{x(v["name"])}</video:title>'
                 f'<video:description>{x(v["desc"])}</video:description><video:content_loc>{MEDIA}{v["file"]}</video:content_loc><video:duration>{v["sec"]}</video:duration>'
                 f'<video:publication_date>{v["uploaded"]}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>' for v in VIDS.values() if not v.get('page'))
    return (f'<url><loc>{URL}</loc><lastmod>{MODIFIED}</lastmod><image:image><image:loc>{SITE}/prenet/img/og-prenet-guide.jpg</image:loc>'
            f'<image:title>What is PRENET? One registration, four structures</image:title></image:image>'
            f'<image:image><image:loc>{SITE}/prenet/img/prenet-nex-slide-01-1280.webp</image:loc><image:title>PRENET Presentation: Infinite Worlds and NEX Generation Systems (PDF)</image:title></image:image>{vs}</url>'
            f'\n<url><loc>{SITE}{PDF}</loc><lastmod>{MODIFIED}</lastmod></url>'
            f'\n<url><loc>{SITE}{PDF_OLD}</loc><lastmod>{MODIFIED}</lastmod></url>')

if __name__ == '__main__':
    out = page()
    bad = [c for c in ('—', '–') if c in out]
    if bad: sys.exit('em or en dash found in the guide: ' + repr(bad))
    if PREVIEW:
        dst = sys.argv[1]; os.makedirs(dst, exist_ok=True)
        out = out.replace('href="/assets/favicon-32.png?v=2"', 'href="assets/favicon-32.png?v=2"').replace('href="/assets/apple-touch-icon.png?v=2"', 'href="assets/apple-touch-icon.png?v=2"')
        out = re.sub(r'(src|srcset)="/(prenet|assets)/', r'\1="\2/', out)
        out = re.sub(r'(, )/(prenet|assets)/', r'\1\2/', out)
        out = re.sub(r'href="/(prenet|assets)/([^"]*\.(?:css|webp|jpg|png|woff2))', r'href="\1/\2', out)
        out = out.replace('url(/prenet/fonts/', 'url(prenet/fonts/')
        out = re.sub(r'href="/(?!/)', 'href="https://mtgtribe.com/', out)
        out = out.replace('<title>' + esc(TITLE) + '</title>', '<title>PRENET Guide Preview</title>\n<link rel="artifact-thumbnail" href="prenet/img/og-prenet-guide.jpg">')
        for tag in ('<!doctype html>\n', '<html lang="en">\n', '<head>\n', '<meta charset="utf-8">\n',
                    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n', '</head>\n', '<body>\n', '\n</body>', '\n</html>'):
            assert tag in out, tag
            out = out.replace(tag, '', 1)
        open(os.path.join(dst, 'index.html'), 'w').write(out)
        for rel in re.findall(r'(?:src|href|srcset)="((?:prenet|assets)/[^"?]+)', out) + re.findall(r', ((?:prenet|assets)/[^ "?]+)', out):
            s_, d_ = os.path.join(B.REPO, rel), os.path.join(dst, rel)
            if os.path.exists(s_) and not os.path.exists(d_):
                os.makedirs(os.path.dirname(d_), exist_ok=True); shutil.copy(s_, d_)
        print('preview written to', dst)
    else:
        d = os.path.join(B.REPO, 'prenet', 'what-is-prenet'); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(out)
        print('prenet/what-is-prenet/index.html', len(out) // 1024, 'KB')
