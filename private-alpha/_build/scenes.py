"""The drawings of the Private Alpha page. Every one is our own SVG (never a screenshot of the app: the app is a private beta).
Only transform and opacity move, and only while the scene is on screen (html class .run on the scene, set in page.js)."""

SKIN = ['#8d5a3b', '#f0c4a0', '#5f3b26', '#c98d62', '#e8b48c', '#74482e']


def person(x, y, s=1, skin=0, top='#3f6f7c', hair='#14100e', cls='', bag='', d=0, face=1):
    """a small person, feet at (x, y); face=-1 looks left"""
    sk = SKIN[skin % len(SKIN)]
    b = f'<g transform="translate(17,-30)"><rect x="0" y="0" width="17" height="24" rx="3" fill="{bag}"/><path d="M5 0v-7h7v7" fill="none" stroke="#c9ced6" stroke-width="2"/><path d="M5.5 5v14M11.5 5v14" stroke="rgba(0,0,0,.25)" stroke-width="2"/></g>' if bag else ''
    return (f'<g transform="translate({x},{y}) scale({s * face},{s})"><g class="{cls}" style="animation-delay:{d}s"><g class="bob" style="animation-delay:{-(x % 7) / 7:.2f}s">'
            f'<ellipse cx="0" cy="1" rx="15" ry="3" fill="rgba(0,0,0,.4)"/>'
            f'<path class="lg1" d="M-5 -24 L-6 -1" stroke="#20242b" stroke-width="7" stroke-linecap="round"/><path class="lg2" d="M5 -24 L6 -1" stroke="#2b3038" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M-13 -24 q-1 -28 13 -28 q14 0 13 28 z" fill="{top}"/><path d="M4 -51 q9 2 9 27 h-6 z" fill="rgba(255,255,255,.12)"/>'
            f'<path class="arm" d="M9 -44 q7 8 6 18" stroke="{sk}" stroke-width="5.5" stroke-linecap="round" fill="none"/>'
            f'<circle cx="0" cy="-63" r="11" fill="{sk}"/><path d="M-11 -64 q0 -13 12 -12 q11 1 10 10 q-6 -5 -12 -4 q-6 1 -10 6z" fill="{hair}"/>'
            f'<circle cx="4" cy="-62" r="1.4" fill="#14100e"/><circle cx="-1.5" cy="-62" r="1.4" fill="#14100e"/><path d="M-1 -57.5 q2.5 2.4 5 0" stroke="#14100e" stroke-width="1.3" fill="none" stroke-linecap="round"/>{b}</g></g></g>')


DEFS = ('<defs><linearGradient id="g-gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe7b4"/><stop offset=".55" stop-color="#e3bd6b"/><stop offset="1" stop-color="#a97b2f"/></linearGradient>'
        '<linearGradient id="g-sil" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#c4ccd6"/><stop offset="1" stop-color="#8f99a6"/></linearGradient>'
        '<linearGradient id="g-hall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101820"/><stop offset="1" stop-color="#1b2730"/></linearGradient>'
        '<linearGradient id="g-desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#39434f"/><stop offset="1" stop-color="#1a2028"/></linearGradient>'
        '<linearGradient id="g-scr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c222a"/><stop offset="1" stop-color="#0d1014"/></linearGradient>'
        '<linearGradient id="g-teal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8ff0e2"/><stop offset="1" stop-color="#2e9b90"/></linearGradient>'
        '<radialGradient id="g-glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffdf9b" stop-opacity=".85"/><stop offset="1" stop-color="#ffdf9b" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="g-glowt" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7be7da" stop-opacity=".5"/><stop offset="1" stop-color="#7be7da" stop-opacity="0"/></radialGradient></defs>')


def coin(x, y, r=13, t='$', cls='', d=0):
    return (f'<g transform="translate({x},{y})"><g class="{cls}" style="animation-delay:{d}s"><circle r="{r}" fill="#8a6124" cy="2"/><circle r="{r}" fill="url(#g-gold)"/><circle r="{r * .74:.1f}" fill="none" stroke="rgba(90,58,10,.45)" stroke-width="1.4"/>'
            f'<text y="{r * .42:.1f}" text-anchor="middle" font-size="{r * 1.15:.1f}" font-weight="700" fill="#5a3a0a">{t}</text></g></g>')


def wrap(label, body, floor=True):
    f = '<rect y="300" width="640" height="60" fill="#0b0e12"/><rect y="299" width="640" height="1.5" fill="rgba(255,255,255,.12)"/>' if floor else ''
    return f'<svg class="sc" viewBox="0 0 640 360" role="img" aria-label="{label}"><rect width="640" height="360" fill="url(#g-hall)"/>{f}{body}</svg>'


def phone(x, y, w, h, inner):
    return (f'<g transform="translate({x},{y})"><rect x="-6" y="-6" width="{w + 12}" height="{h + 12}" rx="26" fill="url(#g-sil)"/><rect x="-3.5" y="-3.5" width="{w + 7}" height="{h + 7}" rx="24" fill="#050608"/>'
            f'<rect width="{w}" height="{h}" rx="21" fill="url(#g-scr)"/><rect x="{w / 2 - 22}" y="8" width="44" height="7" rx="3.5" fill="#000"/>{inner}</g>')


T = 'font-family="inherit"'

# 1. a wallet and a vault, not a trading screen
vault = ('<g transform="translate(468,186)"><rect x="-86" y="-92" width="172" height="196" rx="16" fill="#0c0f13"/><rect x="-86" y="-96" width="172" height="196" rx="16" fill="url(#g-desk)"/><rect x="-74" y="-84" width="148" height="172" rx="10" fill="#12161c" stroke="rgba(255,255,255,.14)"/>'
         '<circle r="58" cy="2" fill="#0a0c10"/><circle r="55" cy="2" fill="url(#g-sil)"/><circle r="47" cy="2" fill="#1a2028"/><g class="spin"><circle r="30" cy="2" fill="none" stroke="url(#g-gold)" stroke-width="5"/>'
         + ''.join(f'<rect x="-3.5" y="-40" width="7" height="22" rx="3.5" fill="url(#g-gold)" transform="translate(0,2) rotate({a})"/>' for a in range(0, 360, 60)) +
         '<circle r="11" cy="2" fill="url(#g-gold)"/></g>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#5b6672"/>' for x in (-66, 66) for y in (-75, 79)) + '</g>')
WALLET = wrap('A phone with a wallet. A digital dollar leaves the wallet and goes into a vault', (
    '<circle cx="468" cy="186" r="170" fill="url(#g-glow)" opacity=".35"/>' + vault +
    phone(62, 24, 214, 316, (
        '<text x="18" y="48" font-size="19" fill="#b4bdc7">Your wallet</text><rect x="16" y="60" width="182" height="82" rx="13" fill="url(#g-sil)"/><text x="30" y="90" font-size="19" font-weight="600" fill="#2a313a">Digital dollars</text><text x="30" y="124" font-size="26" font-weight="700" fill="#11151a">$ $ $</text>'
        '<text x="18" y="173" font-size="19" fill="#b4bdc7">Pick a vault</text>'
        + ''.join(f'<rect x="16" y="{y}" width="182" height="36" rx="10" fill="{f}" stroke="{s}"/><circle cx="32" cy="{y + 18}" r="7" fill="{c}"/><rect x="48" y="{y + 11}" width="{w}" height="6" rx="3" fill="rgba(255,255,255,{o})"/><rect x="48" y="{y + 21}" width="{w - 22}" height="4" rx="2" fill="rgba(255,255,255,.2)"/>'
                  for y, f, s, c, w, o in ((184, '#232a33', '#e3bd6b', '#e3bd6b', 78, .85), (226, '#161b21', 'rgba(255,255,255,.1)', '#4b5560', 66, .35), (268, '#161b21', 'rgba(255,255,255,.1)', '#4b5560', 72, .35))))) +
    '<path d="M284 118 C340 66 380 84 414 150" fill="none" stroke="rgba(227,189,107,.5)" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round"/>' +
    ''.join(f'<g class="hop" style="animation-delay:{d}s">{coin(284, 118, 14)}</g>' for d in (0, 1.3, 2.6))), False)

# 2. the money exchange at the airport
board = ('<g><rect x="150" y="26" width="340" height="112" rx="12" fill="#07090c"/><rect x="150" y="26" width="340" height="112" rx="12" fill="none" stroke="rgba(255,255,255,.18)"/><path d="M196 0v26M444 0v26" stroke="#3a424c" stroke-width="4"/>'
         '<text x="320" y="52" text-anchor="middle" font-size="19" font-weight="700" fill="#e9eef3">Money Exchange</text><path d="M320 64v64" stroke="rgba(255,255,255,.14)"/>'
         '<text x="236" y="82" text-anchor="middle" font-size="19" fill="#b4bdc7">We buy $1 at</text><text x="236" y="118" text-anchor="middle" font-size="32" font-weight="700" fill="#7be7da">R17.80</text>'
         '<text x="404" y="82" text-anchor="middle" font-size="19" fill="#b4bdc7">We sell $1 at</text><text x="404" y="118" text-anchor="middle" font-size="32" font-weight="700" fill="#f0cf8a">R18.20</text></g>')
clerk = person(320, 262, 1.25, 1, '#e8edf2', '#6b4a2c').replace('class="bob"', 'class="nod"')
desk = ('<rect x="196" y="222" width="248" height="82" rx="8" fill="url(#g-desk)"/><rect x="186" y="214" width="268" height="14" rx="7" fill="url(#g-sil)"/>'
        '<g transform="translate(320,264)"><rect x="-74" y="-20" width="148" height="40" rx="10" fill="#0b0e12" stroke="rgba(227,189,107,.55)"/><text y="7" text-anchor="middle" font-size="20" font-weight="700" fill="#f0cf8a" class="beat">keeps R0.40</text></g>')
AIRPORT = wrap('A money exchange at an airport. It buys a dollar at 17 rand 80 and sells it at 18 rand 20, and keeps the 40 cents between the two prices', (
    ''.join(f'<rect x="{x}" y="40" width="96" height="190" rx="4" fill="#16303c" opacity=".7"/>' for x in (22, 522)) + '<path class="plane" d="M0 0l26 -8 16 -14h7l-8 17 20 -4 8 -9h6l-4 14-38 11-9 12h-7l3 -13-17 1z" fill="#b9cbd6" opacity=".6"/>' +
    ''.join(f'<rect x="{x}" y="40" width="96" height="190" rx="4" fill="none" stroke="#3a4a55" stroke-width="4"/>' for x in (22, 522)) +
    board + clerk + desk +
    person(150, 318, 1.15, 0, '#b8763a', '#120d0b', 'inL', '#7be7da') + person(490, 318, 1.15, 3, '#5a7fb0', '#2a1a12', 'inR', '#d98a7a', 0, -1) +
    f'<g class="giveL">{coin(204, 206, 11)}</g><g class="giveR">{coin(320, 206, 11)}</g>'))

# 3. where it is today: a road with four stops
stops = [(86, 'Waiting List', 'open now', 2), (242, 'Invitations', 'in batches', 2), (398, 'Private Beta', 'I am here', 3), (554, 'Open Launch', 'no date yet', 0)]
ROAD = wrap('A road with four stops: the waiting list is open, invitations go out in batches, the private beta is running now, and the open launch has no date yet', (
    ''.join(f'<path d="M{x} 236 l34 -{h} 34 {h}z" fill="#152029"/>' for x, h in ((-10, 90), (60, 130), (150, 86), (300, 120), (420, 96), (520, 140))) + '<rect y="236" width="640" height="124" fill="#0e1318"/><rect y="246" width="640" height="34" fill="#1d242c"/><path d="M0 263h400" stroke="#e3bd6b" stroke-width="3" stroke-dasharray="18 12"/><path d="M400 263h240" stroke="#47515c" stroke-width="3" stroke-dasharray="18 12"/>' +
    ''.join((f'<g transform="translate({x},0)">' + ('<circle cy="150" r="70" fill="url(#g-glow)" opacity=".5"/>' if k == 3 else '') + f'<path d="M0 246v-62" stroke="{"#e3bd6b" if k else "#5b6672"}" stroke-width="4"/><circle cy="150" r="32" fill="#0b0e12"/><circle cy="150" r="30" fill="{"url(#g-gold)" if k else "#20272f"}" stroke="{"none" if k else "#5b6672"}" stroke-width="2"/>' +
             {2: '<path d="M-12 150l8 9 16 -18" fill="none" stroke="#4a300a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>', 3: '<g class="beat"><circle cy="150" r="9" fill="#4a300a"/></g><circle class="ring" cy="150" r="32" fill="none" stroke="#f0cf8a" stroke-width="3"/>', 0: '<rect x="-9" y="147" width="18" height="14" rx="3" fill="#8a94a0"/><path d="M-5.5 147v-5a5.5 5.5 0 0 1 11 0v5" fill="none" stroke="#8a94a0" stroke-width="3"/>'}[k] +
             f'<text y="313" text-anchor="middle" font-size="21" font-weight="700" fill="{"#f2f5f8" if k else "#aab3bd"}">{n}</text><text y="340" text-anchor="middle" font-size="19" fill="{"#e9cf8a" if k == 3 else "#b4bdc7"}">{s}</text></g>') for x, n, s, k in stops) +
    person(448, 272, .78, 0, '#e9eef3', '#120d0b', 'cheer')), False)

# steps
S1 = wrap('A thumb taps the register button on a phone', (
    '<circle cx="320" cy="200" r="210" fill="url(#g-glowt)" opacity=".5"/>' +
    phone(222, 26, 196, 330, (
        '<text x="22" y="56" font-size="22" font-weight="700" fill="#f2f5f8">Create your</text><text x="22" y="82" font-size="22" font-weight="700" fill="#f2f5f8">free account</text>'
        '<rect x="22" y="102" width="152" height="38" rx="19" fill="#eef2f6"/><text x="38" y="126" font-size="18" fill="#545e69">Your email</text><g class="tap1"><rect x="22" y="152" width="152" height="42" rx="21" fill="url(#g-sil)"/><text x="98" y="178" text-anchor="middle" font-size="20" font-weight="700" fill="#11151a">Register</text></g>'
        '<circle class="rip" cx="98" cy="173" r="24" fill="none" stroke="#7be7da" stroke-width="3"/><rect x="22" y="214" width="120" height="6" rx="3" fill="rgba(255,255,255,.16)"/><rect x="22" y="228" width="92" height="6" rx="3" fill="rgba(255,255,255,.1)"/>')) +
    '<g class="thumb"><path d="M344 214 q14 -14 26 0 l28 52 q26 8 40 34 l14 74 h-86 q-18 -50 -28 -74 z" fill="#8d5a3b"/><path d="M345 215 q11 -11 22 0 l5 12 q-12 -8 -22 2 z" fill="#e8c1a4"/><path d="M398 266 q26 8 40 34 l14 74 h-24 q-6 -66 -30 -108z" fill="rgba(0,0,0,.2)"/></g>'), False)
S2 = wrap('One email address, used for everything: the account, the invitation and the login', (
    '<g><rect x="92" y="40" width="456" height="66" rx="33" fill="#0b0e12"/><rect x="92" y="38" width="456" height="66" rx="33" fill="#eef2f6"/><path d="M124 58h30v26h-30z M124 60l15 13 15 -13" fill="none" stroke="#3a424c" stroke-width="3" stroke-linejoin="round"/><text x="172" y="79" font-size="22" font-weight="600" fill="#11151a">you@youremail.com</text><rect class="caret" x="390" y="56" width="2.5" height="30" fill="#2e9b90"/></g>'
    '<path d="M320 106v34M320 140H130v26M320 140v26M320 140h190v26" fill="none" stroke="#e3bd6b" stroke-width="3" stroke-dasharray="4 8" stroke-linecap="round"/>' +
    ''.join(f'<g transform="translate({x},166)"><g class="popin" style="animation-delay:{d}s"><rect x="-82" y="4" width="164" height="150" rx="18" fill="#07090c"/><rect x="-82" width="164" height="150" rx="18" fill="#1b2129" stroke="rgba(255,255,255,.14)"/>{i}<text y="128" text-anchor="middle" font-size="20" font-weight="600" fill="#f2f5f8">{t}</text></g></g>' for x, d, t, i in (
        (130, 0, 'Your account', '<circle cy="46" r="17" fill="url(#g-sil)"/><path d="M-30 96q2 -28 30 -28t30 28z" fill="url(#g-sil)"/>'),
        (320, .3, 'Your invitation', '<rect x="-36" y="34" width="72" height="52" rx="6" fill="url(#g-gold)"/><path d="M-36 38l36 28 36 -28" fill="none" stroke="#5a3a0a" stroke-width="3"/>'),
        (510, .6, 'Your login', '<rect x="-24" y="54" width="48" height="38" rx="8" fill="url(#g-teal)"/><path d="M-14 54v-12a14 14 0 0 1 28 0v12" fill="none" stroke="#8ff0e2" stroke-width="6"/><circle cy="70" r="4.5" fill="#0b2b28"/><path d="M0 70v10" stroke="#0b2b28" stroke-width="4" stroke-linecap="round"/>')))), False)
door = ('<circle cx="500" cy="190" r="150" fill="url(#g-glow)" opacity=".7"/><rect x="438" y="64" width="124" height="238" rx="6" fill="#2a323b"/><rect x="448" y="74" width="104" height="228" fill="#ffe9b8"/><rect x="448" y="74" width="104" height="228" fill="url(#g-gold)" opacity=".45"/>'
        '<path d="M448 74 l-42 -18 v262 l42 -16z" fill="#39434f"/><circle cx="414" cy="196" r="5" fill="#e3bd6b"/><path d="M448 302 L300 360 H640 L552 302z" fill="#ffdf9b" opacity=".16"/>'
        '<rect x="434" y="12" width="132" height="38" rx="9" fill="#07090c" stroke="rgba(227,189,107,.6)"/><text x="500" y="38" text-anchor="middle" font-size="21" font-weight="700" fill="#f0cf8a">Next batch</text>')
S3 = wrap('People wait in a line. The door opens and a small group walks in, then the next group moves up', (
    door + ''.join(person(x, 318, 1.02, k, c, h, 'q' + str(g), '', 0) for x, k, c, h, g in ((350, 0, '#b8763a', '#120d0b', 1), (304, 3, '#5a7fb0', '#2a1a12', 1), (258, 1, '#7b9a5a', '#6b4a2c', 1), (196, 2, '#c7577a', '#0d0a08', 2), (150, 4, '#4f8f8a', '#3b2416', 2), (104, 5, '#9a7bc0', '#120d0b', 2), (46, 1, '#d0a24a', '#4a2f1a', 3)))))
S4 = wrap('An envelope opens and an invitation slides out with a password', (
    '<circle cx="320" cy="210" r="200" fill="url(#g-glow)" opacity=".3"/><path d="M160 172 L320 60 L480 172z" fill="#2a323b"/><g class="letter"><rect x="184" y="96" width="272" height="190" rx="12" fill="#f4f6f8"/><text x="206" y="130" font-size="20" font-weight="700" fill="#11151a">You\'re invited</text><text x="206" y="163" font-size="19" fill="#4a535e">Log in with the email</text><text x="206" y="187" font-size="19" fill="#4a535e">you registered with</text>'
    '<rect x="352" y="107" width="86" height="30" rx="15" fill="#11151a"/>' + ''.join(f'<circle cx="{368 + i * 13.5}" cy="122" r="4" fill="#f0cf8a"/>' for i in range(5)) + '</g>'
    '<path d="M160 172 L320 278 L480 172 V322 a12 12 0 0 1 -12 12 H172 a12 12 0 0 1 -12 -12z" fill="url(#g-sil)"/><path d="M160 328 L286 256 M480 328 L354 256" stroke="rgba(30,36,44,.35)" stroke-width="2.5"/><path d="M160 172 L320 278 L480 172" fill="none" stroke="rgba(30,36,44,.35)" stroke-width="2.5"/><circle cx="320" cy="274" r="22" fill="url(#g-gold)"/><path d="M309 276q4 -14 8 0t8 -4 6 2" fill="none" stroke="#5a3a0a" stroke-width="3" stroke-linecap="round"/>'
    '<g transform="translate(548,96)"><g class="beat"><circle r="24" fill="#e2574c"/><text y="8" text-anchor="middle" font-size="24" font-weight="700" fill="#fff">1</text></g></g>'), False)
S5 = wrap('One hundred dollars, the minimum, drops into a vault only if you choose to', (
    '<circle cx="320" cy="180" r="220" fill="url(#g-glow)" opacity=".4"/><g transform="translate(-148,42)">' + vault + '</g>'
    '<g class="drop"><circle cx="320" cy="78" r="52" fill="#8a6124" /><circle cx="320" cy="73" r="52" fill="url(#g-gold)"/><circle cx="320" cy="73" r="42" fill="none" stroke="rgba(90,58,10,.45)" stroke-width="2.5"/><text x="320" y="85" text-anchor="middle" font-size="32" font-weight="700" fill="#5a3a0a">$100</text></g>' +
    '<g transform="translate(118,226)"><rect x="-92" y="-34" width="184" height="68" rx="16" fill="#07090c" stroke="rgba(123,231,218,.5)"/><text y="-5" text-anchor="middle" font-size="21" font-weight="700" fill="#8ff0e2">Registering</text><text y="18" text-anchor="middle" font-size="20" fill="#e9eef3">is free</text></g>'
    '<g transform="translate(524,226)"><rect x="-92" y="-34" width="184" height="68" rx="16" fill="#07090c" stroke="rgba(227,189,107,.5)"/><text y="-5" text-anchor="middle" font-size="21" font-weight="700" fill="#f0cf8a">Taking part</text><text y="18" text-anchor="middle" font-size="20" fill="#e9eef3">is your choice</text></g>'), False)
