"""Builds mtgtribe.com/prenet/what-is-prenet/: MTG's PRENET guide, the page that answers every search about PRENET (MTG, 3 Dec 2026).

python3 prenet/_build/guide.py                       writes prenet/what-is-prenet/index.html (build.py's sitemap step adds its entry)
PN_PREVIEW=1 python3 prenet/_build/guide.py <dir>    writes the private preview copy

MTG, 3 Dec 2026: "optimize the search engine optimization ... when people search for anything to do with prenet ... What is prenet?
How does prenet works? Is it a scam? ... outrank whatever else ... Google search results and AI search results ... optimize the videos".
The capture page (mtgtribe.com/prenet) stays ONE clean screen (MTG, 2 Dec 2026: never add sections, FAQs or long copy back), so the
answers live here, on their own page, and every button here leads to the capture page's form (/prenet/#claim).

How it is built to be found (the skill library's ai-search.md): every section is a question people type, answered in its first
sentence; facts are dated and sourced (the German company and trade mark registers, PRENET's back office, its official videos and
presentation); MTG's first-hand experience (registered 22 Nov 2026); PRENET's two longer official videos with key moments;
structured data for the article, the FAQ, the steps to join, both videos (with their moments) and the breadcrumb. Nothing hidden,
no keyword lists. PRENET's own rules apply to every line: never income, earnings or money (members who talk income can be excluded).
The total member count is left out (the capture page keeps MTG's 100,000+), and so is the managing director's name.
No em or en dashes anywhere."""
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B   # the capture page's helpers: a(), esc(), bar(), SPRITE, VIDEOS, REF, MEDIA

SITE, REF, MEDIA, esc, a = B.SITE, B.REF, B.MEDIA, B.esc, B.a
URL = SITE + '/prenet/what-is-prenet/'
CLAIM = '/prenet/#claim'
PREVIEW = os.environ.get('PN_PREVIEW') == '1'
PUBLISHED = '2026-12-03'
MODIFIED = '2026-12-03'
CHECKED = '3 December 2026'
SHORT = '3 Dec 2026'  # the badge: one line on a phone

TITLE = 'What Is PRENET? How It Works, Is It Legit & How to Join Free'
DESC = ('PRENET explained in plain words: what it is, how one free registration places you in four structures, '
        'who runs it, is it legit, and how to join free.')
OG_T = 'What Is PRENET? How it works, is it legit, how to join free'
OG_D = 'PRENET in plain words: one free registration, four structures, the company behind it, and the steps to join with MTG.'

# ------------------------------------------------------------------ the two videos on this page (PRENET's own, both 16:9)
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
 'book': '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
 'spark': '<path d="M9.94 14.06 4 20"/><path d="m14.5 4.5 1.4 3.1 3.1 1.4-3.1 1.4-1.4 3.1-1.4-3.1-3.1-1.4 3.1-1.4z"/><path d="M5 3v4"/><path d="M3 5h4"/>',
 'chat': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 'quote': '<path d="M16 3a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2 1 1 0 0 1 1 1v1a2 2 0 0 1-2 2 1 1 0 0 0-1 1v2a1 1 0 0 0 1 1 6 6 0 0 0 6-6V5a2 2 0 0 0-2-2z"/><path d="M5 3a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2 1 1 0 0 1 1 1v1a2 2 0 0 1-2 2 1 1 0 0 0-1 1v2a1 1 0 0 0 1 1 6 6 0 0 0 6-6V5a2 2 0 0 0-2-2z"/>',
 'up': '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
}
SPRITE = B.SPRITE.replace('</defs>', ''.join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>'
    for k, v in MORE.items()) + '</defs>', 1)
def ic(name, cls=''): return f'<svg class="ic{(" " + cls) if cls else ""}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'
def tick(): return '<span class="tick" aria-hidden="true">' + ic('check') + '</span>'

def media(f): return MEDIA + f   # the preview plays the same public files

# ------------------------------------------------------------------ a video in the laptop, with its moments under it
def video(k, eager=False):
    v = VIDS[k]
    s640, s1280 = f'/prenet/img/{v["cover"]}-cover-640.webp', f'/prenet/img/{v["cover"]}-cover-1280.webp'
    img = (f'<img src="{a(s640)}" srcset="{a(s640)} 640w, {a(s1280)} 1280w" sizes="(max-width:860px) 92vw, 760px" width="1280" height="720" '
           f'loading="{"eager" if eager else "lazy"}"{" fetchpriority=\"high\"" if eager else ""} decoding="async" alt="{esc(v["t"])}: the video\'s cover">')
    hd = f' data-src-hd="{media(v["hd"])}"' if v.get('hd') else ''
    btn = (f'<button type="button" class="vplay pulse" data-code="{k}" data-src="{media(v["file"])}"{hd} aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}">'
           '<span class="pbtn"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-pf"/></svg></span></button>')
    lis = ''.join(f'<li><a href="?t={s}#{v["fig"]}" data-at="{s}" data-for="{v["fig"]}"><time datetime="PT{s // 60}M{s % 60}S">{mmss(s)}</time>'
                  f'<span>{esc(t)}</span></a></li>' for s, t in v['moments'])
    return (f'<figure class="vid mtgp" id="{v["fig"]}"><div class="pl pl-h"><div class="pl-dev">{B.bar(v["bar"], v["d"])}<div class="pl-scr">{img}{btn}</div></div>'
            f'<i class="pl-deck" aria-hidden="true"><i></i></i></div><figcaption class="sr">{esc(v["name"])}</figcaption></figure>'
            f'<div class="moments"><p class="mh">{ic("play")}Key Moments: Tap One To Jump There</p><ol>{lis}</ol></div>')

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
    return f'<svg class="st" viewBox="0 0 {W} {h}" role="img" aria-hidden="true">{"".join(L)}{"".join(N)}</svg>'

# ------------------------------------------------------------------ the words
FACTS = [
 ('Cost To Join', 'Free, no purchase needed'),
 ('Who Runs It', 'PreNet Enterprise Systems UG (haftungsbeschränkt), Berlin, Germany'),
 ('Company Register', 'Amtsgericht Charlottenburg, HRB 284602 B'),
 ('Trade Mark', 'PRENET, registered 6 August 2026 (DPMA, Germany)'),
 ('Structures', '4 at once: Matrix, Global Line, Unilevel, Binary'),
 ('Where', 'Members in 228 countries on 6 continents'),
 ('Languages', '38 (the presentation in 32)'),
 ('Stage', 'Pre-launch, free registration open'),
 ('Sponsor', 'Needed: a member\'s invitation link'),
 ('Official Website', 'prenet.world'),
]

TOC = [('video', 'Watch The Intro'), ('what', 'What Is PRENET?'), ('how', 'How Does It Work?'), ('structures', 'The Four Structures'),
       ('join', 'How To Join Free'), ('legit', 'Is PRENET Legit?'), ('pay', 'Does PRENET Pay You?'), ('next', 'What Is Coming'),
       ('ranks', 'Ranks And Careers'), ('countries', 'Where It Is Growing'), ('faq', 'Questions And Answers'), ('sources', 'Sources')]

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

CHECKS = [
 ('A registered German company', 'PreNet Enterprise Systems UG (haftungsbeschränkt), Berlin, in the company register of the Amtsgericht '
  'Charlottenburg under HRB 284602 B, first entered on 4 March 2026.'),
 ('A registered trade mark', 'The word mark PRENET, German Patent and Trade Mark Office (DPMA) file 3020262065201, registered on 6 August 2026.'),
 ('Free to join', 'No purchase is needed to register.'),
 ('No income promise', "PRENET's own small print says signing up is not a promise of income."),
 ('Not an investment', 'PRENET says no money is invested in it and no returns are promised.'),
 ('Your choice, every time', 'Each partner project opens only if you opt in.'),
 ('Fair use rules', 'Spam, false promises and aggressive advertising can get a member excluded.'),
]

STRUCTS = [
 ('matrix', 'Matrix', 'Three places under each member, filled level by level. The people you invite and the people placed from above fill it. '
  'The back office shows it as a 3x3 matrix.'),
 ('line', 'Global Line', 'One line of every member in the world, in the order they registered. Everyone who registers after you is in your line, '
  'wherever they live. The back office counts them as Joined After Me.'),
 ('uni', 'Unilevel', 'Your direct partners, the people you invite yourself, and the people they invite. It shows your own effort.'),
 ('binary', 'Binary', 'Two teams, left and right. You choose where a new partner goes, or PRENET places them automatically in the smaller team, '
  'which keeps both sides growing.'),
]

RANKS = [('Fusor', 'Start', 'Start', 'Start'), ('Starter', '50', '3 + 25', '5'), ('Builder', '200', '8 + 100', '10'), ('Leader', '800', '15 + 400', '25'),
         ('Diamond', '2,000', '25 + 1,000', '50'), ('Titan', '10,000', '35 + 5,000', '100'), ('Supreme', '20,000', '50 + 10,000', '200'),
         ('Architect', '50,000', '75 + 25,000', '350'), ('Legend', '100,000', '100 + 50,000', '500'), ('Imperator', '200,000', '150 + 100,000', '1,000'),
         ('Network Icon', '500,000', '250 + 250,000', '2,000'), ('Mastermind', '1,000,000', '500 + 500,000', '5,000'),
         ('Apex of PreNet', '2,000,000', '1,000 + 1,000,000', '10,000')]
STEPS = [(tc(t), d) for t, d in STEPS]

COUNTRIES = [('Philippines', 11466), ('South Africa', 8413), ('Nigeria', 6194), ('Germany', 6158), ("Côte d'Ivoire", 6057), ('India', 5398),
             ('United States', 3266), ('Benin', 2917), ('Togo', 2627)]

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
 ('What is the PRENET Global Line?', 'The Global Line is one line of every PRENET member worldwide, in the order they registered. Everyone who '
  'registers after you is in your Global Line, whoever invited them. The dashboard calls it OneLine and counts these members as Joined After Me. '
  "PRENET's videos also call it the Power Line or the Monoline."),
 ('What is spillover in PRENET?', 'Spillover is when someone above you places a new member in your team, so your team grows from your own '
  'invitations and from above. You see it in the Matrix and the Binary, and in the Global Line everyone who joins after you counts.'),
 ('When does PRENET launch?', 'Public registration opened worldwide in November 2026, and PRENET still calls this stage the pre-launch. During '
  'the pre-launch, members build their structures. When it ends, every structure is carried over in full into the new system, where partner projects '
  'open by opt-in.'),
 ('Is prenet.world the official PRENET website?', "Yes. prenet.world is PRENET's official website, where you register and log in "
  '(prenet.world/login). The older address prenet.io forwards there. mtgtribe.com/prenet is MTG\'s own page as an independent member.'),
 ('What is NEX Generation Systems?', 'NEX Generation Systems is the first project PRENET names: an AI workspace in preparation, where you describe '
  'what you need in everyday words and an AI Director picks the right AI tools to write, design and make videos. It is separate from PRENET and '
  'opens by opt-in only.'),
 ('In which languages is PRENET available?', "PRENET's back office says it is available worldwide in 38 languages, and its business "
  'presentation can be viewed or downloaded in 32 of them (3 December 2026).'),
 ('Can I join if someone else invited me?', 'Yes, and please use their link: it keeps you with the person who told you about PRENET. '
  'This page is for people who would like MTG as their sponsor.'),
 ('How do I contact PRENET support?', "PRENET's support email, shown in the back office, is support@prenet.world. For help with registering "
  'through MTG, leave your WhatsApp number on mtgtribe.com/prenet and MTG contacts you there.'),
]

FAQ = [(tc(q), ans) for q, ans in FAQ]

NEX = [
 ('spark', 'NEX Generation Systems', 'An AI workspace in preparation. Describe what you need in everyday words, and its AI Director picks the right AI '
  "tools and agents to write emails, flyers and social posts, and to make presentations, websites, images and videos. PRENET's presentation also "
  'shows NEX University (learning by doing) and a NEX competition platform for creators.'),
 ('shield', 'PAIOS', "Named in PRENET's official intro as one of the next projects, and registered as a trade mark by the company behind PRENET. "
  'The details are not public yet: I will add them here as soon as PRENET shares them.'),
 ('globe', 'Project Areas', "PRENET's presentation names the areas it is preparing: artificial intelligence, software and SaaS, health and wellness, "
  'tech innovations, gaming and entertainment, and immersive learning.'),
]

SOURCES = [
 ('PRENET, the official website', 'https://prenet.world'),
 ('German company register entry: PreNet Enterprise Systems UG (haftungsbeschränkt), HRB 284602 B (via North Data)',
  'https://www.northdata.de/PreNet%20Enterprise%20Systems%20UG,%20Berlin/Amtsgericht%20Charlottenburg%20(Berlin)%20HRB%20284602%20B'),
 ('German trade mark register (DPMA): the PRENET word mark, file 3020262065201', 'https://register.dpma.de/DPMAregister/marke/register/3020262065201/DE?lang=en'),
 ("MTG's PRENET back office: Getting Started, Network Plans, Career and Ranks, Partners per Country (seen on 3 December 2026)", None),
 ("PRENET's official videos (the 2:54 intro, the 4:12 explainer, the 1:33 teaser) and its business presentation (23 slides)", None),
]

def page():
    css = open(os.path.join(HERE, 'guide.css')).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '', css)
    js = open(os.path.join(HERE, 'guide.js')).read()
    sky = open(os.path.join(HERE, 'sky.js')).read()
    mtgv = {k: {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': 'h'} for k, v in VIDS.items()}
    claim = lambda txt='Claim My Free Place', cls='cta': f'<a class="{cls}" href="{CLAIM}">{txt} {ic("arrow", "go")}</a>'
    face = a('/assets/tribe/mtg-face-200.webp')
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in TOC)
    facts = ''.join(f'<div><dt>{t}</dt><dd>{esc(d) if t != "Official Website" else "<a href=\"https://prenet.world\" target=\"_blank\" rel=\"noopener\">prenet.world</a>"}</dd></div>' for t, d in FACTS)
    steps = ''.join(f'<li id="step-{i + 1}"><span class="num" aria-hidden="true">{i + 1}</span><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>' for i, (t, d) in enumerate(STEPS))
    checks = ''.join(f'<li>{tick()}<p><b>{esc(t)}.</b> {esc(d)}</p></li>' for t, d in CHECKS)
    structs = ''.join(f'<article class="card sc"><h3>{t}</h3>{struct_svg(k)}<p>{esc(d)}</p></article>' for k, t, d in STRUCTS)
    ranks = ''.join(f'<tr{" class=\"me\"" if r == "Builder" else ""}><th scope="row"><span class="rn">{i + 1}</span>{esc(r)}</th><td data-s="Team">{tc_}</td>'
                    f'<td data-s="Network">{nc}</td><td data-s="Firstline">{fc}</td></tr>' for i, (r, tc_, nc, fc) in enumerate(RANKS))
    top = COUNTRIES[0][1]
    bars = ''.join(f'<li{" class=\"za\"" if n == "South Africa" else ""}><span class="cn">{esc(n)}</span><span class="bar"><i style="width:{v / top * 100:.1f}%"></i></span>'
                   f'<span class="cv">{v:,}</span></li>' for n, v in COUNTRIES)
    faq = ''.join(f'<details{" open" if i == 0 else ""}><summary><h3>{esc(q)}</h3>{ic("chev", "cv")}</summary><p>{esc(ans)}</p></details>' for i, (q, ans) in enumerate(FAQ))
    nex = ''.join(f'<article class="card nx">{ic(i)}<h3>{t}</h3><p>{esc(d)}</p></article>' for i, t, d in NEX)
    src = ''.join(f'<li>{(f"<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">{esc(t)}</a>") if u else esc(t)}</li>' for t, u in SOURCES)
    R = f'href="{REF}" rel="sponsored noopener" target="_blank"'
    body = f'''<a class="skip" href="#main">Skip to the guide</a>
<div class="sky" aria-hidden="true"><canvas></canvas></div>
{SPRITE}
<header class="top">
 <a class="home" href="/prenet/" aria-label="MTG's PRENET page"><img class="logo" src="{a('/prenet/img/prenet-logo-176.webp')}" srcset="{a('/prenet/img/prenet-logo-176.webp')} 1x, {a('/prenet/img/prenet-logo-352.webp')} 2x" width="176" height="44" alt="PRENET, The Ultimate Network"></a>
 <span class="inv"><img src="{face}" width="28" height="28" alt=""><span class="it">Invited By </span><b>MTG</b></span>
 {claim('Join Free', 'cta sm')}
</header>

<main id="main">
<article>
<header class="hero">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">MTG TRIBE</a><span aria-hidden="true">/</span><a href="/prenet/">PRENET</a><span aria-hidden="true">/</span><span aria-current="page">What Is PRENET?</span></nav>
 <p class="tag"><i aria-hidden="true"></i>Independent Guide · {SHORT}</p>
 <h1>What Is PRENET? <span class="g">How It Works, Is It Legit, And How To Join Free</span></h1>
 <p class="answer"><b>PRENET (also written PreNet) is a free community network, run by a registered company in Berlin, Germany.</b> You register once, for free, and PRENET places you in four team structures at the same time: Matrix, Global Line, Unilevel and Binary. New projects connect to the network later, and you decide which ones you join. PRENET is in pre-launch: there is nothing to buy, and no payouts, inside PRENET.</p>
 <div class="acts">{claim()}<a class="alt" href="#video">{ic('pf')}Watch The 2:54 Intro</a></div>
 <p class="by"><img src="{face}" width="40" height="40" alt="MTG"><span>By <b>MTG</b>, Your Digital Architect, an independent PRENET member since 22 November 2026. <time datetime="{MODIFIED}">Updated {CHECKED}</time>.</span></p>
</header>

<section class="glance" aria-labelledby="glance-h">
 <h2 id="glance-h">PRENET At A Glance</h2>
 <dl>{facts}</dl>
</section>

<nav class="toc" aria-labelledby="toc-h"><h2 id="toc-h">{ic('book')}On This Page</h2><ol>{toc}</ol></nav>

<section class="sec" id="video" aria-labelledby="video-h">
 <h2 id="video-h">Watch: What Is PRENET? (Official Intro, 2:54)</h2>
 <p>PRENET's own intro, in under three minutes. Tap a moment under the video to jump straight to it.</p>
 {video('intro', True)}
</section>

<section class="sec" id="what" aria-labelledby="what-h">
 <h2 id="what-h">What Is PRENET, In Plain Words?</h2>
 <p class="lead"><b>PRENET is a place to build your network before the next project arrives.</b> Normally a network is built around one company. When that company changes or closes, everyone starts again from zero with the next one. PRENET turns that order around: first the community, then the projects.</p>
 <div class="vs">
  <div class="card old"><h3>The Old Way</h3><ol><li>A company launches a product.</li><li>You build a team around it.</li><li>The company changes or closes.</li><li>You start again from zero: same contacts, same doubts.</li></ol></div>
  <div class="card new"><h3>The PRENET Way</h3><ol><li>You join free and take your position.</li><li>The community grows across countries.</li><li>New projects open inside the network.</li><li>You choose the ones that fit you. Your community stays.</li></ol></div>
 </div>
 <div class="pic card"><p class="ph">{ic('info')}Picture It Like This</p>
  <p>Think of a big new stadium that opens its doors before the first match is even announced. Walking in is free, and the seat you take is yours. Everyone who arrives after you sits in the rows behind you. When matches are announced later, you decide which ones you want to watch, from the seat you already have.</p>
  <p class="diff">One difference: a stadium seat is about the view, while a PRENET position is about people, the members who join after you and the people you invite. And nothing is sold at the door.</p></div>
</section>

<section class="sec" id="how" aria-labelledby="how-h">
 <h2 id="how-h">How Does PRENET Work?</h2>
 <p class="lead"><b>You register once, free, with a member's invitation link, and PRENET places you in four structures at the same time.</b> Your place is set by the moment you register: everyone who registers after you is added below you. When partner projects open, the structure built in PRENET is carried into them, so your team comes with you. You only take part in a project if you opt in.</p>
 <h3 class="sub">The Three Phases</h3>
 <ol class="phases">
  <li><span class="num" aria-hidden="true">1</span><div><h4>Build Phase (Pre-Launch)</h4><p>Invite people, build your structure, and see spillover place members in your team.</p></div></li>
  <li><span class="num" aria-hidden="true">2</span><div><h4>Structure Transfer</h4><p>When the pre-launch time ends, every structure that was built is carried over in full into the new system.</p></div></li>
  <li><span class="num" aria-hidden="true">3</span><div><h4>One Login For Everything</h4><p>Your PRENET account becomes your login for every partner project. No new sign-up each time.</p></div></li>
 </ol>
 <h3 class="sub">Watch: How PRENET Works (Official Explainer, 4:12)</h3>
 {video('how')}
</section>

<section class="sec" id="structures" aria-labelledby="structures-h">
 <h2 id="structures-h">What Are The Four PRENET Structures?</h2>
 <p class="lead"><b>One free registration places you in all four at once: Matrix, Global Line, Unilevel and Binary.</b> Each one counts your team in a different way, and your back office shows all four side by side. In the drawings, the gold circle is you.</p>
 <div class="grid4">{structs}</div>
 <div class="pic card"><p class="ph">{ic('users')}What Is Spillover?</p>
  <p>Spillover is when someone above you places a new member in your team. In my own back office on 3 December 2026, my Binary team had 15 people, but only 13 came through my own invitations. The other 2 were placed there from above.</p>
  <p class="diff">And the Global Line: I registered on 22 November 2026. By 3 December 2026, <b>64,863 people had joined PRENET after me</b>, and every one of them sits after me in the Global Line.</p></div>
</section>

<section class="sec" id="join" aria-labelledby="join-h">
 <h2 id="join-h">How Do I Join PRENET For Free?</h2>
 <p class="lead"><b>It is free, it takes about 2 minutes, and you need a sponsor's link.</b> Here are the steps, with me as your sponsor.</p>
 <ol class="steps">{steps}</ol>
 <p class="fair">{ic('info')}<span>Invited by someone else? Please use their link. That is fair, and it keeps you with the person who told you about PRENET.</span></p>
 <div class="acts c">{claim()}</div>
</section>

<section class="sec" id="legit" aria-labelledby="legit-h">
 <h2 id="legit-h">Is PRENET Legit Or A Scam?</h2>
 <p class="lead"><b>Here are the facts you can check yourself, today.</b> PRENET is run by a company in the German company register, its name is a registered German trade mark, registration is free, and PRENET does not ask you to invest or promise you income. It is also new: the company was registered in March 2026 and PRENET is still in pre-launch, so it has no long track record yet. Look at the facts below and decide for yourself.</p>
 <h3 class="sub">Facts You Can Check</h3>
 <ul class="checks">{checks}</ul>
 <div class="pic card"><p class="ph">{ic('info')}Good To Know</p>
  <ul class="plain"><li>Some online reviews say PRENET does not show who runs it. The public company register does: see the first fact above.</li>
  <li>Automatic website checkers often score new websites low, because of signals like a young domain or private owner details. Those scores are not a review of the business.</li>
  <li>Partner projects will come with their own products, prices and terms. Read them before you opt in, and join only what fits you.</li></ul></div>
 <blockquote class="me card"><p>{ic('quote')}I registered on 22 November 2026. It cost me nothing, nobody asked me for money, and I can see my four structures in my back office every day.</p><footer><img src="{face}" width="36" height="36" alt=""><span><b>MTG</b>, Your Digital Architect</span></footer></blockquote>
</section>

<section class="sec" id="pay" aria-labelledby="pay-h">
 <h2 id="pay-h">Does PRENET Pay You?</h2>
 <p class="lead"><b>No, not inside PRENET.</b> PRENET says it is not an income system: there are no products, commissions or payouts inside PRENET, and signing up is not a promise of income. What you build in PRENET is your position and your network. Partner projects that connect later will each have their own products, conditions and rules, and you decide, project by project, whether you want to take part.</p>
</section>

<section class="sec" id="next" aria-labelledby="next-h">
 <h2 id="next-h">What Is Coming To PRENET?</h2>
 <p class="lead"><b>PRENET is being built as the community layer for future projects, products and services.</b> The first project it names is NEX Generation Systems, and PAIOS is the second name in its intro video. Each one opens only by opt-in, with its own terms.</p>
 <div class="grid3">{nex}</div>
</section>

<section class="sec" id="ranks" aria-labelledby="ranks-h">
 <h2 id="ranks-h">What Are The PRENET Ranks?</h2>
 <p class="lead"><b>PRENET has 13 ranks and three careers. Your main rank is the highest rank you reach in any of the three.</b> A rank is recognition inside PRENET, not a payout.</p>
 <ul class="careers"><li><b>Team Career:</b> your whole team, counted by PRENET's 40/40/20 principle across your legs.</li><li><b>Network Career:</b> your direct partners and your team size together.</li><li><b>Firstline Career:</b> only the people you registered yourself.</li></ul>
 <div class="tw"><table class="rt"><caption class="sr">The 13 PRENET ranks and what each career asks for</caption>
  <thead><tr><th scope="col">Rank</th><th scope="col">Team Career<small>team</small></th><th scope="col">Network Career<small>direct + team</small></th><th scope="col">Firstline Career<small>direct</small></th></tr></thead>
  <tbody>{ranks}</tbody></table></div>
 <p class="note">{ic('info')}<span>From PRENET's back office, 3 December 2026. My own rank that day: <b>Builder</b> (rank 3 of 13), reached in the Firstline Career with 10 people I registered myself.</span></p>
</section>

<section class="sec" id="countries" aria-labelledby="countries-h">
 <h2 id="countries-h">Where Is PRENET Growing?</h2>
 <p class="lead"><b>Almost everywhere: on 3 December 2026, PRENET's back office showed members in 228 countries on 6 continents.</b> These were the biggest countries that day, with South Africa second in the world:</p>
 <ol class="bars" aria-label="PRENET members per country, 3 December 2026">{bars}</ol>
</section>

<section class="sec" id="faq" aria-labelledby="faq-h">
 <h2 id="faq-h">PRENET Questions And Answers</h2>
 <div class="faq">{faq}</div>
</section>

<section class="sec end card" id="start" aria-labelledby="start-h">
 <h2 id="start-h">Ready To Take Your Free Place?</h2>
 <p>Registration is free and takes about 2 minutes. Leave your details, and PRENET opens with me as your sponsor. I'll help you find your way around your back office.</p>
 <div class="acts c">{claim()}<a class="alt" href="/group/">{ic('chat')}Get PRENET News On WhatsApp</a></div>
</section>

<section class="sec" id="sources" aria-labelledby="sources-h">
 <h2 id="sources-h">Sources</h2>
 <p>Checked on {CHECKED}. PRENET's website refuses automated reading, so its facts here come from PRENET's back office, its official videos and its business presentation.</p>
 <ul class="src">{src}</ul>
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
<script src="{a('/assets/video-return.js')}" defer></script>'''
    og = SITE + a('/prenet/img/og-prenet-guide.jpg')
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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&display=swap">
<link rel="preconnect" href="https://media.bitcoinwealthpays.com">
<link rel="stylesheet" href="{a('/assets/tribe/mtg-player.css')}">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))document.documentElement.classList.add('js');</script>
<style>{css}</style>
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
      'keywords': 'PRENET, PreNet, what is PRENET, how PRENET works, is PRENET legit, PRENET registration, join PRENET free, PRENET review'},
     {'@type': 'WebPage', '@id': URL + '#webpage', 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en', 'isPartOf': {'@id': SITE + '/#website'},
      'breadcrumb': {'@id': URL + '#breadcrumb'}, 'primaryImageOfPage': img, 'datePublished': PUBLISHED, 'dateModified': MODIFIED,
      'author': mtg, 'about': {'@id': URL + '#prenet'}, 'mainEntity': {'@id': URL + '#article'}},
     {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'PRENET', 'item': B.URL},
        {'@type': 'ListItem', 'position': 3, 'name': 'What Is PRENET?', 'item': URL}]},
     {'@type': 'FAQPage', '@id': URL + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in FAQ]},
     {'@type': 'HowTo', '@id': URL + '#join', 'name': 'How to join PRENET for free', 'description': "Register with PRENET free, with MTG as your sponsor.",
      'totalTime': 'PT2M', 'estimatedCost': {'@type': 'MonetaryAmount', 'currency': 'USD', 'value': '0'},
      'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': t, 'text': d, 'url': f'{URL}#step-{i + 1}'} for i, (t, d) in enumerate(STEPS)]},
     prenet,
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
                 f'<video:publication_date>{v["uploaded"]}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>' for v in VIDS.values())
    return (f'<url><loc>{URL}</loc><lastmod>{MODIFIED}</lastmod><image:image><image:loc>{SITE}/prenet/img/og-prenet-guide.jpg</image:loc>'
            f'<image:title>What is PRENET? One registration, four structures</image:title></image:image>{vs}</url>')

if __name__ == '__main__':
    out = page()
    bad = [c for c in ('—', '–') if c in out]
    if bad: sys.exit('em or en dash found in the guide: ' + repr(bad))
    if PREVIEW:
        dst = sys.argv[1]; os.makedirs(dst, exist_ok=True)
        out = out.replace('href="/assets/favicon-32.png?v=2"', 'href="assets/favicon-32.png?v=2"').replace('href="/assets/apple-touch-icon.png?v=2"', 'href="assets/apple-touch-icon.png?v=2"')
        out = re.sub(r'(src|srcset)="/(prenet|assets)/', r'\1="\2/', out)
        out = re.sub(r'(, )/(prenet|assets)/', r'\1\2/', out)
        out = re.sub(r'href="/(prenet|assets)/([^"]*\.(?:css|webp|jpg|png))', r'href="\1/\2', out)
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
