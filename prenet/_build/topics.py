"""Builds MTG's focused PRENET pages, one search question each, next to the full guide (MTG, 11 Dec 2026: "Build them").

python3 prenet/_build/topics.py                       writes prenet/<slug>/index.html for every page below (build.py's sitemap step adds them)
PN_PREVIEW=1 python3 prenet/_build/topics.py <dir>    writes a private preview copy of each page to <dir>/<slug>/

Why these four (the search research of 11 Dec 2026): other members' sites rank with one page per question (a login page, a matrix page,
a NEX page), and German searchers ask in German. Each page answers its question in the first sentence, links to the full guide
(mtgtribe.com/prenet/what-is-prenet/) and to the others, and every button leads to the capture page's form (/prenet/#claim).
- login: PRENET login help (prenet.world/login), the steps, what the back office shows, what to do when it fails, how to stay safe
- was-ist-prenet: the guide's core in German (hreflang de, the guide is en), PRENET is a Berlin company and German is its home market
- global-line-matrix: the Global Line (Powerline, Monoline, OneLine) and the Matrix (3x3), with spillover and MTG's own numbers
- nex-generation-systems: NEX Generation Systems (also searched as Next Generation Systems), PRENET's Phase 1 project

The guide's rules apply to every line (tools/prenet/README.md): never income, earnings or money; no total member count; no managing
director's name; only facts already checked for the guide; no em or en dashes. The videos stay listed once, on the guide: these pages
may show one, but never put a guide video's VideoObject in their structured data. The German explainer (G.VIDS['de']) lives only on
the German page, so that page lists it once, with its own VideoObject."""
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B
import menu as M
import guide as G

SITE, REF, esc, a = B.SITE, B.REF, B.esc, B.a
ic, tick, badge, sh = G.ic, G.tick, G.badge, G.sh
PREVIEW = os.environ.get('PN_PREVIEW') == '1'
PUBLISHED = '2026-12-11'
MODIFIED = '2026-12-13'
GUIDE = '/prenet/what-is-prenet/'
CLAIM = G.CLAIM
LOGIN = G.LOGIN
OG = '/prenet/img/og-prenet-guide.jpg'

# PRENET's own German explainer "PRENET erklärt" (4:17), the main video of the German page (MTG, 11 Dec 2026: "Put it live on the German page").
# It is not on the English guide, so this page lists it once: its own VideoObject below (inLanguage de). R2 bitcoinwealth-media/prenet/,
# cover from its own frame at 1:09 ("Vier Strukturen. Ein Netzwerk."), moments timed from its transcript.
G.VIDS['de'] = dict(file='prenet-was-ist-prenet-de.mp4', hd=None, cover='prenet-wasistprenet-de', d='4:17', iso='PT4M17S', sec=257, fig='v-de',
  uploaded='2026-12-11T18:00:00+02:00', page='was-ist-prenet', t='Was ist PRENET? So funktioniert die Registrierung', bar='PRENET · Was ist PRENET?',
  name='Was ist PRENET? So funktioniert die Registrierung (PRENET erklärt, Deutsch, 4:17)',
  desc=('PRENETs Erklärvideo auf Deutsch: kostenlos registrieren ohne Produktkauf, deine Position, eine Anmeldung in vier Strukturen '
        '(Unilevel, Binär, 3er-Matrix und Global Line), eine internationale Community, zuerst das Netzwerk und dann die Partnerprojekte, '
        'dein Backoffice und warum du nicht jedes Mal bei null anfängst.'),
  moments=[(0, 'Ein Netzwerk mit Perspektive'), (9, 'Kostenlos registrieren, ohne Produktkauf'), (18, 'Deine Position im Netzwerk'),
           (38, 'Eine Anmeldung, vier Strukturen'), (70, 'Eine internationale Community'), (100, 'Zuerst das Netzwerk, dann die Projekte'),
           (120, 'Partnerfirmen werden vorher geprüft'), (130, 'Bestehende Strukturen als Vorlage'), (145, 'Dein PRENET-Backoffice'),
           (163, 'Mögliche Themen: KI, Software, Gesundheit, Gaming'), (188, 'Anmeldung und Partnerangebote, der Unterschied'),
           (223, 'Die Community bleibt bestehen'), (243, 'Nie wieder bei null anfangen')])
# MTG's own PRENET dashboard walkthrough (MTG, 12 Dec 2026: "approved, put it live"): built from his screen recording of 12 Dec 2026, his V3
# voice, names hidden (tools/prenet-walkthrough). It lives only on the login page, so that page lists it once, with its own VideoObject.
G.VIDS['dash'] = dict(file='prenet-dashboard-walkthrough.mp4', hd='prenet-dashboard-walkthrough-1080p.mp4', cover='prenet-dashboard', d='3:18',
  iso='PT3M18S', sec=198, fig='v-dash', uploaded='2026-12-12T18:00:00+02:00', page='login',
  t='Your PRENET Dashboard, Click By Click', bar='MTG · PRENET Dashboard',
  name='PRENET dashboard walkthrough: your back office, click by click (3:18)',
  desc=("MTG walks you through the PRENET back office after you log in at prenet.world/login: the member count, your four structures "
        "(OneLine, Matrix, Unilevel, Binary), Joined After Me, where to copy your referral link and choose left, right or automatic placement, "
        "the official Live with PreNet webinars in many languages, partners per country, career and ranks, Getting Started, The Principle, "
        "Profile with share buttons and QR code, network trees, the leaderboard by country, the presentations in your language and Future Businesses."),
  moments=[(0, 'Welcome And What You Will See'), (22, 'Log In At prenet.world/login'), (30, 'Members Worldwide, Live'), (41, 'The Menu'),
           (46, 'Your Four Structures'), (54, 'OneLine: Who Joined After You'), (69, 'Copy Your Referral Link'), (74, 'Left, Right Or Automatic'),
           (82, 'Live With PreNet Webinars'), (92, '232 Countries, Partners Per Country'), (105, 'Career And Ranks'), (109, 'Getting Started'),
           (116, 'The Principle And NEX'), (123, 'Profile: Share Buttons And QR Code'), (128, 'Network Trees'), (131, 'Leaderboard By Country'),
           (135, 'Presentations In Your Language'), (142, 'Future Businesses'), (147, 'Recap')])
DPMA_DE = G.DPMA.replace('?lang=en', '?lang=de')

def u(slug): return f'{SITE}/prenet/{slug}/'
def claim(txt='Claim My Free Place', cls='cta'): return f'<a class="{cls}" href="{CLAIM}">{txt} {ic("arrow", "go")}</a>'
def ext(href, txt, cls=''): return f'<a{(" class=" + chr(34) + cls + chr(34)) if cls else ""} href="{href}" target="_blank" rel="noopener">{txt}</a>'
def para(*ps): return ''.join(f'<p class="rv">{p}</p>' for p in ps)
def cards(items, cls='pt card lift rv'):
    """(icon, title, words): small cards in a grid; the title is an h3."""
    return '<div class="pts tp3">' + ''.join(f'<div class="{cls}">{badge(i)}<h3 class="ct">{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'
def checks(items): return '<ul class="checks">' + ''.join(f'<li class="card lift rv">{tick()}<div><h3 class="ct">{t}</h3><p>{d}</p></div></li>' for t, d in items) + '</ul>'
def steps(items, sid='step'):
    return '<ol class="steps">' + ''.join(f'<li id="{sid}-{i + 1}" class="rv"><span class="num" aria-hidden="true">{i + 1}</span><div class="pc card lift"><h3>{t}</h3><p>{d}</p></div></li>'
                                          for i, (t, d) in enumerate(items)) + '</ol>'
def phases(items):
    return '<ol class="phases">' + ''.join(f'<li class="rv"><span class="num" aria-hidden="true">{i + 1}</span><div class="pc card"><h3 class="ct">{t}</h3><p>{d}</p></div></li>'
                                           for i, (t, d) in enumerate(items)) + '</ol>'
def note(t): return f'<p class="note rv">{ic("info")}<span>{t}</span></p>'
def section(sid, icon, head, inner, band=False):
    return (f'<section class="sec {"band" if band else "dv"}" id="{sid}" aria-labelledby="{sid}-h">\n <div class="wrap">\n  {sh(icon, sid + "-h", head)}\n  {inner}\n </div>\n</section>\n')
def watch(items):
    """Links into the guide's videos, at the moment that answers this page (the videos themselves are listed once, on the guide)."""
    return ('<ul class="wl">' + ''.join(f'<li><a class="card lift rv" href="{GUIDE}?t={s}#{fig}"><span class="mp">{ic("pf")}</span><span><b>{t}</b><small>{w}</small></span></a></li>'
                                        for s, fig, t, w in items) + '</ul>')
def spill(words):
    dots = ''.join('<i></i>' for _ in range(13)) + '<i class="up"></i><i class="up"></i>'
    return f'<p class="sp" role="img" aria-label="{words}">{dots}</p>'

# ------------------------------------------------------------------ the pages
# Each page: words for the head, the hero, the sections (html), the FAQ, and its sources. 'menu' are the in-page parts for the menu.
PAGES = {}

# ---- 1. PRENET login help
LOGIN_STEPS = [
 ('Open prenet.world/login', "Type <b>prenet.world/login</b> into your browser yourself, or tap the button on this page. The older address prenet.io forwards to prenet.world."),
 ('Type your email address', 'Use the email address you registered with. It is the same address PRENET sent your welcome email to.'),
 ('Type your password and sign in', 'Use the password you chose when you registered.'),
 ('Your back office opens', 'You see your four structures side by side, the members who joined after you, your rank and your personal invitation link.'),
]
PAGES['login'] = dict(
 lang='en', name='PRENET Login', crumb='PRENET Login',
 title='PRENET Login: How To Log In And Use Your Dashboard (Video)',
 desc=("How to log in to PRENET at prenet.world/login, a 3 minute click-by-click video of the PRENET dashboard, where to find your referral "
       "link, and what to do if you forgot your password or never got the confirmation email."),
 h1='PRENET Login <span class="g">How To Log In To Your Back Office</span>', tag='Login Help',
 answer=("<b>To log in to PRENET, open prenet.world/login and sign in with the email address and password you registered with.</b> "
         "Your back office opens straight away, with your four structures side by side. This is MTG's help page as an independent member: "
         "the login itself is only on PRENET's official website."),
 acts=f'<a class="cta" href="{LOGIN}" target="_blank" rel="noopener">Open The PRENET Login Page {ic("ext", "go")}</a><a class="alt" href="{CLAIM}">{ic("userplus")}No Account Yet? Join Free</a>',
 vis=(f'<div class="h-v">{G.video_fig("dash", True)}<p class="vcap">{ic("pf")}<span><b>Your PRENET dashboard, click by click, 3:18.</b> '
      'Your four structures, your referral link, the live webinars, the presentations and what is coming next.</span></p>'
      + G.moments('dash') + '</div>'),
 videos=['dash'],
 menu=[('userplus', 'How To Log In', 'steps'), ('layers', 'Your Back Office', 'office'), ('help', "Can't Log In?", 'help'), ('shield', 'Log In Safely', 'safe'), ('help', 'FAQ', 'faq')],
 howto=('How to log in to PRENET', 'Log in to your PRENET back office at prenet.world/login.', LOGIN_STEPS),
 faq=[
  ('Where is the PRENET login page?', "PRENET's official login page is prenet.world/login. The older address prenet.io forwards to prenet.world."),
  ('I forgot my PRENET password. What do I do?', 'Use the password reset option on prenet.world/login, then follow the email PRENET sends you. '
   'If it does not arrive, look in your spam folder.'),
  ("Why can't I log in to PRENET?", 'The most common reasons are a typing mistake in the email address or the password, an email address that is not '
   'confirmed yet, or a registration that was never finished. Check each one, reset your password if you need to, and if it still fails, '
   'email PRENET support at support@prenet.world.'),
  ("I never got PRENET's confirmation email. What now?", "Look in your spam folder first. PRENET's welcome email asks you to confirm your "
   'email address, and the confirmation link is valid for 7 days. If you still cannot find it, email support@prenet.world.'),
  ('Where do I find my PRENET referral link?', 'Log in at prenet.world/login. On your dashboard, scroll to Your Referral Link and tap Copy. '
   'Under Profile you also find share buttons and your own QR code. The video on this page shows it at 1:09.'),
  ('Can I log in to PRENET on my phone?', "Yes. Open prenet.world/login in your phone's browser and sign in the same way."),
  ('Do I need a sponsor to log in?', "No. You need a sponsor's invitation link only once, to register. After that you log in with your own "
   'email address and password.'),
  ('Can my sponsor log in for me?', 'No, and nobody should ask for your password. Your sponsor can help you find your way around while you stay '
   'signed in on your own phone or computer.'),
 ],
 sources=[('PRENET, the official login page', LOGIN),
          ("MTG's PRENET back office: Getting Started, Network Plans, Career and Ranks, Partners per Country, Joined After Me, OneLine (seen on 3 December 2026)", None),
          ("PRENET's welcome email (confirmation link valid for 7 days) and its support address, support@prenet.world, shown in the back office", None)],
)
PAGES['login']['body'] = (
 section('steps', 'userplus', 'How Do I Log In To PRENET?',
   '<p class="lead rv"><b>Four steps, and it takes less than a minute.</b> You need the email address and the password you registered with.</p>'
   + steps(LOGIN_STEPS) + f'<div class="acts c rv"><a class="cta" href="{LOGIN}" target="_blank" rel="noopener">Open The PRENET Login Page {ic("ext", "go")}</a></div>')
 + section('office', 'layers', 'What Do I See After I Log In?',
   '<p class="lead rv"><b>Your back office: everything about your place in PRENET, on one screen.</b> These are the parts I see in mine.</p>'
   + cards([('flag', 'Getting Started', 'The first steps for new members, right after you log in.'),
            ('layers', 'Network Plans', 'Your four structures side by side: Matrix, Global Line, Unilevel and Binary.'),
            ('users', 'Joined After Me', f'Everyone who registered after you, worldwide: your Global Line, which the back office calls OneLine. <a href="/prenet/global-line-matrix/">The Global Line, explained</a>.'),
            ('award', 'Career And Ranks', f'Your rank, from Fusor up to Apex of PreNet, in three careers. <a href="{GUIDE}#ranks">All 13 ranks</a>.'),
            ('globe', 'Partners Per Country', 'Where PRENET is growing, country by country.'),
            ('userplus', 'Your Referral Link', 'On the dashboard under Your Referral Link: tap Copy. You also choose where new partners land in your Binary: left, right or automatic (the smaller side).'),
            ('video', 'Live With PreNet', "PRENET's official webinars in many languages, each with its date, its time in your own time zone and a Join button."),
            ('book', 'Presentations', 'Under Tools, PreNet Media, Presentations: view or download the PRENET presentation in 32 languages.'),
            ('spark', 'Future Businesses', 'Where the partner projects will appear. Each one opens only if you choose to opt in.')])
   + note("From my own back office, 12 December 2026. PRENET can rename or move these parts as it grows. "
          '<a href="?t=0#v-dash">Watch the whole dashboard, click by click (3:18)</a>.'), band=True)
 + section('help', 'help', "Can't Log In? Here Is What To Do",
   cards([('refresh', 'Forgot Your Password?', 'Use the password reset option on the login page, then follow the email PRENET sends you. Look in your spam folder if it does not arrive.'),
          ('chat', 'Email Not Confirmed Yet?', "PRENET's welcome email asks you to confirm your email address, and the confirmation link is valid for 7 days. Look in your spam folder too."),
          ('userplus', 'No Account Yet?', f'Register first: it is free, and you need a sponsor\'s invitation link. <a href="{CLAIM}">Claim your free place</a>, with me as your sponsor.'),
          ('help', 'Still Stuck?', "Email PRENET's support at <b>support@prenet.world</b>, the address shown in the back office. Write the email address you registered with, and what you see on the screen.")]))
 + section('safe', 'shield', 'How Do I Log In Safely?',
   '<p class="lead rv"><b>Your PRENET login is yours alone.</b> Four habits keep it that way.</p>'
   + checks([('Check The Address', 'Only type your password on prenet.world. Look at the address bar before you sign in.'),
             ('Keep Your Password To Yourself', 'Nobody needs it: not PRENET support, not your sponsor, not me.'),
             ('Type The Address Yourself', 'Open prenet.world/login straight from your browser, or from the bookmark you saved.'),
             ('Nothing To Pay', 'Registering and logging in are free, and there is nothing to buy inside PRENET.')]), band=True)
)

# ---- 2. Was ist PRENET? (German)
DE_STEPS = [
 ('Sichere dir deinen kostenlosen Platz', 'Tippe auf mtgtribe.com/prenet auf „Claim My Free Place“ und gib deinen Vornamen, deine E-Mail-Adresse und deine '
  'WhatsApp-Nummer ein, damit ich dir deine Links schicken und dir helfen kann. Das Formular ist auf Englisch und dauert etwa 20 Sekunden.'),
 ('PRENETs Registrierungsseite öffnet sich', 'PRENET öffnet sich von selbst, mit mir (mtg) als Sponsor. PRENET braucht einen: Für die Registrierung '
  'brauchst du einen persönlichen Sponsor oder einen gültigen Einladungslink, und PRENET selbst ist kein Sponsor.'),
 ('Lege dein kostenloses Konto an', 'Fülle PRENETs kurzes Registrierungsformular aus und wähle ein Passwort. Es gibt nichts zu bezahlen: Die Registrierung ist kostenlos.'),
 ('Bestätige deine E-Mail-Adresse', 'Öffne die E-Mail von PRENET und bestätige deine Adresse. Du findest sie nicht? Schau in deinen Spam-Ordner.'),
 ('Logge dich ein und schau dich um', 'Logge dich auf prenet.world/login ein. Dein Backoffice zeigt deine vier Strukturen, die Mitglieder, die nach dir '
  'beigetreten sind, deinen Rang und deinen persönlichen Einladungslink.'),
 ('Teile deinen Link, wenn du möchtest', 'Ein Team aufzubauen ist deine Entscheidung. Wenn du Menschen einlädst, nutze deinen eigenen Link aus dem Backoffice '
  'und bleib ehrlich: PRENETs Fair-Use-Regeln verlangen von jedem Mitglied, auf Spam, falsche Versprechen und aggressive Werbung zu verzichten.'),
]
DE_STRUCTS = [
 ('matrix', 'Matrix', 'Drei Plätze unter jedem Mitglied, Ebene für Ebene gefüllt: von den Menschen, die du einlädst, und von Menschen, die von oben '
  'platziert werden. Das Backoffice zeigt sie als 3x3-Matrix.'),
 ('line', 'Global Line', 'Eine Linie aller Mitglieder weltweit, in der Reihenfolge ihrer Registrierung. Jeder, der sich nach dir registriert, ist in deiner '
  'Linie, egal, wo diese Person lebt. Das Backoffice zählt sie als „Joined After Me“.'),
 ('uni', 'Unilevel', 'Deine direkten Partner, also die Menschen, die du selbst einlädst, und die Menschen, die sie einladen. Hier zählt dein eigener Einsatz.'),
 ('binary', 'Binary', 'Zwei Teams, links und rechts. Du wählst, wohin ein neuer Partner kommt, oder PRENET setzt ihn automatisch ins kleinere Team, '
  'damit beide Seiten wachsen.'),
]
PAGES['was-ist-prenet'] = dict(
 lang='de', name='Was ist PRENET?', crumb='Was ist PRENET?',
 title='Was ist PRENET? Erfahrungen eines Mitglieds: So funktioniert es, ist es seriös?',
 desc=('PRENET einfach erklärt, aus Sicht eines Mitglieds: was es ist, wie dich eine kostenlose Registrierung in vier Strukturen setzt, '
       'wer dahintersteht, ob es seriös ist und wie du kostenlos beitrittst.'),
 h1='Was ist PRENET? <span class="g">So funktioniert es, ist es seriös, und so trittst du kostenlos bei</span>', tag='Unabhängiger Ratgeber',
 answer=('<b>PRENET (auch PreNet geschrieben) ist ein kostenloses Community-Netzwerk, betrieben von einer eingetragenen Firma in Berlin.</b> '
         'Du registrierst dich einmal, kostenlos, und PRENET setzt dich gleichzeitig in vier Teamstrukturen: Matrix, Global Line, Unilevel und Binary. '
         'Neue Projekte kommen später dazu, und du entscheidest selbst, bei welchen du mitmachst. PRENET ist im Pre-Launch: Innerhalb von PRENET '
         'gibt es nichts zu kaufen und keine Auszahlungen.'),
 acts=f'{claim("Kostenlosen Platz sichern")}<a class="alt" href="#serioes">{ic("shield")}Ist PRENET seriös? Die Fakten</a>',
 vis=(f'<div class="h-v">{G.video_fig("de", True)}<p class="vcap">{ic("pf")}<span><b>PRENET erklärt, auf Deutsch, 4:17.</b> Von der kostenlosen '
      'Registrierung über die vier Strukturen bis zu den Partnerprojekten.</span></p>'
      + G.moments('de').replace('<span>Key Moments</span><small>Tap One To Jump There</small>', '<span>Die wichtigsten Stellen</span><small>Tippe, um dorthin zu springen</small>')
        .replace('aria-label="Previous moments"', 'aria-label="Vorherige Stellen"').replace('aria-label="Next moments"', 'aria-label="Nächste Stellen"')
        .replace('aria-label="Key moments of', 'aria-label="Die wichtigsten Stellen in') + '</div>'),
 videos=['de'],
 by=('Von <b>MTG</b>, Your Digital Architect, unabhängiges PRENET-Mitglied seit dem 22. November 2026. '
     f'<time datetime="{MODIFIED}">Aktualisiert am 11. Dezember 2026</time>. <a href="{GUIDE}" hreflang="en">Der ausführliche Ratgeber auf Englisch</a>.'),
 menu=[('info', 'Was ist PRENET?', 'was'), ('net', 'So funktioniert es', 'funktioniert'), ('layers', '4 Strukturen', 'strukturen'), ('building', 'Wer steckt dahinter?', 'wer'),
       ('shield', 'Ist es seriös?', 'serioes'), ('help', 'Zahlt PRENET?', 'zahlt'), ('userplus', 'Beitreten', 'beitreten'), ('spark', 'Roadmap', 'roadmap'), ('help', 'Fragen', 'faq')],
 howto=('So trittst du PRENET kostenlos bei', 'Registriere dich kostenlos bei PRENET, mit MTG als Sponsor.', DE_STEPS),
 faq=[
  ('Ist PRENET kostenlos?', 'Ja. Die Registrierung bei PRENET ist kostenlos, und du musst nichts kaufen. Partnerprojekte, die später dazukommen, können '
   'eigene Preise und Bedingungen haben, und du machst nur bei denen mit, die du selbst wählst.'),
  ('Brauche ich einen Sponsor für PRENET?', 'Ja. Für die Registrierung brauchst du einen persönlichen Sponsor oder einen gültigen Einladungslink, und '
   'PRENET selbst ist kein Sponsor. Du kannst mit MTG als Sponsor beitreten, auf mtgtribe.com/prenet.'),
  ('Wer steckt hinter PRENET?', 'PRENET wird von der PreNet Enterprise Systems UG (haftungsbeschränkt) in Berlin betrieben, eingetragen im '
   'Handelsregister des Amtsgerichts Charlottenburg unter HRB 284602 B. Dieselbe Firma hält die Marke PRENET beim Deutschen Patent- und Markenamt.'),
  ('Ist PRENET ein Schneeballsystem?', 'PRENET nutzt Teamstrukturen, die man aus dem Network-Marketing kennt: Matrix, Unilevel, Binary und eine globale '
   'Linie. Aber PRENET verkauft nichts und zahlt selbst nichts aus: Die Registrierung ist kostenlos, es gibt keine Produkte und keine Auszahlungen in '
   'PRENET, und es verspricht kein Einkommen. Preise und Pläne gehören zu den Partnerprojekten, die später dazukommen. Prüfe jedes Projekt für sich, '
   'bevor du mitmachst.'),
  ('Wie logge ich mich bei PRENET ein?', 'Geh auf prenet.world/login und melde dich mit der E-Mail-Adresse und dem Passwort an, mit denen du dich '
   'registriert hast. Dort öffnet sich dein Backoffice. Gib dein Passwort niemandem, auch nicht deinem Sponsor.'),
  ('Was ist die PRENET Global Line?', 'Die Global Line ist eine Linie aller PRENET-Mitglieder weltweit, in der Reihenfolge ihrer Registrierung. Jeder, '
   'der sich nach dir registriert, ist in deiner Global Line, egal, wer ihn eingeladen hat. PRENETs Videos nennen sie auch Powerline oder Monoline, '
   'das Backoffice nennt sie OneLine.'),
  ('Was ist NEX Generation Systems?', 'NEX Generation Systems ist das erste Projekt, das PRENET nennt, und das Projekt von Phase 1, die die Matrix '
   'aktiviert: ein KI-Arbeitsplatz in Vorbereitung. Du beschreibst in Alltagssprache, was du brauchst, und ein KI-Director wählt die passenden '
   'KI-Werkzeuge. Es ist von PRENET getrennt und öffnet sich nur, wenn du zustimmst.'),
  ('Ist prenet.world die offizielle Website?', 'Ja. prenet.world ist PRENETs offizielle Website, auf der du dich registrierst und einloggst. Die ältere '
   'Adresse prenet.io leitet dorthin weiter. mtgtribe.com/prenet ist MTGs eigene Seite als unabhängiges Mitglied.'),
  ('Gibt es PRENET auf Deutsch?', 'Ja. PRENET kommt aus Berlin, und laut Backoffice ist PRENET weltweit in 38 Sprachen verfügbar. Die Business-Präsentation '
   'gibt es in 32 Sprachen (Stand 3. Dezember 2026).'),
  ('Gibt es Live-Präsentationen zu PRENET?', 'Ja, jeden Tag und kostenlos, auf Englisch: bei Google Meet um 8:00 und 14:00 Uhr und bei Zoom um 10:00 '
   'und 19:00 Uhr deutscher Zeit. Die Links und der Zeitplan stehen in der kostenlosen MTG TRIBE WhatsApp-Gruppe auf mtgtribe.com/group.'),
 ],
 sources=[('PRENET, die offizielle Website', 'https://prenet.world'),
          ('Handelsregister: PreNet Enterprise Systems UG (haftungsbeschränkt), HRB 284602 B (über North Data)', G.NORTH),
          ('DPMA-Register: die Wortmarke PRENET, Aktenzeichen 3020262065201', DPMA_DE),
          ('MTGs PRENET-Backoffice, PRENETs offizielle Videos und seine Business-Präsentation (Stand 3. Dezember 2026)', None)],
)
_vs = ('<div class="vs"><div class="card old rv l"><p class="vh">' + ic('refresh') + '</p><h3>Der alte Weg</h3><ol><li>Eine Firma bringt ein Produkt heraus.</li>'
       '<li>Du baust ein Team darum auf.</li><li>Die Firma ändert sich oder schließt.</li><li>Du fängst wieder bei null an: dieselben Kontakte, dieselben Zweifel.</li></ol></div>'
       '<div class="vs-arrow rv z" aria-hidden="true">' + ic('arrow') + '</div><div class="card new rv r"><p class="vh">' + ic('spark') + '</p><h3>Der PRENET-Weg</h3><ol>'
       '<li>Du trittst kostenlos bei und nimmst deinen Platz ein.</li><li>Die Community wächst über Länder hinweg.</li><li>Neue Projekte öffnen sich im Netzwerk.</li>'
       '<li>Du wählst die, die zu dir passen. Deine Community bleibt.</li></ol></div></div>')
_who = ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in [
 ('Betreiber', 'PreNet Enterprise Systems UG (haftungsbeschränkt), Berlin'),
 ('Handelsregister', f'Amtsgericht Charlottenburg, HRB 284602 B, eingetragen am 4. März 2026 ({ext(G.NORTH, "prüfen")})'),
 ('Marke', f'Wortmarke PRENET, DPMA, eingetragen am 6. August 2026 ({ext(DPMA_DE, "prüfen")})'),
 ('Offizielle Website', ext('https://prenet.world', 'prenet.world'))])
_sc = [f'<article class="card sc lift rv"><h3>{t}</h3>{G.struct_svg(k)}<p>{esc(d)}</p></article>' for k, t, d in DE_STRUCTS]
PAGES['was-ist-prenet']['body'] = (
 section('was', 'info', 'Was ist PRENET, einfach erklärt?',
   '<p class="lead rv"><b>PRENET ist ein Ort, an dem du dein Netzwerk aufbaust, bevor das nächste Projekt kommt.</b> Normalerweise wird ein Netzwerk '
   'rund um eine Firma aufgebaut. Ändert sich die Firma oder schließt sie, fangen alle beim nächsten Projekt wieder bei null an. PRENET dreht die '
   'Reihenfolge um: zuerst die Community, dann die Projekte.</p>' + _vs
   + '<div class="strip rv"><p><b>Dein Platz ist heute kostenlos.</b> Jeder, der nach dir beitritt, steht in der Global Line hinter dir.</p>'
   + claim('Kostenlosen Platz sichern') + '</div>')
 + section('funktioniert', 'net', 'Wie funktioniert PRENET?',
   '<p class="lead rv"><b>Du registrierst dich einmal, kostenlos, mit dem Einladungslink eines Mitglieds, und PRENET setzt dich gleichzeitig in vier Strukturen.</b></p>'
   + cards([('clock', 'Dein Platz richtet sich nach der Zeit', 'Dein Platz hängt vom Moment deiner Registrierung ab: Jeder, der sich nach dir registriert, kommt hinter dich.'),
            ('users', 'Dein Team kommt mit', 'Wenn Partnerprojekte starten, wird die in PRENET aufgebaute Struktur übernommen. Dein Team kommt also mit.'),
            ('shield', 'Du wählst jedes Projekt', 'Du machst bei einem Projekt nur mit, wenn du zustimmst. Ohne dein Ja öffnet sich nichts.')])
   + '<h3 class="sub rv">Die drei Phasen</h3>'
   + phases([('Aufbauphase (Pre-Launch)', 'Menschen einladen, die eigene Struktur aufbauen und sehen, wie Spillover Mitglieder in dein Team setzt.'),
             ('Übertragung der Struktur', 'Wenn der Pre-Launch endet, wird jede aufgebaute Struktur vollständig ins neue System übertragen.'),
             ('Ein Login für alles', 'Dein PRENET-Konto wird zum Login für jedes Partnerprojekt. Keine neue Anmeldung bei jedem Projekt.')]), band=True)
 + section('strukturen', 'layers', 'Welche vier Strukturen hat PRENET?',
   '<p class="lead rv"><b>Eine kostenlose Registrierung setzt dich in alle vier gleichzeitig: Matrix, Global Line, Unilevel und Binary.</b> Jede zählt '
   'dein Team auf eine andere Art, und dein Backoffice zeigt alle vier nebeneinander. In den Zeichnungen bist du der goldene Kreis.</p>'
   + G.card_rail('r-de', 'c4', _sc, 'Die vier Strukturen')
   + '<p class="mlink rv"><a href="/prenet/global-line-matrix/" hreflang="en">Die Global Line und die Matrix im Detail (auf Englisch)</a></p>')
 + section('wer', 'building', 'Wer steckt hinter PRENET?',
   '<p class="lead rv"><b>Eine eingetragene deutsche Firma in Berlin, mit eingetragener Marke.</b> Beides kannst du heute selbst in den öffentlichen Registern prüfen.</p>'
   f'<div class="who card rv"><p class="wh">{ic("building")}<span>Die Firma hinter PRENET</span></p><dl>{_who}</dl></div>', band=True)
 + section('serioes', 'shield', 'Ist PRENET seriös? Hier sind die Fakten',
   '<p class="lead rv"><b>Hier sind die Fakten, die du heute selbst prüfen kannst.</b> PRENET wird von einer Firma im deutschen Handelsregister betrieben, '
   'sein Name ist eine eingetragene deutsche Marke, die Registrierung ist kostenlos, und PRENET verlangt keine Geldanlage und verspricht kein Einkommen.</p>'
   '<p class="lead2 rv">PRENET ist außerdem ganz neu: Die Firma wurde im März 2026 eingetragen, und PRENET ist im Pre-Launch. Genau deshalb sind alle, '
   'die heute beitreten, die frühen Mitglieder, und jeder, der sich später registriert, steht in der Global Line nach ihnen.</p>'
   + checks([('Kostenlos', 'Für die Registrierung musst du nichts kaufen.'),
             ('Kein Einkommensversprechen', 'PRENETs eigenes Kleingedrucktes sagt, dass die Anmeldung kein Einkommensversprechen ist.'),
             ('Keine Geldanlage', 'PRENET sagt, dass kein Geld darin angelegt wird und keine Renditen versprochen werden.'),
             ('Deine Wahl, jedes Mal', 'Jedes Partnerprojekt öffnet sich nur, wenn du zustimmst.'),
             ('Eine saubere Community', 'PRENETs Fair-Use-Regeln halten sie freundlich: kein Spam, keine falschen Versprechen, keine aggressive Werbung.')])
   + '<div class="pic card good rv"><h3 class="ph">' + ic('spark') + 'Das bekommst du am ersten Tag</h3><ul class="plain">'
   '<li>Ein kostenloses PRENET-Konto auf deinen Namen, mit deinem eigenen Backoffice.</li>'
   '<li>Deinen Platz in allen vier Strukturen gleichzeitig: Matrix, Unilevel, Binary und Global Line, vom ersten Tag an sichtbar.</li>'
   '<li>Deinen eigenen Einladungslink, damit jeder, den du einlädst, in dein Team kommt.</li>'
   '<li>MTG als Sponsor: jeden Tag Live-Präsentationen und Hilfe auf WhatsApp, wann immer du sie brauchst.</li></ul></div>')
 + section('zahlt', 'help', 'Zahlt PRENET dir etwas?',
   '<div class="pay card rv z"><p class="pay-a"><b>Nicht innerhalb von PRENET selbst, und das ist so gewollt.</b> In PRENET baust du zuerst deinen Platz und dein '
   'Netzwerk auf. Es gibt in PRENET keine Produkte, keine Provisionen und keine Auszahlungen, und die Anmeldung ist kein Einkommensversprechen: '
   'Die Möglichkeiten kommen mit den Partnerprojekten, die später dazukommen.</p>'
   '<p>Was du in PRENET aufbaust, ist dein Platz und dein Netzwerk. Jedes Partnerprojekt bringt eigene Produkte und einen eigenen Plan mit, und du '
   'wählst Projekt für Projekt, wo du mitmachst. Dein Netzwerk steht dann schon.</p></div>', band=True)
 + section('beitreten', 'userplus', 'Wie trete ich PRENET kostenlos bei?',
   '<p class="lead rv"><b>Es ist kostenlos, dauert etwa 2 Minuten, und du brauchst den Link eines Sponsors.</b> Hier sind die Schritte, mit mir als Sponsor.</p>'
   + steps(DE_STEPS)
   + '<p class="fair rv">' + ic('info') + '<span>Hat dich jemand anderes eingeladen? Dann nutze bitte dessen Link. Das ist fair, und so bleibst du bei der Person, '
   'die dir von PRENET erzählt hat.</span></p><div class="acts c rv">' + claim('Kostenlosen Platz sichern') + '</div>')
 + section('roadmap', 'spark', 'Was kommt? Die 4 Sleeping Giants',
   '<p class="lead rv"><b>Ein Netzwerk, vier Wachstumsdimensionen.</b> PRENET nennt deine vier Strukturen die <b>4 Sleeping Giants</b>: Sie wachsen mit '
   'jedem neuen Mitglied und wachen in vier Phasen nacheinander auf, wenn die Projekte starten.</p>'
   + phases([('Phase 1: Matrix, mit NEX Generation Systems', 'Ein KI-Arbeitsplatz in Vorbereitung: Du beschreibst in Alltagssprache, was du brauchst, und ein '
              'KI-Director wählt die passenden KI-Werkzeuge. <a href="/prenet/nex-generation-systems/" hreflang="en">Mehr zu NEX (auf Englisch)</a>.'),
             ('Phase 2: Unilevel, mit AURIVA', 'PRENET hat die Einzelheiten noch nicht veröffentlicht. Ich ergänze sie hier, sobald es so weit ist.'),
             ('Phase 3: Powerline, mit PAIOS', 'In PRENETs offiziellem Intro als eines der nächsten Projekte genannt. Die Einzelheiten sind noch nicht öffentlich.'),
             ('Phase 4: Binary, mit einem künftigen Projekt', 'PRENET nennt das Projekt später.')])
   + note('Aus PRENETs eigener Roadmap, The 4 Sleeping Giants (5. Dezember 2026). Jedes Projekt öffnet sich nur, wenn du zustimmst, mit eigenen Bedingungen.'), band=True)
)

# ---- 3. The Global Line and the Matrix
PAGES['global-line-matrix'] = dict(
 lang='en', name='PRENET Global Line And Matrix', crumb='Global Line And Matrix',
 title='PRENET Global Line And Matrix Explained: Powerline, OneLine, 3x3',
 desc=('The PRENET Global Line (also called the Powerline, Monoline or OneLine) and the Matrix in plain words, with drawings, '
       "a member's real numbers, spillover, and when each one wakes up on PRENET's roadmap."),
 h1='PRENET Global Line And Matrix <span class="g">Explained In Plain Words</span>', tag='Structures Explained',
 answer=('<b>The Global Line is one line of every PRENET member in the world, in the order they registered: everyone who joins after you is in your line.</b> '
         'The Matrix is a team three places wide under each member, filled level by level by the people you invite and by people placed from above. '
         'One free registration puts you in both, and in the Unilevel and the Binary too.'),
 acts=f'{claim()}<a class="alt" href="#compare">{ic("layers")}All Four Structures Side By Side</a>',
 vis=('<div class="tvis card duo2" aria-hidden="true"><div><p class="vt">Global Line</p>' + G.struct_svg('line') + '</div><div><p class="vt">Matrix</p>'
      + G.struct_svg('matrix') + '</div><p class="vk"><i></i>The gold circle is you</p></div>'),
 menu=[('globe', 'The Global Line', 'line'), ('layers', 'The Matrix', 'matrix'), ('users', 'Spillover', 'spill'), ('net', 'All Four Compared', 'compare'),
       ('play', 'Watch', 'watch'), ('help', 'FAQ', 'faq')],
 faq=[
  ('What is the PRENET Global Line?', G.FAQ[5][1]),
  ('Is the Powerline the same as the Global Line?', "Yes. PRENET's videos and slides call it the Powerline (Power Line) or the Monoline, and the back "
   'office calls it OneLine. All four names mean the same line: every member who registers after you, worldwide.'),
  ('What is the PRENET Matrix?', 'The Matrix is one of the four PRENET structures: three places under each member, filled level by level by the people '
   'you invite and by people placed from above. PRENET\'s back office shows it as a 3x3 matrix.'),
  ('What does 3x3 mean in the PRENET Matrix?', "Three places under each member. PRENET's back office labels the Matrix 3x3, and PRENET's roadmap "
   "counts its levels as 3, 9, 27 and 81. PRENET's newest presentation (13 December 2026) draws it 3 wide and 10 levels deep."),
  ('What is spillover in PRENET?', G.FAQ[6][1]),
  ('Do I get paid from the Global Line or the Matrix?', 'No. Inside PRENET there are no payouts, and signing up is not a promise of income. The '
   'structures count your team. Partner projects that connect later have their own terms, and you decide whether you opt in.'),
  ('Which PRENET structure wakes up first?', "The Matrix. Phase 1 of PRENET's roadmap, the 4 Sleeping Giants, activates the Matrix with NEX "
   'Generation Systems. The Unilevel follows in Phase 2 with AURIVA, the Powerline (the Global Line) in Phase 3 with PAIOS, and the Binary in Phase 4.'),
 ],
 sources=[("MTG's PRENET back office: Network Plans, OneLine, Joined After Me and his Binary team (seen on 3 December 2026)", None),
          ("PRENET's official videos (the 2:54 intro and the 6:48 What Is PRENET explainer) and its business presentation (23 slides)", None),
          ("PRENET's roadmap slide, The 4 Sleeping Giants (5 December 2026)", None)],
)
_cmp = [('Global Line', 'Every member who registers after you, worldwide', 'Powerline, Monoline, OneLine', 'Phase 3, with PAIOS'),
        ('Matrix', 'Three places under each member, filled level by level', '3x3 Matrix', 'Phase 1, with NEX Generation Systems'),
        ('Unilevel', 'The people you invite, and the people they invite', 'Your direct build', 'Phase 2, with AURIVA'),
        ('Binary', 'Two teams, left and right', 'Left and right team', 'Phase 4, with a future project')]
_rows = ''.join(f'<tr><th scope="row">{s}</th><td data-s="Who Is In It">{w}</td><td data-s="Also Called">{c}</td><td data-s="Wakes Up In">{p}</td></tr>' for s, w, c, p in _cmp)
PAGES['global-line-matrix']['body'] = (
 section('line', 'globe', 'What Is The PRENET Global Line?',
   '<p class="lead rv"><b>One line, worldwide, in the order of registration.</b> Everyone who registers after you sits after you in the line, whoever '
   'invited them and wherever they live.</p>'
   + cards([('layers', 'One Line, Many Names', "PRENET's videos and slides also call it the Powerline (Power Line) or the Monoline. The back office calls it OneLine, and counts your part of it as Joined After Me."),
            ('clock', 'Your Place Is Set By Time', 'Your place is the moment you register. Nobody can move ahead of you later.'),
            ('globe', 'It Grows Worldwide', 'Every new member in any country joins the same line, after everyone who registered before them.')])
   + '<div class="duo"><div class="card stat rv l"><h3 class="ph">' + ic('globe') + 'My Own Global Line</h3><p class="big2"><b data-n="93401">93,401</b></p>'
   '<p class="stl">Joined PRENET After Me</p><p>I registered on 22 November 2026. By 12 December 2026, 20 days later, <b>93,401 people had joined PRENET after me</b>, '
   'and every one of them sits after me in the Global Line.</p></div>'
   '<div class="card rv r"><h3 class="ph">' + ic('spark') + 'When Does It Wake Up?</h3><p>On PRENET\'s roadmap, the 4 Sleeping Giants, Phase 3 activates the '
   'Powerline with <b>PAIOS</b>, a project named in PRENET\'s official intro. Its details are not public yet.</p><p><a href="' + GUIDE + '#next">See the whole roadmap</a></p></div></div>')
 + section('matrix', 'layers', 'What Is The PRENET Matrix?',
   '<p class="lead rv"><b>Three places under each member, filled level by level.</b> The people you invite fill it, and so do people placed from above you.</p>'
   + cards([('layers', 'Three Wide', "Every member has three places directly under them. PRENET's back office labels it a 3x3 matrix, and PRENET's roadmap counts the levels as 3, 9, 27 and 81."),
            ('users', 'Filled From Two Sides', 'Your own invitations fill it, and so do members placed from above you. That second part is called spillover.'),
            ('spark', 'First To Wake Up', 'Phase 1 of the roadmap activates the Matrix with NEX Generation Systems, an AI workspace in preparation. <a href="/prenet/nex-generation-systems/">NEX, explained</a>.')]), band=True)
 + section('spill', 'users', 'What Is Spillover In PRENET?',
   '<p class="lead rv"><b>Spillover is when someone above you places a new member in your team.</b> So your team grows from your own invitations and from above.</p>'
   '<div class="duo"><div class="card spill rv l"><h3 class="ph">' + ic('users') + 'A Real Example</h3><p>In my own back office on 3 December 2026, my Binary '
   'team had 15 people, but only 13 came through my own invitations. The other 2 were placed there from above.</p>'
   + spill('My Binary team of 15: 13 invited by me, 2 placed from above')
   + '<ul class="lg" aria-hidden="true"><li><i class="a"></i>Invited By Me: 13</li><li><i class="up"></i>Placed From Above: 2</li></ul></div>'
   '<div class="card rv r"><h3 class="ph">' + ic('info') + 'Where You See It</h3><p>Spillover shows in the Matrix and in the Binary, the structures with a '
   'fixed number of places. In the Global Line there is nothing to place: everyone who joins after you counts.</p></div></div>')
 + section('compare', 'net', 'The Four PRENET Structures Side By Side',
   '<p class="lead rv"><b>One free registration places you in all four at once.</b> Each one counts your team in a different way.</p>'
   '<div class="tw rv"><table class="rt ct4"><caption class="sr">The four PRENET structures compared</caption><thead><tr><th scope="col">Structure</th>'
   f'<th scope="col">Who Is In It</th><th scope="col">Also Called</th><th scope="col">Wakes Up In</th></tr></thead><tbody>{_rows}</tbody></table></div>'
   + note("From PRENET's back office (3 December 2026) and its roadmap slide, The 4 Sleeping Giants (5 December 2026)."), band=True)
 + section('watch', 'play', 'Watch PRENET Explain Them',
   '<p class="lead rv"><b>PRENET\'s own videos, right at the part that answers this page.</b> Each one opens in the full guide.</p>'
   + watch([(145, 'v-what', 'The Matrix: three positions wide', "From 2:25 in PRENET's 6:48 explainer"),
            (168, 'v-what', 'The Global Powerline: one shared line', "From 2:48 in PRENET's 6:48 explainer"),
            (63, 'v-intro', 'Four structures: Matrix, Global Line, Unilevel, Binary', "From 1:03 in PRENET's 2:54 intro")]))
)

# ---- 4. NEX Generation Systems
PAGES['nex-generation-systems'] = dict(
 lang='en', name='NEX Generation Systems', crumb='NEX Generation Systems',
 title="NEX Generation Systems: The AI Workspace, University And Global Gallery",
 desc=("What NEX Generation Systems is (also searched as Next Generation Systems): PRENET's Phase 1 project, an AI workspace with templates, "
       'the NEX Generation Systems University and the Global Gallery, from PRENET\'s newest presentation (13 December 2026).'),
 h1="What Is NEX Generation Systems? <span class=\"g\">PRENET's First Project, Explained</span>", tag='Project Explained',
 answer=('<b>NEX Generation Systems is the first project PRENET names: an AI workspace in preparation, where you describe what you need in everyday '
         'words and an AI Director picks the right AI tools to write, design and make videos.</b> PRENET\'s newest presentation (13 December 2026) '
         'adds templates, the NEX Generation Systems University for learning AI and digital skills by doing, and a Global Gallery with creative '
         'challenges. It is Phase 1 on PRENET\'s roadmap, it activates the Matrix, and it opens only for members who opt in. Its prices and terms '
         'are not public yet.'),
 acts=f'{claim()}<a class="alt" href="#known">{ic("info")}What Is Known, And What Is Not</a>',
 vis=('<div class="tvis card nexv" aria-hidden="true"><p class="vt"><span class="gnum">1</span>Phase 1 · Matrix Activated</p>' + G.struct_svg('matrix')
      + '<p class="nx-n">NEX Generation Systems</p><p class="vk">An AI workspace in preparation</p></div>'),
 menu=[('spark', 'What It Will Do', 'what'), ('book', 'NEX University', 'university'), ('award', 'Global Gallery', 'gallery'), ('globe', 'More Worlds', 'universe'),
       ('net', 'How It Connects', 'phase'), ('info', 'Known And Not Yet', 'known'), ('help', 'FAQ', 'faq')],
 faq=[
  ('What is NEX Generation Systems?', G.FAQ[10][1]),
  ('Is it NEX Generation Systems or Next Generation Systems?', 'PRENET writes it NEX Generation Systems, often shortened to NEX Generation. Many '
   'people search for it as Next Generation Systems: it is the same project.'),
  ('When does NEX Generation Systems launch?', G.FAQ[[q for q, _ in G.FAQ].index('When Does NEX Generation Systems Launch?')][1]),
  ('What is the NEX Generation Systems University?', "A way to learn AI and new digital tools by using them, shown in PRENET's presentation of 13 December "
   '2026: interactive guidance, hands-on practice and learning journeys such as artificial intelligence, social media, influencer marketing, blockchain '
   'and trading education. Its motto: learn the future by using it.'),
  ('Does the NEX University use real money for trading practice?', "No. PRENET's presentation says its trading simulations use virtual funds: real "
   'learning, no real money involved.'),
  ('What is the NEX Global Gallery?', "A place in NEX Generation Systems to share your creations with the international PRENET community, discover what "
   'others make and vote for your favourites, with creative challenges for recognition and prizes. Prizes and eligibility follow each competition\'s rules.'),
  ('Does NEX Generation Systems cost money?', 'PRENET has not published its prices or conditions yet. Registering with PRENET is free, and each partner '
   'project comes with its own terms, which you can read before you decide to opt in.'),
  ('Do I have to join NEX Generation Systems?', 'No. Each project opens by opt-in only: nothing opens for you without your yes.'),
  ('What comes after NEX Generation Systems?', 'AURIVA in Phase 2, which activates the Unilevel, PAIOS in Phase 3, which activates the Powerline, '
   "and a future project in Phase 4, which activates the Binary (PRENET's roadmap, 5 December 2026)."),
 ],
 sources=[("PRENET's newest presentation, Infinite Worlds and NEX Generation Systems (30 slides, 13 December 2026)", G.PDF),
          ("PRENET's business presentation (23 slides): NEX Generation Systems, NEX University and the NEX competition platform", G.PDF_OLD),
          ("PRENET's official videos: the 6:48 What Is PRENET explainer (its NEX example) and the 10:10 film One Community. Infinite Worlds.", None),
          ("PRENET's roadmap slide, The 4 Sleeping Giants (5 December 2026)", None)],
)
_known = ''.join(f'<li>{tick()}<span>{t}</span></li>' for t in (
 'It is the first project PRENET names, and the project of Phase 1.', 'It activates the Matrix, one of your four structures.',
 'It is an AI workspace in preparation, with an AI Director and templates.', 'It includes a University and a Global Gallery with creative challenges.',
 'It is planned for Q4 2026 to Q1 2027, after PRENET\'s international launch.', 'It is separate from PRENET, and it opens by opt-in only.'))
_open = ''.join(f'<li><span class="q" aria-hidden="true">?</span><span>{t}</span></li>' for t in (
 'Its prices and conditions.', 'Its exact launch date.', 'The full details of each tool, course and challenge.'))
def slide(n, alt):
    src = lambda w: a(f'/prenet/img/prenet-nex-slide-{n}-{w}.webp')
    return (f'<figure class="slide rv"><img src="{src(960)}" srcset="{src(640)} 640w, {src(960)} 960w, {src(1280)} 1280w" sizes="(max-width:860px) 92vw, 820px" '
            f'width="1280" height="720" loading="lazy" decoding="async" alt="{esc(alt)}"><figcaption>{ic("file")}From PRENET\'s presentation, 13 December 2026</figcaption></figure>')
PAGES['nex-generation-systems']['slides'] = [('19', 'NEX Generation Systems: your AI team in one workspace'), ('22', 'NEX Generation Systems University'),
                                            ('25', 'The NEX Global Gallery'), ('28', 'PRENET: the expanding universe of opt-in projects')]
PAGES['nex-generation-systems']['body'] = (
 section('what', 'spark', 'What Will NEX Generation Systems Do?',
   '<p class="lead rv"><b>Turn an idea into something you can use.</b> Describe what you need in everyday language, and NEX Generation Systems is '
   'being built to help you. This is how PRENET\'s newest presentation (13 December 2026) describes it.</p>'
   + cards([('file', 'Create', 'Write emails, flyers and social posts, develop presentations, and make images or videos.'),
            ('layers', 'Get Organized', 'Bring your documents, projects and daily tasks into one workspace.'),
            ('book', 'Learn By Doing', 'Get guidance as you use new technology and work on real projects.'),
            ('spark', 'Your AI Team', 'Tell NEX what you want to achieve. Its AI Director picks the right tools and agents, then coordinates the work for you.'),
            ('grid', 'Templates And Ideas', 'Choose an idea, personalize it, and let AI help you bring it to life. You do not need to be an expert to start.'),
            ('play', 'From Your Phone', "PRENET's official film shows NEX Generation as a way to create with AI from your phone.")])
   + slide('19', 'Meet your NEX Generation Systems team: one workspace, all your AI tools working together, with workspaces for presentations, websites, images, projects and video'))
 + section('university', 'book', 'What Is The NEX Generation Systems University?',
   '<p class="lead rv"><b>Learn the future by using it.</b> New technology moves quickly, and for many people the hardest part is knowing where to begin. '
   'The University is PRENET\'s answer: interactive guidance, hands-on practice and learning that adapts to each person.</p>'
   + cards([('spark', 'Five Pillars', 'Artificial intelligence, digital creativity, technology exploration, practical challenges and your personal learning journey.'),
            ('users', 'Choose Your Journey', 'Learning paths such as artificial intelligence, social media, influencer marketing, blockchain and trading education. Your interests, your pace.'),
            ('award', 'Learn. Play. Compete.', 'Interactive challenges, rankings and achievements. The trading simulations use virtual funds: no real money involved.')])
   + slide('22', 'NEX Generation Systems University: learn the future by using it, with artificial intelligence, digital creativity, technology exploration, practical challenges and a personal learning journey'), band=True)
 + section('gallery', 'award', 'What Is The NEX Global Gallery?',
   '<p class="lead rv"><b>Your creativity, a global audience.</b> Create with NEX, share your work with the international PRENET community, '
   'discover what others make and vote for your favourites.</p>'
   + cards([('file', 'Create', 'Use NEX to create videos, images, music and solutions.'),
            ('users', 'Share And Vote', 'Show your work in the gallery, discover other creators and vote for your favourites.'),
            ('award', 'Compete', 'Take part in creative challenges for recognition and prizes. Prizes and eligibility follow each competition\'s rules.')])
   + slide('25', 'The Global Gallery in NEX Generation Systems: discover, share, vote, win. A world of creativity, connected.'))
 + section('universe', 'globe', 'What Comes After NEX? The Expanding Universe',
   '<p class="lead rv"><b>One community, more worlds.</b> PRENET\'s presentation shows more areas opening through your PRENET dashboard, each by opt-in: '
   'NEX Generation Systems, gaming and entertainment, and health and lifestyle. You choose the ones that match your interests and goals.</p>'
   + slide('28', 'The Expanding Universe: NEX Generation Systems, gaming and entertainment, and health and lifestyle, each opened by opt-in from the PRENET dashboard'), band=True)
 + section('phase', 'net', 'How Does NEX Connect To PRENET?',
   '<p class="lead rv"><b>You opt in, and NEX builds on the structure you already have in PRENET.</b> PRENET calls this mirroring, and its official explainer '
   'uses NEX Generation Systems as the example. On the roadmap, the 4 Sleeping Giants, NEX is Phase 1: it wakes up your Matrix.</p>'
   + G.giants()
   + watch([(271, 'v-what', 'Example: NEX Generation Systems', "From 4:31 in PRENET's 6:48 explainer"),
            (152, 'v-worlds', 'NEX Generation: create with AI from your phone', "From 2:32 in PRENET's 10:10 film"),
            (239, 'v-what', 'Mirroring: a project builds on your structure', "From 3:59 in PRENET's 6:48 explainer")]), band=True)
 + section('known', 'info', 'What Is Known, And What Is Not Public Yet?',
   '<div class="duo"><div class="card rv l"><h3 class="ph">' + ic('check') + 'Known Today</h3><ul class="kn">' + _known + '</ul></div>'
   '<div class="card rv r"><h3 class="ph">' + ic('clock') + 'Not Public Yet</h3><ul class="kn">' + _open + '</ul></div></div>'
   + note('Checked on 13 December 2026, with PRENET\'s newest presentation. I add the details here as soon as PRENET shares them.'))
)

# ------------------------------------------------------------------ what every page shares
ORDER = ['login', 'was-ist-prenet', 'global-line-matrix', 'nex-generation-systems']
REL_EN = [('book', GUIDE, 'What Is PRENET? The Full Guide', 'How it works, is it legit, and how to join free', 'guide'),
          ('lock', '/prenet/login/', 'PRENET Login Help', 'How to log in, and what to do when it fails', 'login'),
          ('layers', '/prenet/global-line-matrix/', 'Global Line And Matrix', 'The Powerline, OneLine and the 3x3 Matrix, explained', 'global-line-matrix'),
          ('spark', '/prenet/nex-generation-systems/', 'NEX Generation Systems', "PRENET's first project, the AI workspace", 'nex-generation-systems'),
          ('lang', '/prenet/was-ist-prenet/', 'Was ist PRENET? (Deutsch)', 'The guide in German', 'was-ist-prenet')]
REL_DE = {'guide': ('What Is PRENET? (Englisch)', 'Der ausführliche Ratgeber'), 'login': ('PRENET Login (Englisch)', 'So loggst du dich ein'),
          'global-line-matrix': ('Global Line und Matrix (Englisch)', 'Powerline, OneLine und die 3x3-Matrix'),
          'nex-generation-systems': ('NEX Generation Systems (Englisch)', 'PRENETs erstes Projekt')}

def related(here, lang='en'):
    items = []
    for i, href, t, d, k in REL_EN:
        if k == here: continue
        if lang == 'de': t, d = REL_DE[k]
        hl = ' hreflang="de"' if k == 'was-ist-prenet' else (' hreflang="en"' if lang == 'de' else '')
        items.append(f'<a class="card lift rv" href="{href}"{hl}>{badge(i)}<span><b>{t}</b><small>{d}</small></span>{ic("arrow", "go")}</a>')
    return f'<div class="rel">{"".join(items)}</div>'

def related_guide():
    """The block the full guide shows before its last call to action: these pages, one tap away."""
    return section('more', 'book', 'More PRENET Guides', '<p class="lead rv"><b>One question each, answered in full.</b></p>' + related('guide'))

CSS = """
.slide{margin:22px auto 0;max-width:860px;border-radius:18px;overflow:hidden;border:1px solid var(--line);background:#050a1e}.slide img{display:block;width:100%;height:auto}.slide figcaption{display:flex;align-items:center;gap:8px;padding:10px 14px;font-size:.85rem;color:var(--soft)}.slide figcaption .ic{width:16px;height:16px}
@media (max-width:400px){.cta{white-space:normal;text-align:center}}
.tp3{grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr))}
.tp3 .ct,.checks .ct{margin:10px 0 6px;font-size:1.06rem;line-height:1.3}.checks .ct{margin-top:0}
.tvis{display:grid;gap:14px;place-items:center;text-align:center;padding:26px 22px}
.tvis .st{width:min(100%,320px);height:auto}
.duo2{grid-template-columns:1fr 1fr}.duo2 .vk{grid-column:1/-1}
.vt{margin:0 0 6px;font-weight:800;color:var(--gold);letter-spacing:.02em;display:flex;align-items:center;justify-content:center;gap:8px}
.vk{margin:0;color:var(--muted);font-size:.9rem;display:flex;align-items:center;gap:8px}.vk i{width:12px;height:12px;border-radius:50%;background:var(--gold);display:inline-block}
.nexv .nx-n{margin:0;font-size:1.5rem;font-weight:800;line-height:1.2}
.nexv .gnum{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--gold);color:#1b1300;font-size:.9rem}
.lw{padding:0;overflow:hidden;gap:0;place-items:stretch}
.lw-bar{display:flex;align-items:center;gap:6px;padding:12px 14px;border-bottom:1px solid var(--line);background:rgba(255,255,255,.04)}
.lw-bar i{width:9px;height:9px;border-radius:50%;background:var(--line2)}
.lw-bar span{flex:1;display:flex;align-items:center;gap:6px;margin-left:8px;padding:6px 12px;border-radius:999px;background:rgba(0,0,0,.28);font-size:.88rem;color:var(--soft);text-align:left}
.lw-bar .ic{width:14px;height:14px;color:#6fe3a0}
.lw-body{display:grid;gap:12px;padding:26px 24px 10px;justify-items:center}
.lw-body img{width:150px;height:auto;margin-bottom:6px}
.lw-f{width:100%;padding:14px 16px;border-radius:12px;border:1px solid var(--line2);background:rgba(0,0,0,.22);color:var(--muted);text-align:left;font-size:.95rem}
.lw-b{width:100%;padding:14px;border-radius:12px;background:linear-gradient(180deg,var(--gold2),var(--gold));color:#1b1300;font-weight:800}
.lw-t{margin:0;padding:12px 16px 18px;color:var(--soft);font-size:.9rem;display:flex;align-items:center;justify-content:center;gap:8px}.lw-t .ic{width:16px;height:16px;color:var(--gold)}
.h-v .vcap{margin-top:12px}
.wl{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}
.wl a{display:flex;align-items:center;gap:14px;padding:16px 18px;color:var(--ink);text-decoration:none}
.wl .mp{display:inline-grid;place-items:center;flex:none;width:44px;height:44px;border-radius:50%;background:var(--gold);color:#1b1300}.wl .mp .ic{width:18px;height:18px}
.wl a>span:last-child{display:grid;gap:3px}.wl small{color:var(--muted);font-size:.88rem}
.kn{list-style:none;margin:6px 0 10px;padding:0;display:grid;gap:10px}.kn li{display:flex;gap:10px;align-items:flex-start}
.kn .q{display:inline-grid;place-items:center;flex:none;width:24px;height:24px;border-radius:50%;border:1px solid var(--line2);color:var(--muted);font-weight:800;font-size:.85rem}
.ct4 td{font-size:.95rem}
"""

def head(slug, P, css):
    url, lang = u(slug), P['lang']
    og = SITE + a(OG)
    alts = ''
    if slug == 'was-ist-prenet':
        alts = (f'<link rel="alternate" hreflang="de" href="{url}"><link rel="alternate" hreflang="en" href="{G.URL}">'
                f'<link rel="alternate" hreflang="x-default" href="{G.URL}">\n')
    FONT = a('/prenet/fonts/manrope-latin.woff2')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(P["title"])}</title>
<meta name="description" content="{esc(P["desc"])}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="author" content="MTG">
<link rel="canonical" href="{url}">
{alts}<meta name="theme-color" content="#070c22">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="article"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:locale" content="{"de_DE" if lang == "de" else "en_GB"}">
<meta property="og:title" content="{esc(P["title"])}">
<meta property="og:description" content="{esc(P["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}"><meta property="og:image:secure_url" content="{og}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="What is PRENET? One registration, four structures: MTG's guide at mtgtribe.com">
<meta property="article:published_time" content="{PUBLISHED}T09:00:00+02:00"><meta property="article:modified_time" content="{MODIFIED}T09:00:00+02:00">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(P["title"])}">
<meta name="twitter:description" content="{esc(P["desc"])}">
<meta name="twitter:image" content="{og}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preload" href="{FONT}" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://media.bitcoinwealthpays.com">
<link rel="stylesheet" href="{a('/assets/tribe/mtg-player.css')}">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))document.documentElement.classList.add('js');setTimeout(function(){{if(!window.__rvok)document.documentElement.classList.add('rv-all')}},2500);</script>
<style>@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({FONT}) format('woff2')}}{css}</style>
<script type="application/ld+json">{jsonld(slug, P)}</script>
</head>
<body>
'''

def jsonld(slug, P):
    url, lang = u(slug), P['lang']
    mtg = {'@id': SITE + '/altruva/#mtg'}
    img = {'@type': 'ImageObject', 'url': SITE + OG, 'width': 1200, 'height': 630}
    prenet = {'@type': 'Organization', '@id': G.URL + '#prenet', 'name': 'PRENET', 'alternateName': ['PreNet', 'PRENET, The Ultimate Network'],
              'legalName': 'PreNet Enterprise Systems UG (haftungsbeschränkt)', 'url': 'https://prenet.world',
              'address': {'@type': 'PostalAddress', 'addressLocality': 'Berlin', 'addressCountry': 'DE'},
              'identifier': {'@type': 'PropertyValue', 'propertyID': 'Handelsregister', 'value': 'Amtsgericht Charlottenburg HRB 284602 B'}}
    g = [
     {'@type': 'Article', '@id': url + '#article', 'headline': re.sub(r'<[^>]+>', ' ', P['h1']).replace('  ', ' ').strip()[:110],
      'description': P['desc'], 'url': url, 'mainEntityOfPage': {'@id': url + '#webpage'}, 'image': img, 'inLanguage': lang,
      'datePublished': PUBLISHED + 'T09:00:00+02:00', 'dateModified': MODIFIED + 'T09:00:00+02:00', 'author': mtg,
      'publisher': {'@id': SITE + '/#tribe'}, 'about': {'@id': G.URL + '#prenet'}, 'isPartOf': {'@id': G.URL + '#webpage'}},
     {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': P['title'], 'description': P['desc'], 'inLanguage': lang,
      'isPartOf': {'@id': SITE + '/#website'}, 'breadcrumb': {'@id': url + '#breadcrumb'}, 'primaryImageOfPage': img,
      'datePublished': PUBLISHED, 'dateModified': MODIFIED, 'author': mtg, 'about': {'@id': G.URL + '#prenet'}, 'mainEntity': {'@id': url + '#article'}},
     {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'PRENET', 'item': B.URL},
        {'@type': 'ListItem', 'position': 3, 'name': P['crumb'], 'item': url}]},
     {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': lang,
      'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in P['faq']]},
     prenet,
     {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'MTG TRIBE', 'publisher': {'@id': SITE + '/#tribe'}},
     {'@type': 'Person', '@id': SITE + '/altruva/#mtg', 'name': 'MTG', 'alternateName': ['MusaTheGiant', 'Musa the Giant'],
      'jobTitle': 'Your Digital Architect', 'url': 'https://www.musathegiant.com', 'image': SITE + '/assets/tribe/mtg-photo-720.jpg?v=2'},
     {'@type': 'Organization', '@id': SITE + '/#tribe', 'name': 'MTG TRIBE', 'url': SITE + '/',
      'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/icon-512.png', 'width': 512, 'height': 512}, 'founder': mtg},
    ]
    for k in P.get('videos', []):     # a video this page holds alone (the German explainer); the guide's videos stay listed on the guide
        if k in ('de', 'dash'):
            v, ms = G.VIDS[k], G.VIDS[k]['moments']
            g.append({'@type': 'VideoObject', '@id': url + '#video-' + k, 'name': v['name'], 'description': v['desc'],
                      'thumbnailUrl': [SITE + f'/prenet/img/{v["cover"]}-cover-1280.webp'], 'uploadDate': v['uploaded'], 'duration': v['iso'],
                      'contentUrl': B.MEDIA + v['file'], 'embedUrl': url + '#' + v['fig'], 'inLanguage': lang,
                      'author': {'@id': G.URL + '#prenet'}, 'publisher': {'@id': SITE + '/#tribe'},
                      'hasPart': [{'@type': 'Clip', 'name': t, 'startOffset': s_, 'endOffset': ms[i + 1][0] if i + 1 < len(ms) else v['sec'],
                                   'url': f'{url}?t={s_}#{v["fig"]}'} for i, (s_, t) in enumerate(ms)]})
            g[1]['video'] = {'@id': url + '#video-' + k}
    if P.get('howto'):
        n, d, st = P['howto']
        g.append({'@type': 'HowTo', '@id': url + '#howto', 'name': n, 'description': d, 'inLanguage': lang, 'totalTime': 'PT2M',
                  'estimatedCost': {'@type': 'MonetaryAmount', 'currency': 'USD', 'value': '0'},
                  'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': re.sub(r'<[^>]+>', '', t), 'text': re.sub(r'<[^>]+>', '', x),
                            'url': f'{url}#step-{i + 1}'} for i, (t, x) in enumerate(st)]})
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')

DE_UI = [('<span>Home</span>', '<span>Start</span>'), ('<span>Guide</span>', '<span>Ratgeber</span>'), ('<span>Join Free</span>', '<span>Beitreten</span>'),
         ('<span>FAQ</span>', '<span>Fragen</span>'), ('<p class="dhead">Take Action</p>', '<p class="dhead">Loslegen</p>'),
         ('<span class="it">Invited By </span>', '<span class="it">Eingeladen von </span>')]

def page(slug):
    P = PAGES[slug]; de = P['lang'] == 'de'
    css = open(os.path.join(HERE, 'guide.css')).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S) + CSS
    css = re.sub(r'\s*\n\s*', '', css) + M.css()
    js = open(os.path.join(HERE, 'guide.js')).read()
    sky = open(os.path.join(HERE, 'sky.js')).read()
    mtgv = {k: {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': 'h'} for k, v in G.VIDS.items() if k in P.get('videos', [])}
    face = a('/assets/tribe/mtg-face-200.webp')
    acts = [('book', 'Der ganze Ratgeber (Englisch)' if de else 'The Full PRENET Guide', f'href="{GUIDE}"'),
            ('login', 'Bei PRENET einloggen' if de else 'Log In To PRENET', f'class="li" href="{LOGIN}" target="_blank" rel="noopener"'),
            ('radio', 'Tägliche Live-Calls' if de else 'Daily Live Calls', f'class="wa" href="{GUIDE}#live"')]
    drop = M.panel('Springe zu' if de else 'Jump To', [(i, t, f'href="#{h}" data-s="{h}"') for i, t, h in P['menu']], acts,
                   ('Kostenlosen Platz sichern' if de else 'Claim My Free Place', f'href="{CLAIM}"'), wide=True, lang=P['lang'])
    faq = ''.join(f'<details class="rv"{" open" if i == 0 else ""}><summary><h3>{esc(q)}</h3>{ic("chev", "cv")}</summary><p>{esc(ans)}</p></details>' for i, (q, ans) in enumerate(P['faq']))
    src = ''.join(f'<li>{(f"<a href=\"{h}\" target=\"_blank\" rel=\"noopener\">{esc(t)}</a>") if h else esc(t)}</li>' for t, h in P['sources'])
    R = f'href="{REF}" rel="sponsored noopener" target="_blank"'
    by = P.get('by') or (f'By <b>MTG</b>, Your Digital Architect, an independent PRENET member since 22 November 2026. '
                         f'<time datetime="{MODIFIED}">Updated 11 December 2026</time>. Part of my <a href="{GUIDE}">full PRENET guide</a>.')
    day = '11. Dez. 2026' if de else '11 Dec 2026'
    L = (lambda d_, e_: d_ if de else e_)
    body = f'''<a class="skip" href="#main">{L("Zum Inhalt springen", "Skip to the page")}</a>
<div class="sky" aria-hidden="true"><canvas></canvas></div>
{M.sprite(G.SPRITE)}
<header class="top">
 <a class="home" href="/prenet/" aria-label="MTG's PRENET page"><img class="logo" src="{a('/prenet/img/prenet-logo-176.webp')}" srcset="{a('/prenet/img/prenet-logo-176.webp')} 1x, {a('/prenet/img/prenet-logo-352.webp')} 2x" width="176" height="44" alt="PRENET, The Ultimate Network"></a>
 <span class="inv"><img src="{face}" width="28" height="28" alt=""><span class="it">Invited By </span><b>MTG</b></span>
 {claim(L("Beitreten", "Join Free"), 'cta sm')}
 {M.button()}
 <i class="prog" aria-hidden="true"></i>
</header>
{drop}
{M.dock("topic", PREVIEW)}

<main id="main">
<article>
<header class="hero" id="intro">
 <div class="wrap hg">
  <div class="h-head">
   <nav class="crumbs" aria-label="Breadcrumb"><a href="/">MTG TRIBE</a><span aria-hidden="true">/</span><a href="/prenet/">PRENET</a><span aria-hidden="true">/</span><span aria-current="page">{P["crumb"]}</span></nav>{(f'<a class="langsw" href="{GUIDE}" hreflang="en" lang="en">{ic("globe")}Read In English</a>') if de else ''}
   <p class="tag"><i aria-hidden="true"></i>{P["tag"]} · {day}</p>
   <h1>{P["h1"]}</h1>
  </div>
  <div class="h-vid">{P["vis"]}</div>
  <div class="h-acts acts">{P["acts"]}</div>
  <p class="answer h-ans">{P["answer"]}</p>
  <p class="by h-by"><img src="{face}" width="40" height="40" alt="MTG"><span>{by}</span></p>
 </div>
</header>

{P["body"]}
<section class="sec dv" id="faq" aria-labelledby="faq-h">
 <div class="wrap">
  {sh('help', 'faq-h', L('Fragen und Antworten', 'Questions And Answers'))}
  <div class="faq">{faq}</div>
 </div>
</section>

<section class="sec band" id="more" aria-labelledby="more-h">
 <div class="wrap">
  {sh('book', 'more-h', L('Mehr über PRENET', 'More About PRENET'))}
  {related(slug, P['lang'])}
 </div>
</section>

<section class="sec" id="start" aria-labelledby="start-h">
 <div class="wrap">
  <div class="end card rv z">
   <h2 id="start-h">{L('Bereit für deinen kostenlosen Platz?', 'Ready To Take Your Free Place?')}</h2>
   <p>{L('Die Registrierung ist kostenlos und dauert etwa 2 Minuten. Hinterlass deine Daten, und PRENET öffnet sich mit mir als Sponsor. Ich helfe dir, dich in deinem Backoffice zurechtzufinden.',
         "Registration is free and takes about 2 minutes. Leave your details, and PRENET opens with me as your sponsor. I'll help you find your way around your back office.")}</p>
   <div class="acts c">{claim(L('Kostenlosen Platz sichern', 'Claim My Free Place'))}<a class="alt" href="/group/">{ic('chat')}{L('PRENET-News auf WhatsApp', 'Get PRENET News On WhatsApp')}</a></div>
  </div>
 </div>
</section>

<section class="sec" id="sources" aria-labelledby="sources-h">
 <div class="wrap">
  {sh('file', 'sources-h', L('Quellen', 'Sources'))}
  <p>{L('Geprüft am 11. Dezember 2026.', 'Checked on 11 December 2026.')}</p>
  <ul class="src">{src}</ul>
 </div>
</section>
</article>
</main>

<footer class="foot">
 <p class="fl"><a href="/">MTG TRIBE Home</a><a href="/prenet/">PRENET Free Place</a><a href="{GUIDE}">{L('Ratgeber (Englisch)', 'Full PRENET Guide')}</a><a {R}>prenet.world</a></p>
 <p>{L("MTGs eigene Seite als unabhängiges PRENET-Mitglied, nicht PRENETs offizielle Website (prenet.world). Die Registrierung bei PRENET ist kostenlos. PRENET ist keine Geldanlage und kein Einkommenssystem, und die Anmeldung ist kein Einkommensversprechen. Hat dich jemand anderes eingeladen? Dann nutze bitte dessen Link.",
       "MTG's own page as an independent PRENET member, not PRENET's official website (prenet.world). PRENET registration is free. PRENET is not an investment and not an income system, and signing up is not a promise of income. Invited by someone else? Please use their link.")} <a href="{B.PRIVACY}" target="_blank" rel="noopener">{L('Datenschutz', 'Privacy Policy')}</a></p>
 <p class="brand">MTG 👑 | Your Digital Architect</p>
</footer>
<script>window.MTGV={json.dumps(mtgv, separators=(',', ':'))};{'window.MTG_PREVIEW=1;' if PREVIEW else ''}</script>
<script src="{a('/assets/tribe/mtg-player.js')}" defer></script>
<script>{sky}</script>
<script>{js}</script>
<script>{M.js()}</script>
<script src="{a('/assets/updown.js')}" defer></script>'''
    assert f'href="{GUIDE}#faq" data-k="faq"' in body
    body = body.replace(f'href="{GUIDE}#faq" data-k="faq"', 'href="#faq" data-k="faq"')   # the bottom bar's FAQ tab: this page's own questions
    if de:
        for o, n in DE_UI:
            assert o in body, o
            body = body.replace(o, n)
    return head(slug, P, css) + body + '\n</body>\n</html>\n'

def sitemap_urls():
    x = lambda t: html.escape(t, quote=False)
    def imgs(s):    # the slides a page shows (NEX Generation Systems, PRENET's presentation of 13 Dec 2026), so image search finds them
        return ''.join(f'<image:image><image:loc>{SITE}/prenet/img/prenet-nex-slide-{n}-1280.webp</image:loc><image:title>{x(t)}</image:title></image:image>'
                       for n, t in PAGES[s].get('slides', []))
    def vids(s):    # the videos this page holds alone (the guide's own videos stay listed on the guide)
        return ''.join(f'<video:video><video:thumbnail_loc>{SITE}/prenet/img/{v["cover"]}-cover-1280.webp</video:thumbnail_loc><video:title>{x(v["name"])}</video:title>'
                       f'<video:description>{x(v["desc"])}</video:description><video:content_loc>{B.MEDIA}{v["file"]}</video:content_loc><video:duration>{v["sec"]}</video:duration>'
                       f'<video:publication_date>{v["uploaded"]}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>'
                       for k, v in G.VIDS.items() if k in PAGES[s].get('videos', []))
    return '\n'.join(f'<url><loc>{u(s)}</loc><lastmod>{MODIFIED}</lastmod><image:image><image:loc>{SITE}{OG}</image:loc>'
                     f'<image:title>{x(PAGES[s]["name"])}</image:title></image:image>{imgs(s)}{vids(s)}</url>' for s in ORDER)

def preview_copy(out, title):
    """The private preview: the guide's own preview rules (relative assets, absolute links, no page wrapper)."""
    out = out.replace('href="/assets/favicon-32.png?v=2"', 'href="assets/favicon-32.png?v=2"').replace('href="/assets/apple-touch-icon.png?v=2"', 'href="assets/apple-touch-icon.png?v=2"')
    out = re.sub(r'(src|srcset)="/(prenet|assets)/', r'\1="\2/', out)
    out = re.sub(r'(, )/(prenet|assets)/', r'\1\2/', out)
    out = re.sub(r'href="/(prenet|assets)/([^"]*\.(?:css|webp|jpg|png|woff2))', r'href="\1/\2', out)
    out = out.replace('url(/prenet/fonts/', 'url(prenet/fonts/')
    out = re.sub(r'href="/(?!/)', 'href="https://mtgtribe.com/', out)
    out = re.sub(r'<title>.*?</title>', f'<title>{title}</title>\n<link rel="artifact-thumbnail" href="prenet/img/og-prenet-guide.jpg">', out, count=1)
    for tag in ('<!doctype html>\n', '<head>\n', '<meta charset="utf-8">\n', '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n',
                '</head>\n', '<body>\n', '\n</body>', '\n</html>'):
        assert tag in out, tag
        out = out.replace(tag, '', 1)
    out = re.sub(r'<html lang="\w+">\n', '', out, count=1)
    return out

if __name__ == '__main__':
    for slug in ORDER:
        out = page(slug)
        bad = [c for c in ('—', '–') if c in out]
        if bad: sys.exit(f'em or en dash found in {slug}: {bad!r}')
        if PREVIEW:
            dst = os.path.join(sys.argv[1], slug); os.makedirs(dst, exist_ok=True)
            out = preview_copy(out, 'PRENET Preview: ' + PAGES[slug]['name'])
            open(os.path.join(dst, 'index.html'), 'w').write(out)
            for rel in re.findall(r'(?:src|href|srcset)="((?:prenet|assets)/[^"?]+)', out) + re.findall(r', ((?:prenet|assets)/[^ "?]+)', out):
                s_, d_ = os.path.join(B.REPO, rel), os.path.join(dst, rel)
                if os.path.exists(s_) and not os.path.exists(d_):
                    os.makedirs(os.path.dirname(d_), exist_ok=True); shutil.copy(s_, d_)
            print('preview written to', dst)
        else:
            d = os.path.join(B.REPO, 'prenet', slug); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w').write(out)
            print(f'prenet/{slug}/index.html', len(out) // 1024, 'KB')
