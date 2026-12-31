"""Builds mtgtribe.com/prenet: MTG's PRENET capture page (MTG, 2 Dec 2026).

python3 prenet/_build/build.py                       writes prenet/index.html and its sitemap-home.xml entry
PN_PREVIEW=1 python3 prenet/_build/build.py <dir>    writes the private preview copy (relative links, lighter videos)

The job (MTG, 2 Dec 2026): "The purpose of this page is to capture their name, email address, and cell number ... People
don't have time to read all of this, especially when they're watching ClickBaitPays ads. They want to click and move ...
I want the ... form ... to not appear until they click a CTA button. So when they click the CTA button, only then a small
form appears." So the page is ONE clean screen in PRENET's colours: a short headline, one line, PRENET's 1:33 teaser in the
laptop and one big gold button. The button opens a small form (first name, email, WhatsApp number). After it is sent:
"You're In" and a 3 second countdown to MTG's PRENET link (REF), so the visitor registers with MTG as sponsor. PRENET's
2:54 intro is a small link under the button that plays in the pop-up laptop. mtgtribe.com/prenet#claim opens the form at once.

Leads go to MTG's Google Form (FORM below), as on William's Bellver lead page: a no-cors POST to the form's formResponse
address, one Google Sheet behind it, follow-up emails from there. Until FORM is filled in, only the preview can be built.

Videos: Cloudflare R2, bucket bitcoinwealth-media, folder prenet/, served at media.bitcoinwealthpays.com (mtgtribe.com is near
GitHub Pages' 1 GB and is not on Cloudflare; the /mint replay lives there too). Covers and the social preview:
tools/prenet/covers.py. No em or en dashes anywhere."""
import hashlib, html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import menu as M    # the menu button and its glass panel, shared with the guide (MTG, 3 Dec 2026: like /mint)
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = 'https://mtgtribe.com'
URL = SITE + '/prenet/'
REF = 'https://prenet.world/ref/mtg'                       # MTG's PRENET link: the redirect after the form, and its button
MEDIA = 'https://media.bitcoinwealthpays.com/prenet/'
PREVIEW = os.environ.get('PN_PREVIEW') == '1'
TODAY = '2026-12-02'
MODIFIED = '2026-12-03'   # 3 Dec 2026: search upgrade (title, teaser key moments, the link to the guide)
PRIVACY = 'https://www.musathegiant.com/privacy-policy.html'
# PRENET's registration count, from PRENET's own announcement, and that announcement's date (shown in the footer as the source).
# MTG, 2 Dec 2026: "let's just put 100,000+" once it is real: change both here the day PRENET announces it, then build and publish.
COUNT, COUNT_SRC = '100,000+', '2 December 2026'   # MTG, 2 Dec 2026: "put 100,000+ in place of 70,000" (was 70,000+, PRENET's update of 29 Nov 2026)

# MTG's Google Form: the formResponse address and each question's entry number (tools/prenet/README.md). Five answers:
# first name, email, WhatsApp number, where the visitor came from, and the consent they gave by tapping the button.
# MTG's form "PRENET Leads" (made 2 Dec 2026, responder link https://forms.gle/kJx1yJUswx1v4gkr6), linked to the Sheet "PRENET Leads (Responses)"
FORM = dict(action='https://docs.google.com/forms/d/e/1FAIpQLScDZGUZwzSDrY9eYb9C5A1399H22qKtzlOE2PH2pmV0CL6-ug/formResponse',
            f=dict(name='entry.341298952', email='entry.1783528745', phone='entry.824124076', source='entry.237360595', consent='entry.1744393339'))

def ver(rel):
    p = os.path.join(REPO, rel.lstrip('/'))
    if not os.path.exists(p): return 'x'
    return hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]
def a(rel): return rel + '?v=' + ver(rel)
def esc(s): return html.escape(s, quote=True)

# ------------------------------------------------------------------ icons (lucide, ISC licence) and the player's own
ICONS = {
 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'play': '<polygon points="6 3 20 12 6 21 6 3"/>',
 'lock': '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
}
def ic(name, cls=''): return f'<svg class="ic{(" " + cls) if cls else ""}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' +
  ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items()) +
  '<symbol id="i-max" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></symbol>'
  '<symbol id="i-min" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/></symbol>'
  '<symbol id="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6l12 12M18 6L6 18"/></symbol>'
  '<symbol id="i-pf" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M8 5.2v13.6a1 1 0 0 0 1.5.86l11-6.8a1 1 0 0 0 0-1.72l-11-6.8A1 1 0 0 0 8 5.2z"/></symbol>'
  '</defs></svg>')

# ------------------------------------------------------------------ PRENET's two official videos (both 16:9)
VIDEOS = {
 'teaser': dict(file='prenet-teaser.mp4', hd='prenet-teaser-1080p.mp4', cover='prenet-teaser', d='1:33', iso='PT1M33S', sec=93,
   t='PRENET Teaser: When Will You Join?', bar='PRENET · Official Teaser', name='PRENET official teaser: when will you join? (1:33)',
   desc="PRENET's official 93 second teaser: members joining from every continent, one free registration, and opt-in projects such as NEX Generation Systems, Gaming and Entertainment, and Health and Lifestyle.",
   moments=[(0, 'One question travels around the world'), (15, 'What is PRENET?'), (27, 'A new global community, joining live'),
            (43, 'The power of timing'), (58, 'A global ecosystem for what follows'), (80, 'When will you join?')]),
 'intro': dict(file='prenet-intro.mp4', hd='prenet-intro-1080p.mp4', cover='prenet-intro', d='2:54', iso='PT2M54S', sec=174,
   t='What Is PRENET? The Official Intro', bar='PRENET · Official Intro', name='What is PRENET? The official intro video (2:54)',
   desc="PRENET's official intro: one free registration in four structures (Matrix, Unilevel, Binary and the Global Line), 32 languages, and the projects on the way, such as NEX Generation and PAIOS."),
}
UPLOADED = '2026-11-27T12:00:00+02:00'
# Search (MTG, 3 Dec 2026): this page is the teaser's home in search; the intro plays here in the pop-up, but its home is the guide,
# mtgtribe.com/prenet/what-is-prenet/ (guide.py), with PRENET's 4:12 explainer, so each video is listed once, where it is the main thing.
GUIDE = SITE + '/prenet/what-is-prenet/'
HOME_VIDEOS = ('teaser',)

def bar(left, dur):
    return ('<div class="pl-bar"><span class="pl-l"><span class="pl-tx">' + esc(left) + '</span><button type="button" class="pl-b pl-max" data-pl-max aria-label="Full Screen">'
            '<svg class="ic i-max" aria-hidden="true" focusable="false"><use href="#i-max"/></svg><svg class="ic i-min" aria-hidden="true" focusable="false"><use href="#i-min"/></svg>'
            '<span class="t t-max">Full Screen</span><span class="t t-min">Exit Full Screen</span></button></span><i class="pl-cam" aria-hidden="true"></i>'
            '<span class="pl-r"><span class="pl-tx">' + esc(dur) + '</span><button type="button" class="pl-b pl-x" data-pl-x aria-label="Close the video"><span class="t">Close</span>'
            '<svg class="ic" aria-hidden="true" focusable="false"><use href="#i-x"/></svg></button></span></div>')

def media(f):
    return ('media/' + f) if PREVIEW else (MEDIA + f)

def teaser():
    v = VIDEOS['teaser']
    s640, s960, s1280 = (f'/prenet/img/{v["cover"]}-cover-{w}.webp' for w in (640, 960, 1280))
    img = (f'<img src="{a(s640)}" srcset="{a(s640)} 640w, {a(s960)} 960w, {a(s1280)} 1280w" sizes="(max-width:980px) 92vw, 620px" width="1280" height="720" '
           f'loading="eager" fetchpriority="high" decoding="async" alt="PRENET members joining from around the world: the teaser\'s cover">')
    hd = '' if PREVIEW else f' data-src-hd="{media(v["hd"])}"'
    btn = (f'<button type="button" class="vplay pulse" data-code="teaser" data-src="{media(v["file"])}"{hd} aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}">'
           '<span class="pbtn"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-pf"/></svg></span></button>')
    return (f'<figure class="vid mtgp" id="v-teaser"><div class="pl pl-h"><div class="pl-dev">{bar(v["bar"], v["d"])}<div class="pl-scr">{img}{btn}</div></div>'
            '<i class="pl-deck" aria-hidden="true"><i></i></i></div></figure>')

# ------------------------------------------------------------------ countries for the WhatsApp number (ISO code, name, dialling code)
CC = [('AF','Afghanistan','93'),('AL','Albania','355'),('DZ','Algeria','213'),('AD','Andorra','376'),('AO','Angola','244'),('AG','Antigua and Barbuda','1268'),
 ('AR','Argentina','54'),('AM','Armenia','374'),('AW','Aruba','297'),('AU','Australia','61'),('AT','Austria','43'),('AZ','Azerbaijan','994'),('BS','Bahamas','1242'),
 ('BH','Bahrain','973'),('BD','Bangladesh','880'),('BB','Barbados','1246'),('BY','Belarus','375'),('BE','Belgium','32'),('BZ','Belize','501'),('BJ','Benin','229'),
 ('BM','Bermuda','1441'),('BT','Bhutan','975'),('BO','Bolivia','591'),('BA','Bosnia and Herzegovina','387'),('BW','Botswana','267'),('BR','Brazil','55'),
 ('BN','Brunei','673'),('BG','Bulgaria','359'),('BF','Burkina Faso','226'),('BI','Burundi','257'),('CV','Cabo Verde','238'),('KH','Cambodia','855'),
 ('CM','Cameroon','237'),('CA','Canada','1'),('KY','Cayman Islands','1345'),('CF','Central African Republic','236'),('TD','Chad','235'),('CL','Chile','56'),
 ('CN','China','86'),('CO','Colombia','57'),('KM','Comoros','269'),('CG','Congo','242'),('CD','Congo (DRC)','243'),('CR','Costa Rica','506'),
 ('CI',"Côte d'Ivoire",'225'),('HR','Croatia','385'),('CU','Cuba','53'),('CW','Curaçao','599'),('CY','Cyprus','357'),('CZ','Czechia','420'),('DK','Denmark','45'),
 ('DJ','Djibouti','253'),('DM','Dominica','1767'),('DO','Dominican Republic','1'),('EC','Ecuador','593'),('EG','Egypt','20'),('SV','El Salvador','503'),
 ('GQ','Equatorial Guinea','240'),('ER','Eritrea','291'),('EE','Estonia','372'),('SZ','Eswatini','268'),('ET','Ethiopia','251'),('FJ','Fiji','679'),('FI','Finland','358'),
 ('FR','France','33'),('GF','French Guiana','594'),('GA','Gabon','241'),('GM','Gambia','220'),('GE','Georgia','995'),('DE','Germany','49'),('GH','Ghana','233'),
 ('GI','Gibraltar','350'),('GR','Greece','30'),('GD','Grenada','1473'),('GP','Guadeloupe','590'),('GU','Guam','1671'),('GT','Guatemala','502'),('GN','Guinea','224'),
 ('GW','Guinea-Bissau','245'),('GY','Guyana','592'),('HT','Haiti','509'),('HN','Honduras','504'),('HK','Hong Kong','852'),('HU','Hungary','36'),('IS','Iceland','354'),
 ('IN','India','91'),('ID','Indonesia','62'),('IR','Iran','98'),('IQ','Iraq','964'),('IE','Ireland','353'),('IL','Israel','972'),('IT','Italy','39'),('JM','Jamaica','1876'),
 ('JP','Japan','81'),('JO','Jordan','962'),('KZ','Kazakhstan','7'),('KE','Kenya','254'),('KI','Kiribati','686'),('XK','Kosovo','383'),('KW','Kuwait','965'),
 ('KG','Kyrgyzstan','996'),('LA','Laos','856'),('LV','Latvia','371'),('LB','Lebanon','961'),('LS','Lesotho','266'),('LR','Liberia','231'),('LY','Libya','218'),
 ('LI','Liechtenstein','423'),('LT','Lithuania','370'),('LU','Luxembourg','352'),('MO','Macao','853'),('MG','Madagascar','261'),('MW','Malawi','265'),
 ('MY','Malaysia','60'),('MV','Maldives','960'),('ML','Mali','223'),('MT','Malta','356'),('MH','Marshall Islands','692'),('MQ','Martinique','596'),('MR','Mauritania','222'),
 ('MU','Mauritius','230'),('YT','Mayotte','262'),('MX','Mexico','52'),('FM','Micronesia','691'),('MD','Moldova','373'),('MC','Monaco','377'),('MN','Mongolia','976'),
 ('ME','Montenegro','382'),('MA','Morocco','212'),('MZ','Mozambique','258'),('MM','Myanmar','95'),('NA','Namibia','264'),('NR','Nauru','674'),('NP','Nepal','977'),
 ('NL','Netherlands','31'),('NC','New Caledonia','687'),('NZ','New Zealand','64'),('NI','Nicaragua','505'),('NE','Niger','227'),('NG','Nigeria','234'),
 ('KP','North Korea','850'),('MK','North Macedonia','389'),('NO','Norway','47'),('OM','Oman','968'),('PK','Pakistan','92'),('PW','Palau','680'),('PS','Palestine','970'),
 ('PA','Panama','507'),('PG','Papua New Guinea','675'),('PY','Paraguay','595'),('PE','Peru','51'),('PH','Philippines','63'),('PL','Poland','48'),('PT','Portugal','351'),
 ('PR','Puerto Rico','1'),('QA','Qatar','974'),('RE','Réunion','262'),('RO','Romania','40'),('RU','Russia','7'),('RW','Rwanda','250'),('KN','Saint Kitts and Nevis','1869'),
 ('LC','Saint Lucia','1758'),('VC','Saint Vincent and the Grenadines','1784'),('WS','Samoa','685'),('SM','San Marino','378'),('ST','São Tomé and Príncipe','239'),
 ('SA','Saudi Arabia','966'),('SN','Senegal','221'),('RS','Serbia','381'),('SC','Seychelles','248'),('SL','Sierra Leone','232'),('SG','Singapore','65'),
 ('SK','Slovakia','421'),('SI','Slovenia','386'),('SB','Solomon Islands','677'),('SO','Somalia','252'),('ZA','South Africa','27'),('KR','South Korea','82'),
 ('SS','South Sudan','211'),('ES','Spain','34'),('LK','Sri Lanka','94'),('SD','Sudan','249'),('SR','Suriname','597'),('SE','Sweden','46'),('CH','Switzerland','41'),
 ('SY','Syria','963'),('TW','Taiwan','886'),('TJ','Tajikistan','992'),('TZ','Tanzania','255'),('TH','Thailand','66'),('TL','Timor-Leste','670'),('TG','Togo','228'),
 ('TO','Tonga','676'),('TT','Trinidad and Tobago','1868'),('TN','Tunisia','216'),('TR','Türkiye','90'),('TM','Turkmenistan','993'),('TV','Tuvalu','688'),
 ('UG','Uganda','256'),('UA','Ukraine','380'),('AE','United Arab Emirates','971'),('GB','United Kingdom','44'),('US','United States','1'),('UY','Uruguay','598'),
 ('UZ','Uzbekistan','998'),('VU','Vanuatu','678'),('VE','Venezuela','58'),('VN','Vietnam','84'),('YE','Yemen','967'),('ZM','Zambia','260'),('ZW','Zimbabwe','263')]

# ------------------------------------------------------------------ words
TITLE = 'Join PRENET Free: PRENET Registration & Sign Up With MTG'
DESC = ('Join PRENET free: registration is open in pre-launch. Watch the official teaser, then claim your free PRENET place '
        'with MTG as your sponsor in 20 seconds.')
OG_T = 'Get your free place before PRENET launches'
OG_D = 'Watch the 93-second teaser, then claim your free PRENET place with MTG.'

def page():
    css = open(os.path.join(HERE, 'prenet.css')).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '', css)
    css += M.css()
    js = open(os.path.join(HERE, 'prenet.js')).read()
    sky = open(os.path.join(HERE, 'sky.js')).read()
    cfg = {'ref': REF, 'page': 'mtgtribe.com/prenet', 'form': FORM}
    if PREVIEW: cfg['preview'] = 1
    iv = VIDEOS['intro']
    mtgv = {'intro': {'t': iv['t'], 'bar': iv['bar'], 'd': iv['d'], 'o': 'h', 's': media(iv['file']), 'p': a('/prenet/img/prenet-intro-cover-1280.webp')}}
    if not PREVIEW: mtgv['intro']['h'] = media(iv['hd'])
    R = f'href="{REF}" rel="sponsored noopener"' + (' target="_blank"' if PREVIEW else '')
    G = '/prenet/what-is-prenet/'   # the menu's tiles open the guide's parts; the first one plays the 2:54 intro right here
    drop = M.panel('Learn About PRENET', [('play', 'Watch The Full Intro', 'type="button" data-play="intro"'), ('info', 'What Is PRENET?', f'href="{G}"'),
                    ('net', 'How It Works', f'href="{G}#how"'), ('layers', '4 Structures', f'href="{G}#structures"'),
                    ('userplus', 'How To Join', f'href="{G}#join"'), ('shield', 'Is It Legit?', f'href="{G}#legit"'),
                    ('scale', 'Does It Pay?', f'href="{G}#pay"'), ('spark', "What's Next", f'href="{G}#next"'), ('help', 'FAQ', f'href="{G}#faq"')],
                   [('login', 'Log In To PRENET', 'class="li" href="https://prenet.world/login" target="_blank" rel="noopener"'),
                    ('download', 'Presentation (PDF)', f'href="{G}#presentation"'),
                    ('chat', 'PRENET News On WhatsApp', 'class="wa" href="/group/"'), ('grid', "MTG's Income Streams", 'href="/dashboard/"')],
                   ('Claim My Free Place', 'type="button" data-claim'), lang='en')
    body = f'''<a class="skip" href="#top">Skip to the page</a>
<div class="sky" aria-hidden="true"><canvas></canvas></div>
{M.sprite(SPRITE)}
<header class="top">
 <img class="logo" src="{a('/prenet/img/prenet-logo-176.webp')}" srcset="{a('/prenet/img/prenet-logo-176.webp')} 1x, {a('/prenet/img/prenet-logo-352.webp')} 2x" width="176" height="44" alt="PRENET, The Ultimate Network">
 <div class="tr"><span class="inv"><img src="{a('/assets/tribe/mtg-face-200.webp')}" width="28" height="28" alt=""><span class="it">Invited By </span><b>MTG</b></span>{M.button()}</div>
</header>
{drop}
{M.dock("home", PREVIEW)}

<main id="main">
<section class="hero" id="top">
 <p class="tag"><i aria-hidden="true"></i>Pre-Launch · Free Registration</p>
 <h1><span class="sr">PRENET: </span>Get Your Free Place <span class="g">Before PRENET Launches.</span></h1>
 <p class="lead"><b>{COUNT} already registered.</b> Watch the 93&#8209;second teaser, then claim yours.</p>
 <div class="vidbox">{teaser()}</div>
 <div class="act">
  <button class="cta" type="button" data-claim>Claim My Free Place {ic('arrow', 'go')}</button>
  <p class="meta"><span>{ic('check')}Free</span><span>{ic('check')}Takes 20 Seconds</span><span>{ic('check')}MTG Helps You</span></p>
  <button class="alt" type="button" data-play="intro">{ic('pf')}Watch The Full Intro (2:54)</button>
 </div>
</section>
</main>

<footer class="foot"><p class="gl"><a href="/prenet/what-is-prenet/">What Is PRENET? Read The Full Guide</a></p><p class="gl"><a href="/prenet/de/" hreflang="de" lang="de">Auf Deutsch lesen: Was ist PRENET?</a></p><p>MTG's own page as an independent PRENET member, not PRENET's official website (prenet.world). {COUNT} registrations as of {COUNT_SRC}. Invited by someone else? Please use their link. <a href="{PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p></footer>

<div class="mod" id="claim" role="dialog" aria-modal="true" aria-labelledby="m-title" hidden>
 <div class="mod-bg" data-close></div>
 <div class="mod-card">
  <button class="mod-x" type="button" data-close aria-label="Close the form">{ic('x')}</button>
  <form id="claim-form" novalidate>
   <h2 id="m-title">Claim Your Free Place</h2>
   <p class="msub">PRENET's free registration opens right after.</p>
   <div class="f"><label for="f-name">First Name</label><input class="in" id="f-name" name="name" autocomplete="given-name" autocapitalize="words" maxlength="60" placeholder="Your first name" aria-describedby="e-name"><small class="fe" id="e-name" role="alert"></small></div>
   <div class="f"><label for="f-email">Email Address</label><input class="in" id="f-email" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="120" placeholder="you@example.com" aria-describedby="e-email"><small class="fe" id="e-email" role="alert"></small></div>
   <div class="f"><label for="f-phone">WhatsApp Number</label>
    <div class="ph"><div class="cc"><span class="cc-show" id="cc-show" aria-hidden="true">🇿🇦 +27</span><select id="f-cc" aria-label="Country code"></select></div>
     <input class="in" id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel-national" maxlength="20" placeholder="82 123 4567" aria-describedby="e-phone h-phone"></div>
    <small class="hint" id="h-phone">MTG sends your links and updates here.</small><small class="fe" id="e-phone" role="alert"></small></div>
   <div class="hp" aria-hidden="true"><label for="f-web">Leave this empty</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
   <p class="ferr" id="f-err" role="alert"></p>
   <button class="cta sendb" type="submit" id="f-send"><span class="bl">Get My Free Place</span>{ic('arrow', 'go')}</button>
   <p class="legal">{ic('lock')}<span>By tapping the button you agree that MTG may contact you about PRENET by email and WhatsApp. Unsubscribe any time. <a href="{PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></span></p>
  </form>
  <div class="done" id="done" hidden tabindex="-1">
   <svg class="okm" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="38"/><path d="M26 43l11 11 21-23"/></svg>
   <h2 id="d-title">You're In!</h2>
   <p id="d-text">Your place is saved. Now create your free PRENET account, with MTG as your sponsor.</p>
   <p class="count" id="d-count"><svg viewBox="0 0 36 36" aria-hidden="true"><circle class="tr" cx="18" cy="18" r="15.9"/><circle class="pr" id="d-pr" cx="18" cy="18" r="15.9" pathLength="100"/></svg><span>Opening PRENET In <b id="d-sec">3</b></span></p>
   <a class="cta" id="d-go" {R}>Open PRENET Now {ic('arrow', 'go')}</a>
   <button type="button" class="lnk" id="d-stay">Wait, Stay On This Page</button>
   <p class="dprev" id="d-prev" hidden>Preview only: on mtgtribe.com, PRENET's registration page opens by itself here. In this preview, tap Open PRENET Now.</p>
   <button type="button" class="lnk" id="d-again" hidden>Not You? Use The Form</button>
  </div>
 </div>
</div>

<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-h" id="pl-pop"><div class="pl-dev">{bar('', '')}<div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>
<script>window.PN={json.dumps(cfg, separators=(',', ':'))};window.PNCC={json.dumps(CC, ensure_ascii=False, separators=(',', ':'))};window.MTGV={json.dumps(mtgv, separators=(',', ':'))};{'window.MTG_PREVIEW=1;' if PREVIEW else ''}</script>
<script src="{a('/assets/tribe/mtg-player.js')}" defer></script>
<script>{sky}</script>
<script>{js}</script>
<script>{M.js()}</script>
<script src="{a('/assets/video-return.js')}" defer></script>'''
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
<meta name="theme-color" content="#062a57">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(OG_T)}">
<meta property="og:description" content="{esc(OG_D)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{SITE}{a('/prenet/img/og-prenet.jpg')}"><meta property="og:image:secure_url" content="{SITE}{a('/prenet/img/og-prenet.jpg')}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Get your free place before PRENET launches: MTG's PRENET page at mtgtribe.com/prenet">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(OG_T)}">
<meta name="twitter:description" content="{esc(OG_D)}">
<meta name="twitter:image" content="{SITE}{a('/prenet/img/og-prenet.jpg')}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preload" href="{a('/prenet/fonts/manrope-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://media.bitcoinwealthpays.com">
<link rel="preload" as="image" href="{a('/prenet/img/prenet-teaser-cover-640.webp')}" imagesrcset="{a('/prenet/img/prenet-teaser-cover-640.webp')} 640w, {a('/prenet/img/prenet-teaser-cover-960.webp')} 960w, {a('/prenet/img/prenet-teaser-cover-1280.webp')} 1280w" imagesizes="(max-width:980px) 92vw, 620px">
<link rel="stylesheet" href="{a('/assets/tribe/mtg-player.css')}">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))document.documentElement.classList.add('js');</script>
<style>@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({a('/prenet/fonts/manrope-latin.woff2')}) format('woff2')}}{css}</style>
<script type="application/ld+json">{jsonld()}</script>
</head>
<body>
'''
    return head + body + '\n</body>\n</html>\n'

def jsonld():
    mtg = {'@id': SITE + '/altruva/#mtg'}
    tribe = {'@id': SITE + '/#tribe'}
    prenet = {'@id': GUIDE + '#prenet'}   # PRENET itself, described once, on the guide
    img = {'@type': 'ImageObject', 'url': SITE + '/prenet/img/og-prenet.jpg', 'width': 1200, 'height': 630}
    def clips(v):
        ms = v['moments']
        return [{'@type': 'Clip', 'name': t, 'startOffset': s, 'endOffset': ms[i + 1][0] if i + 1 < len(ms) else v['sec'], 'url': f'{URL}?t={s}#v-teaser'}
                for i, (s, t) in enumerate(ms)]
    vids = [{'@type': 'VideoObject', '@id': URL + '#video-' + k, 'name': v['name'], 'description': v['desc'],
             'thumbnailUrl': [SITE + f'/prenet/img/{v["cover"]}-cover-1280.webp'], 'uploadDate': UPLOADED, 'duration': v['iso'],
             'contentUrl': MEDIA + v['file'], 'embedUrl': URL + '#v-teaser', 'inLanguage': 'en', 'author': prenet, 'publisher': tribe,
             'hasPart': clips(v)} for k, v in VIDEOS.items() if k in HOME_VIDEOS]
    g = [
     {'@type': 'WebPage', '@id': URL + '#webpage', 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en', 'isPartOf': {'@id': SITE + '/#website'},
      'breadcrumb': {'@id': URL + '#breadcrumb'}, 'primaryImageOfPage': img, 'datePublished': TODAY, 'dateModified': MODIFIED, 'author': mtg,
      'about': {'@type': 'Organization', '@id': GUIDE + '#prenet', 'name': 'PRENET', 'alternateName': 'PreNet', 'url': 'https://prenet.world',
                'description': 'PRENET, The Ultimate Network: a community network where one free registration places members in four structures, with partner projects connected later by opt-in.'},
      'video': [{'@id': URL + '#video-' + k} for k in HOME_VIDEOS], 'significantLink': [GUIDE], 'potentialAction': {'@type': 'JoinAction', 'target': URL + '#claim', 'name': 'Claim your free PRENET place'}},
     {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'MTG TRIBE', 'publisher': tribe},
     {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': SITE + '/'},
                                                                              {'@type': 'ListItem', 'position': 2, 'name': 'PRENET', 'item': URL}]}] + vids
    g += [{'@type': 'Person', '@id': SITE + '/altruva/#mtg', 'name': 'MTG', 'alternateName': ['MusaTheGiant', 'Musa the Giant'],
           'jobTitle': 'Your Digital Architect', 'url': 'https://www.musathegiant.com', 'image': SITE + '/assets/tribe/mtg-photo-720.jpg?v=2',
           'sameAs': ['https://www.musathegiant.com', 'https://www.tiktok.com/@musathegiant', 'https://www.youtube.com/@mtgtribe', 'https://www.facebook.com/mtgtribe']},
          {'@type': 'Organization', '@id': SITE + '/#tribe', 'name': 'MTG TRIBE', 'url': SITE + '/',
           'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/icon-512.png', 'width': 512, 'height': 512}, 'founder': mtg,
           'sameAs': ['https://www.tiktok.com/@musathegiant', 'https://www.youtube.com/@mtgtribe', 'https://t.me/mtgtribe', 'https://www.facebook.com/mtgtribe']}]
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')

def sitemap_url():
    def x(s): return html.escape(s, quote=False)
    vs = ''.join(f'<video:video><video:thumbnail_loc>{SITE}/prenet/img/{v["cover"]}-cover-1280.webp</video:thumbnail_loc><video:title>{x(v["name"])}</video:title>'
                 f'<video:description>{x(v["desc"])}</video:description><video:content_loc>{MEDIA}{v["file"]}</video:content_loc><video:duration>{v["sec"]}</video:duration>'
                 f'<video:publication_date>{UPLOADED}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>' for k, v in VIDEOS.items() if k in HOME_VIDEOS)
    return (f'<url><loc>{URL}</loc><lastmod>{MODIFIED}</lastmod><image:image><image:loc>{SITE}/prenet/img/og-prenet.jpg</image:loc>'
            f'<image:title>Get your free place before PRENET launches</image:title></image:image>{vs}</url>')

def update_sitemap():
    p = os.path.join(REPO, 'sitemap-home.xml'); s = open(p).read()
    sys.path.insert(0, HERE); import guide, topics
    for u in (URL, guide.URL, SITE + guide.PDF) + tuple(topics.u(t) for t in topics.ORDER):   # the page, the guide, its PDF and the focused pages: each exactly once
        s = re.sub(r'<url><loc>' + re.escape(u) + r'</loc>.*?</url>\n', '', s, flags=re.S)
    anchor = '<url><loc>' + SITE + '/dashboard/</loc>'
    i = s.index(anchor); j = s.index('</url>\n', i) + len('</url>\n')
    s = s[:j] + sitemap_url() + '\n' + guide.sitemap_url() + '\n' + topics.sitemap_urls() + '\n' + s[j:]
    open(p, 'w').write(s)
    q = os.path.join(REPO, 'sitemap.xml'); m = open(q).read()
    m = re.sub(r'(<loc>https://mtgtribe.com/sitemap-home.xml</loc><lastmod>)[^<]+', r'\g<1>' + max(MODIFIED, guide.MODIFIED, topics.MODIFIED), m)
    open(q, 'w').write(m)

if __name__ == '__main__':
    out = page()
    bad = [c for c in ('\u2014', '\u2013') if c in out]
    if bad: sys.exit('em or en dash found in the page: ' + repr(bad))
    if PREVIEW:
        dst = sys.argv[1]
        os.makedirs(dst, exist_ok=True)
        out = out.replace('href="/assets/favicon-32.png?v=2"', 'href="assets/favicon-32.png?v=2"').replace('href="/assets/apple-touch-icon.png?v=2"', 'href="assets/apple-touch-icon.png?v=2"')
        out = re.sub(r'(src|href|srcset|imagesrcset)="/(prenet|mint|assets)/', r'\1="\2/', out)
        out = re.sub(r'(, )/(prenet|mint|assets)/', r'\1\2/', out)
        out = out.replace('"p":"/prenet/', '"p":"prenet/')
        out = re.sub(r'href="/(?!/)', 'href="https://mtgtribe.com/', out)
        out = out.replace('<title>' + esc(TITLE) + '</title>', '<title>PRENET Capture Page</title>\n<link rel="artifact-thumbnail" href="prenet/img/og-prenet.jpg">')
        # the preview host wraps the file in its own document (charset, viewport with viewport-fit=cover): only the page's own parts go in
        for tag in ('<!doctype html>\n', '<html lang="en">\n', '<head>\n', '<meta charset="utf-8">\n',
                    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n', '</head>\n', '<body>\n', '\n</body>', '\n</html>'):
            assert tag in out, tag
            out = out.replace(tag, '', 1)
        open(os.path.join(dst, 'index.html'), 'w').write(out)
        for rel in re.findall(r'(?:src|href|srcset|imagesrcset)="((?:prenet|mint|assets)/[^"?]+)', out) + re.findall(r', ((?:prenet|mint|assets)/[^ "?]+)', out) + re.findall(r'"p":"((?:prenet|mint|assets)/[^"?]+)', out):
            s_, d_ = os.path.join(REPO, rel), os.path.join(dst, rel)
            if os.path.exists(s_) and not os.path.exists(d_):
                os.makedirs(os.path.dirname(d_), exist_ok=True); shutil.copy(s_, d_)
        print('preview written to', dst)
    else:
        if not FORM['action'] or not all(FORM['f'].values()):
            sys.exit('Connect MTG\'s Google Form first (FORM in prenet/_build/build.py): without it, leads would be lost.')
        open(os.path.join(REPO, 'prenet', 'index.html'), 'w').write(out)
        update_sitemap()
        print('prenet/index.html', len(out) // 1024, 'KB; sitemap-home.xml updated (this page and the guide)')
