"""Builds mtgtribe.com/prenet: MTG's PRENET capture page (MTG, 2 Dec 2026).

python3 prenet/_build/build.py                       writes prenet/index.html and its sitemap-home.xml entry
PN_PREVIEW=1 python3 prenet/_build/build.py <dir>    writes the private preview copy (relative links, lighter videos)

The job of the page (MTG, 2 Dec 2026): "capture the leads ... name, email address and cell phone number", show PRENET's two
official videos (the 1:33 teaser and the 2:54 intro) with strong calls to action, look like PRENET's own website, and after
the visitor opts in, show a confirmation and send them on to MTG's PRENET link (REF), so they register under him.

Leads go to MTG's Google Form (FORM below), the way William's Bellver lead page does it: a no-cors POST to the form's
formResponse address, one Google Sheet behind it, follow-up emails from there. Until FORM['action'] is filled in, only the
preview can be built (the live build stops, so no lead is ever lost).

Videos: Cloudflare R2, bucket bitcoinwealth-media, folder prenet/, served at media.bitcoinwealthpays.com (mtgtribe.com is
near GitHub Pages' 1 GB and is not on Cloudflare; the /mint replay lives there too). Covers and the social preview:
tools/prenet/covers.py. No em or en dashes anywhere."""
import hashlib, html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = 'https://mtgtribe.com'
URL = SITE + '/prenet/'
REF = 'https://prenet.world/ref/mtg'                       # MTG's PRENET link: every registration button, and the redirect
MEDIA = 'https://media.bitcoinwealthpays.com/prenet/'
PREVIEW = os.environ.get('PN_PREVIEW') == '1'
TODAY = '2026-12-02'
MODIFIED = '2026-12-02'
PRIVACY = 'https://www.musathegiant.com/privacy-policy.html'

# MTG's Google Form. Fill in from the form's own page (tools/prenet/README.md): the formResponse address and each question's
# entry number. The page sends six answers: first name, email, WhatsApp number, WhatsApp group (Yes or No), where the
# visitor came from, and the consent they gave.
FORM = dict(action='', f=dict(name='', email='', phone='', group='', source='', consent=''))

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
 'up': '<path d="m18 15-6-6-6 6"/>',
 'down': '<path d="m6 9 6 6 6-6"/>',
 'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/>',
 'layers': '<path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
 'order': '<path d="M3 6h18"/><path d="M7 12h10"/><path d="M10 18h4"/>',
 'network': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
 'toggle': '<rect x="2" y="6" width="20" height="12" rx="6"/><circle cx="16" cy="12" r="2"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'lock': '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 'mail': '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 'video': '<path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
 'calendar': '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
 'bell': '<path d="M10.268 21a2 2 0 0 0 3.464 0"/><path d="M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673C19.41 13.956 18 12.499 18 8A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"/>',
 'link': '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
}
SOCIAL = open(os.path.join(REPO, 'mint', '_build', 'social-symbols.svg')).read()   # telegram, facebook, tiktok, youtube (shared with /mint)
def ic(name, cls=''): return f'<svg class="ic{(" " + cls) if cls else ""}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' +
  ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items()) +
  '<symbol id="i-max" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></symbol>'
  '<symbol id="i-min" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/></symbol>'
  '<symbol id="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6l12 12M18 6L6 18"/></symbol>'
  '<symbol id="i-pf" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M8 5.2v13.6a1 1 0 0 0 1.5.86l11-6.8a1 1 0 0 0 0-1.72l-11-6.8A1 1 0 0 0 8 5.2z"/></symbol>' +
  SOCIAL + '</defs></svg>')

# ------------------------------------------------------------------ the two official PRENET videos (both 16:9: they play in the laptop)
VIDEOS = {
 'teaser': dict(file='prenet-teaser.mp4', hd='prenet-teaser-1080p.mp4', cover='prenet-teaser', d='1:33', iso='PT1M33S', sec=93,
   t='PRENET Teaser: When Will You Join?', bar='PRENET · Official Teaser', tag='Official',
   cap='The network that forms before the next big trend', name='PRENET official teaser: when will you join? (1:33)',
   desc="PRENET's official 93 second teaser: members joining from every continent, one free registration, and opt-in projects such as NEX Generation Systems, Gaming and Entertainment, and Health and Lifestyle."),
 'intro': dict(file='prenet-intro.mp4', hd='prenet-intro-1080p.mp4', cover='prenet-intro', d='2:54', iso='PT2M54S', sec=174,
   t='What Is PRENET? The Official Intro', bar='PRENET · Official Intro', tag='Official',
   cap='Four structures, 32 languages, the projects on the way', name='What is PRENET? The official intro video (2:54)',
   desc="PRENET's official intro: one free registration in four structures (Matrix, Mono Line, Unilevel and Binary), 32 languages, and the projects on the way, such as NEX Generation and PAIOS."),
}
UPLOADED = '2026-11-27T12:00:00+02:00'

def bar(left, dur):
    return ('<div class="pl-bar"><span class="pl-l"><span class="pl-tx">' + esc(left) + '</span><button type="button" class="pl-b pl-max" data-pl-max aria-label="Full Screen">'
            '<svg class="ic i-max" aria-hidden="true" focusable="false"><use href="#i-max"/></svg><svg class="ic i-min" aria-hidden="true" focusable="false"><use href="#i-min"/></svg>'
            '<span class="t t-max">Full Screen</span><span class="t t-min">Exit Full Screen</span></button></span><i class="pl-cam" aria-hidden="true"></i>'
            '<span class="pl-r"><span class="pl-tx">' + esc(dur) + '</span><button type="button" class="pl-b pl-x" data-pl-x aria-label="Close the video"><span class="t">Close</span>'
            '<svg class="ic" aria-hidden="true" focusable="false"><use href="#i-x"/></svg></button></span></div>')

def media(f):
    return ('media/' + f) if PREVIEW else (MEDIA + f)

def vid(code, eager=False):
    v = VIDEOS[code]
    s640, s1280 = f'/prenet/img/{v["cover"]}-cover-640.webp', f'/prenet/img/{v["cover"]}-cover-1280.webp'
    pri = ' fetchpriority="high"' if eager else ''
    img = (f'<img src="{a(s640)}" srcset="{a(s640)} 640w, {a(s1280)} 1280w" sizes="(max-width:960px) 94vw, 600px" width="1280" height="720" '
           f'loading="{"eager" if eager else "lazy"}"{pri} decoding="async" alt="{esc(v["t"])}: video cover">')
    hd = '' if PREVIEW else f' data-src-hd="{media(v["hd"])}"'
    lab = f'Play: {v["t"]} ({v["d"]})'
    btn = (f'<button type="button" class="vplay pulse" data-code="{code}" data-src="{media(v["file"])}"{hd} aria-label="{esc(lab)}">'
           '<span class="pbtn"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-pf"/></svg></span></button>')
    return (f'<figure class="vid mtgp" id="v-{code}"><div class="pl pl-h"><div class="pl-dev">{bar(v["bar"], v["d"])}<div class="pl-scr">{img}{btn}</div></div>'
            f'<i class="pl-deck" aria-hidden="true"><i></i></i></div><figcaption class="vcap"><span class="vct"><b><span class="vtag">{esc(v["tag"])}</span>{esc(v["t"])}</b>'
            f'<small>{esc(v["cap"])} · {v["d"]}</small></span></figcaption></figure>')

# ------------------------------------------------------------------ the picture of PRENET's own explainer: position by order of registration
def person(x, y, r, cls=''):
    return (f'<g class="nd-g {cls}" transform="translate({x} {y})"><circle r="{r}" class="nd"/>'
            f'<circle cy="{-r * .22:.1f}" r="{r * .26:.1f}" class="hd"/><path d="M{-r * .46:.1f} {r * .5:.1f}a{r * .46:.1f} {r * .46:.1f} 0 0 1 {r * .92:.1f} 0" class="bd"/></g>')

def network():
    top = [(150, 70), (290, 70)]
    you = (220, 160)
    mid = [(115, 250), (220, 250), (325, 250)]
    low = [(55, 330), (140, 330), (220, 330), (300, 330), (385, 330)]
    out = ['<svg class="net" viewBox="0 0 440 400" role="img" aria-labelledby="net-t net-d"><title id="net-t">Position by order of registration</title>'
           '<desc id="net-d">Two earlier registrations sit above you. Every registration after yours is added below you.</desc>'
           '<defs><radialGradient id="nh"><stop offset="0" stop-color="#f5c02a" stop-opacity=".55"/><stop offset="1" stop-color="#f5c02a" stop-opacity="0"/></radialGradient></defs>'
           '<text x="220" y="26" class="lb">Earlier registrations</text>']
    for p in top: out.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{you[0]}" y2="{you[1]}" class="ln"/>')
    for i, p in enumerate(mid): out.append(f'<line x1="{you[0]}" y1="{you[1]}" x2="{p[0]}" y2="{p[1]}" class="lg nl n{i + 1}"/>')
    for i, p in enumerate(low):
        m = mid[min(2, i * 3 // 5)]
        out.append(f'<line x1="{m[0]}" y1="{m[1]}" x2="{p[0]}" y2="{p[1]}" class="ln nl n{i + 4}"/>')
    out += [person(*p, 17, 'dim') for p in top]
    out += [person(*p, 17, f'nw n{i + 1}') for i, p in enumerate(mid)]
    out += [person(*p, 15, f'nw n{i + 4}') for i, p in enumerate(low)]
    out.append(f'<g class="you" transform="translate({you[0]} {you[1]})"><circle r="46" class="halo"/><circle r="28" class="nd"/>'
               '<circle cy="-6.5" r="7.5" class="hd"/><path d="M-13 14a13 13 0 0 1 26 0" class="bd"/></g>'
               '<g class="ytag" transform="translate(262 145)"><rect width="60" height="30" rx="8"/><text x="30" y="21">You</text></g>'
               '<text x="220" y="386" class="lb">Further registrations are added below</text></svg>')
    return ''.join(out)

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
TITLE = 'PRENET: Free Registration in Pre-Launch, Official Videos and How to Join | MTG'
DESC = ('PRENET is in pre-launch and registration is free. Watch the official teaser and intro, see the 4 structures, '
        'and claim your free place with MTG.')
OG_T = 'Get your free place before PRENET launches'
OG_D = "Watch the 1:33 teaser and the 2:54 intro, then claim your free PRENET place with MTG's step-by-step help."

FAQ = [
 ('What Happens After I Tap The Button?',
  "Your details go to MTG, and PRENET's free registration page opens next, with MTG as your sponsor. After that, MTG sends you the live presentation times and the step-by-step videos by email and WhatsApp."),
 ('Is PRENET Really Free To Join?',
  'Yes. Registration is free and no purchase is needed. Each project inside PRENET is activated only by opt-in, when you decide, and each one has its own conditions.'),
 ('Why Register Now, In Pre-Launch?',
  'Positions follow the order of registration, and further registrations are added below. PRENET reports more than 70,000 registrations in pre-launch, and every day more people register.'),
 ('What Are The Four Structures?',
  'One free registration places you in all four at once: the Unilevel (a broad direct level), the Binary (exactly two team sides), the 3-Wide Matrix (three places under each person) and the Mono Line (one shared line, in order of registration).'),
 ('Does Registering Earn Me Money?',
  "Your free registration secures your position in the community. Commissions only come from partner offers you choose to use later, under each partner company's own conditions, so nothing is guaranteed. MTG shows you every step before you decide."),
 ('Is This The Official PRENET Website?',
  "No. This is MTG's own page as an independent PRENET member. PRENET's official website is prenet.world. When you register through MTG's link, MTG becomes your sponsor, at no cost to you. Invited by someone else? Please use their link instead."),
]

def page():
    css = open(os.path.join(HERE, 'prenet.css')).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '', css)
    js = open(os.path.join(HERE, 'prenet.js')).read()
    cfg = {'ref': REF, 'page': 'mtgtribe.com/prenet', 'form': FORM}
    if PREVIEW: cfg['preview'] = 1
    R = f'href="{REF}" rel="sponsored noopener"' + (' target="_blank"' if PREVIEW else '')
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><div class="a"><p>{esc(t)}</p></div></details>' for q, t in FAQ)
    claim_btn = lambda small='No Fees · No Purchase Needed', cls='': (f'<a class="btn btn-gold {cls}" href="#claim"><span class="two">Claim My Free Place<small>{esc(small)}</small></span>{ic("arrow", "go")}</a>')
    tick = f'<span class="tick" aria-hidden="true">{ic("check")}</span>'
    home = 'https://mtgtribe.com' if PREVIEW else ''
    body = f'''<a class="skip" href="#claim">Skip to the form</a>
<div class="sky" aria-hidden="true"></div>
{SPRITE}
<header class="top"><div class="wrap">
 <a class="brand" href="#top" aria-label="PRENET, with MTG: back to the top"><img class="logo" src="{a('/prenet/img/prenet-logo-176.webp')}" srcset="{a('/prenet/img/prenet-logo-176.webp')} 1x, {a('/prenet/img/prenet-logo-352.webp')} 2x" width="176" height="44" alt="PRENET, The Ultimate Network"></a>
 <div class="tr"><span class="inv"><img src="{a('/mint/img/mtg-tribe-logo-96.webp')}" width="30" height="30" alt=""><span class="it">Invited By </span><b>MTG</b></span>
 <a class="btn btn-gold cta-sm" href="#claim">Claim My Free Place {ic('arrow', 'go')}</a></div>
</div></header>

<main id="main">
<section class="hero" id="top"><div class="orb" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap hero-in">
 <p class="tag"><i aria-hidden="true"></i>Pre-Launch Is Open · Registration Is Free</p>
 <h1><span class="sr">PRENET: </span>Get Your Free Place <span class="g">Before PRENET Launches.</span></h1>
 <div class="hero-vid">{vid('teaser', eager=True)}</div>
 <div class="hero-cta">{claim_btn()}<a class="btn btn-ghost" href="#overview">{ic('play')}<span class="two">Watch The Full Intro<small>2 Minutes 54 Seconds</small></span></a></div>
 <p class="lead"><b>70,000+ people</b> have registered in pre-launch. One free registration places you in <b>four structures at once</b>, and positions follow the <b>order of registration</b>. Watch the 93-second teaser, then claim your place with MTG.</p>
 <ul class="trust"><li>{ic('gift')}No Fees</li><li>{ic('shield')}No Purchase Needed</li><li>{ic('layers')}4 Structures, 1 Sign-Up</li><li>{ic('toggle')}Projects Only If You Opt In</li></ul>
 <p class="src">Registration count: PRENET's own update of 29 November 2026.</p>
</div></section>

<section class="sec" id="why"><div class="wrap why">
 <div class="why-art rv">{network()}</div>
 <div class="why-txt">
  <h2 class="rv">Why People Are <span class="g">Registering Early</span></h2>
  <p class="sub rv">PRENET builds the community first and connects the opportunities later. The earlier you register, the more of that community joins after you.</p>
  <ul class="pts">
   <li class="rv"><span class="bi">{ic('gift')}</span><div><h3>Free To Register</h3><p>No fees and no purchase. Each project is activated only by opt-in, when you decide.</p></div></li>
   <li class="rv"><span class="bi">{ic('layers')}</span><div><h3>One Registration, Four Positions</h3><p>You are placed in the Unilevel, the Binary, the 3-Wide Matrix and the Mono Line, all at once.</p></div></li>
   <li class="rv"><span class="bi">{ic('order')}</span><div><h3>The Order Of Registration Counts</h3><p>Positions follow the order of registration, and further registrations are added below. Every day, more people register.</p></div></li>
   <li class="rv"><span class="bi">{ic('network')}</span><div><h3>Build Once, Grow With Every Project</h3><p>New companies and projects connect to the same community, so you never start again from zero.</p></div></li>
  </ul>
  {claim_btn('Free · Takes Less Than A Minute', 'rv')}
 </div>
</div></section>

<section class="sec" id="overview"><div class="wrap ov">
 <h2 class="rv">See The Whole Picture <span class="g">In 2:54</span></h2>
 <p class="sub rv">PRENET's official intro: the four structures, 32 languages and the projects on the way, such as NEX Generation and PAIOS.</p>
 <div class="ov-vid">{vid('intro')}</div>
 <div class="ov-cta rv">{claim_btn('Your Place Is Waiting · No Fees')}<p>Free registration, and MTG helps you one step at a time.</p></div>
</div></section>

<section class="sec claim" id="claim"><div class="wrap claim-in">
 <div class="claim-head">
  <h2>Claim Your Free Place <span class="g">With MTG</span></h2>
  <p class="sub">Leave your details and PRENET's free registration opens next, with MTG as your sponsor. From there, MTG helps you one step at a time.</p>
  <h3 class="gets-h">What You Get From MTG</h3>
  <ul class="gets">
   <li>{tick}<span>Your registration link, and help if you get stuck</span></li>
   <li>{tick}<span>Live presentation times on Zoom and Google Meet</span></li>
   <li>{tick}<span>Step-by-step tutorial videos as soon as they are ready</span></li>
   <li>{tick}<span>Launch news and every update</span></li>
  </ul>
 </div>
 <div class="fcard" id="claim-card">
  <form id="claim-form" novalidate>
   <h3>Get Your Free Place</h3>
   <p class="fsub">3 quick details, then PRENET's free registration opens.</p>
   <div class="f"><label for="f-name">First Name</label><input class="in" id="f-name" name="name" autocomplete="given-name" autocapitalize="words" maxlength="60" placeholder="For example: Thabo" aria-describedby="e-name"><small class="fe" id="e-name" role="alert"></small></div>
   <div class="f"><label for="f-email">Email Address</label><input class="in" id="f-email" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="120" placeholder="you@example.com" aria-describedby="e-email"><small class="fe" id="e-email" role="alert"></small></div>
   <div class="f"><label for="f-phone">WhatsApp Number</label>
    <div class="ph"><div class="cc"><span class="cc-show" id="cc-show" aria-hidden="true">🇿🇦 +27</span><select id="f-cc" aria-label="Country code"></select></div>
     <input class="in" id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel-national" maxlength="20" placeholder="82 123 4567" aria-describedby="e-phone h-phone"></div>
    <small class="hint" id="h-phone">So MTG can send you the presentation links.</small><small class="fe" id="e-phone" role="alert"></small></div>
   <label class="chk"><input type="checkbox" id="f-group" name="group"><span>Also add me to MTG's WhatsApp group for PRENET updates</span></label>
   <label class="chk"><input type="checkbox" id="f-ok" name="ok" aria-describedby="e-ok"><span>I agree that MTG may contact me by email and WhatsApp about PRENET. I can unsubscribe at any time.</span></label>
   <small class="fe" id="e-ok" role="alert"></small>
   <div class="hp" aria-hidden="true"><label for="f-web">Leave this empty</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
   <p class="ferr" id="f-err" role="alert"></p>
   <button class="btn btn-gold sendb" type="submit" id="f-send"><span class="two"><span class="bl">Claim My Free Place</span><small>Next: PRENET's Free Registration</small></span>{ic('arrow', 'go')}</button>
   <p class="safe">{ic('lock')}Your details go only to MTG. Never sold, never shared. <a href="{PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p>
   <p class="fair">Invited by someone else? Please use their link instead.</p>
  </form>
  <div class="done" id="done" hidden tabindex="-1">
   <svg class="okm" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="38"/><path d="M26 43l11 11 21-23"/></svg>
   <h3 id="d-title">You're In!</h3>
   <p id="d-text">Your details are saved. Next: create your free PRENET account, with MTG as your sponsor.</p>
   <p class="count" id="d-count"><svg viewBox="0 0 36 36" aria-hidden="true"><circle class="tr" cx="18" cy="18" r="15.9"/><circle class="pr" id="d-pr" cx="18" cy="18" r="15.9" pathLength="100"/></svg><span>Opening PRENET In <b id="d-sec">5</b></span></p>
   <a class="btn btn-gold sendb" id="d-go" {R}><span class="two">Open PRENET Registration<small>Free · MTG Is Your Sponsor</small></span>{ic('arrow', 'go')}</a>
   <button type="button" class="lnk" id="d-stay">Wait, Let Me Stay On This Page</button>
   <p class="dnote">Look out for MTG's message on email and WhatsApp with your next steps.</p>
   <p class="dprev" id="d-prev" hidden>Preview only: on mtgtribe.com, PRENET's registration page opens by itself at this point. Here, tap the button above.</p>
   <button type="button" class="lnk" id="d-again" hidden>Not You? Use The Form</button>
  </div>
 </div>
 <div class="mtg"><img src="{a('/assets/tribe/mtg-photo-420.webp')}" width="420" height="420" alt="MTG, Your Digital Architect" loading="lazy" decoding="async">
  <p><b>Hi, I'm MTG, Your Digital Architect.</b> I'll send you everything you need to get started, and you can ask me anything along the way. We learn best when we teach others.</p></div>
</div></section>

<section class="sec" id="faq"><div class="wrap">
 <h2 class="rv">Quick <span class="g">Answers</span></h2>
 <div class="faq rv">{faq_html}</div>
 <div class="last rv"><h2>Your Place Is <span class="g">Waiting</span></h2><p>Registration is free, and positions follow the order of registration.</p>{claim_btn()}</div>
</div></section>
</main>

<footer class="foot"><div class="wrap">
 <img class="flogo" src="{a('/mint/img/mtg-tribe-logo-192.webp')}" width="96" height="96" alt="MTG TRIBE logo" loading="lazy" decoding="async">
 <ul class="socs" aria-label="Follow MTG">
  <li><a href="{home}/group/">{ic('whatsapp')}WhatsApp Group</a></li>
  <li><a href="https://t.me/mtgtribe" target="_blank" rel="noopener me">{ic('telegram')}Telegram</a></li>
  <li><a href="https://www.facebook.com/mtgtribe" target="_blank" rel="noopener me">{ic('facebook')}Facebook</a></li>
  <li><a href="https://www.tiktok.com/@joinmtgtribe" target="_blank" rel="noopener me">{ic('tiktok')}TikTok</a></li>
  <li><a href="https://www.youtube.com/@mtgtribe" target="_blank" rel="noopener me">{ic('youtube')}YouTube</a></li>
 </ul>
 <p class="slog">We learn best when we teach others.</p>
 <p class="sig">Let's Get This Crypto! 💪</p>
 <p class="brandline"><strong>MTG 👑 | Your Digital Architect</strong> · <a href="{home}/">mtgtribe.com</a></p>
 <p class="fine">An independent page by a PRENET member, not PRENET's official website (<a href="https://prenet.world" target="_blank" rel="noopener">prenet.world</a>). Joining is free; any earnings depend on partner offers you choose and their own conditions, and are never guaranteed. Education only, not financial advice.</p>
 <p class="fine">The details you send are used only by MTG to send you PRENET information. <a href="{PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a> · Last updated <time datetime="{MODIFIED}">2 December 2026</time> · © 2026 MTG</p>
</div></footer>

<div class="qbar" aria-hidden="true">{claim_btn('Free · Takes Less Than A Minute').replace('<a ', '<a tabindex="-1" ', 1)}</div>
<div class="ud" data-ud><button type="button" data-up aria-label="Back to the top">{ic('up')}</button><button type="button" data-down aria-label="Next section">{ic('down')}</button></div>
<script>window.__mtgUD=1;window.PN={json.dumps(cfg, separators=(',', ':'))};window.PNCC={json.dumps(CC, ensure_ascii=False, separators=(',', ':'))};{'window.MTG_PREVIEW=1;' if PREVIEW else ''}</script>
<script src="{a('/assets/tribe/mtg-player.js')}" defer></script>
<script>{js}</script>
<script src="{a('/assets/video-return.js')}" defer></script>'''
    head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<meta name="keywords" content="PRENET, PRENET world, prenet.world, PRENET registration, join PRENET, PRENET sign up, PRENET pre-launch, PRENET video, what is PRENET, PRENET four structures">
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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&display=swap">
<link rel="preconnect" href="https://media.bitcoinwealthpays.com">
<link rel="preload" as="image" href="{a('/prenet/img/prenet-teaser-cover-640.webp')}" imagesrcset="{a('/prenet/img/prenet-teaser-cover-640.webp')} 640w, {a('/prenet/img/prenet-teaser-cover-1280.webp')} 1280w" imagesizes="(max-width:960px) 94vw, 600px">
<link rel="stylesheet" href="{a('/assets/tribe/mtg-player.css')}">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));if('IntersectionObserver' in window&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))document.documentElement.classList.add('js');</script>
<style>{css}</style>
<script type="application/ld+json">{jsonld()}</script>
</head>
<body>
'''
    return head + body + '\n</body>\n</html>\n'

def jsonld():
    mtg = {'@id': SITE + '/altruva/#mtg'}
    tribe = {'@id': SITE + '/#tribe'}
    prenet = {'@type': 'Organization', 'name': 'PRENET', 'url': 'https://prenet.world'}
    img = {'@type': 'ImageObject', 'url': SITE + '/prenet/img/og-prenet.jpg', 'width': 1200, 'height': 630}
    vids = [{'@type': 'VideoObject', '@id': URL + '#video-' + k, 'name': v['name'], 'description': v['desc'],
             'thumbnailUrl': [SITE + f'/prenet/img/{v["cover"]}-cover-1280.webp'], 'uploadDate': UPLOADED, 'duration': v['iso'],
             'contentUrl': MEDIA + v['file'], 'embedUrl': URL + '#v-' + k, 'inLanguage': 'en', 'author': prenet, 'publisher': tribe}
            for k, v in VIDEOS.items()]
    faq = {'@type': 'FAQPage', '@id': URL + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t in FAQ]}
    g = [
     {'@type': 'WebPage', '@id': URL + '#webpage', 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en', 'isPartOf': {'@id': SITE + '/#website'},
      'breadcrumb': {'@id': URL + '#breadcrumb'}, 'primaryImageOfPage': img, 'datePublished': TODAY, 'dateModified': MODIFIED, 'author': mtg,
      'about': {'@type': 'Organization', 'name': 'PRENET', 'alternateName': 'PreNet', 'url': 'https://prenet.world',
                'description': 'PRENET, The Ultimate Network: a community network where one free registration places members in four structures (Unilevel, Binary, 3-Wide Matrix and Mono Line), with partner projects connected later by opt-in.'},
      'video': [{'@id': URL + '#video-' + k} for k in VIDEOS]},
     {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'MTG TRIBE', 'publisher': tribe},
     {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': SITE + '/'},
                                                                              {'@type': 'ListItem', 'position': 2, 'name': 'PRENET', 'item': URL}]},
     faq] + vids
    g += [{'@type': 'Person', '@id': SITE + '/altruva/#mtg', 'name': 'MTG', 'alternateName': ['MusaTheGiant', 'Musa the Giant'],
           'jobTitle': 'Your Digital Architect', 'url': 'https://www.musathegiant.com', 'image': SITE + '/assets/tribe/mtg-photo-720.jpg?v=2',
           'sameAs': ['https://www.musathegiant.com', 'https://www.tiktok.com/@joinmtgtribe', 'https://www.youtube.com/@mtgtribe', 'https://www.facebook.com/mtgtribe']},
          {'@type': 'Organization', '@id': SITE + '/#tribe', 'name': 'MTG TRIBE', 'url': SITE + '/',
           'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/icon-512.png', 'width': 512, 'height': 512}, 'founder': mtg,
           'sameAs': ['https://www.tiktok.com/@joinmtgtribe', 'https://www.youtube.com/@mtgtribe', 'https://t.me/mtgtribe', 'https://www.facebook.com/mtgtribe']}]
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')

def sitemap_url():
    def x(s): return html.escape(s, quote=False)
    vs = ''.join(f'<video:video><video:thumbnail_loc>{SITE}/prenet/img/{v["cover"]}-cover-1280.webp</video:thumbnail_loc><video:title>{x(v["name"])}</video:title>'
                 f'<video:description>{x(v["desc"])}</video:description><video:content_loc>{MEDIA}{v["file"]}</video:content_loc><video:duration>{v["sec"]}</video:duration>'
                 f'<video:publication_date>{UPLOADED}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>' for v in VIDEOS.values())
    return (f'<url><loc>{URL}</loc><lastmod>{MODIFIED}</lastmod><image:image><image:loc>{SITE}/prenet/img/og-prenet.jpg</image:loc>'
            f'<image:title>Get your free place before PRENET launches</image:title></image:image>{vs}</url>')

def update_sitemap():
    p = os.path.join(REPO, 'sitemap-home.xml'); s = open(p).read()
    s = re.sub(r'<url><loc>' + re.escape(URL) + r'</loc>.*?</url>\n', '', s, flags=re.S)
    anchor = '<url><loc>' + SITE + '/mint/</loc>'
    i = s.index(anchor); j = s.index('</url>\n', i) + len('</url>\n')
    s = s[:j] + sitemap_url() + '\n' + s[j:]
    open(p, 'w').write(s)
    q = os.path.join(REPO, 'sitemap.xml'); m = open(q).read()
    m = re.sub(r'(<loc>https://mtgtribe.com/sitemap-home.xml</loc><lastmod>)[^<]+', r'\g<1>' + MODIFIED, m)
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
        out = re.sub(r'href="/(?!/)', 'href="https://mtgtribe.com/', out)
        out = out.replace('<title>' + esc(TITLE) + '</title>', '<title>PRENET Capture Page</title>\n<link rel="artifact-thumbnail" href="prenet/img/og-prenet.jpg">')
        # the preview host wraps the file in its own document (charset, viewport with viewport-fit=cover): only the page's own parts go in
        for tag in ('<!doctype html>\n', '<html lang="en">\n', '<head>\n', '<meta charset="utf-8">\n',
                    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n', '</head>\n', '<body>\n', '\n</body>', '\n</html>'):
            assert tag in out, tag
            out = out.replace(tag, '', 1)
        open(os.path.join(dst, 'index.html'), 'w').write(out)
        for rel in re.findall(r'(?:src|href|srcset|imagesrcset)="((?:prenet|mint|assets)/[^"?]+)', out) + re.findall(r', ((?:prenet|mint|assets)/[^ "?]+)', out):
            s_, d_ = os.path.join(REPO, rel), os.path.join(dst, rel)
            if os.path.exists(s_) and not os.path.exists(d_):
                os.makedirs(os.path.dirname(d_), exist_ok=True); shutil.copy(s_, d_)
        print('preview written to', dst)
    else:
        if not FORM['action'] or not all(FORM['f'].values()):
            sys.exit('Connect MTG\'s Google Form first (FORM in prenet/_build/build.py): without it, leads would be lost.')
        open(os.path.join(REPO, 'prenet', 'index.html'), 'w').write(out)
        update_sitemap()
        print('prenet/index.html', len(out) // 1024, 'KB; sitemap-home.xml updated')
