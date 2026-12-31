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
S5 = wrap('A person thinks about one hundred dollars, the minimum: registering is free, taking part is a choice', (
    '<circle cx="320" cy="130" r="210" fill="url(#g-glow)" opacity=".35"/>' + person(320, 330, 1.75, 0, '#2f9c93', '#120d0b')
    + '<circle cx="372" cy="196" r="7" fill="#eef2f6"/><circle cx="384" cy="176" r="10" fill="#eef2f6"/><rect x="262" y="26" width="196" height="132" rx="44" fill="#eef2f6"/>'
    '<g transform="translate(360,92)"><g class="beat"><circle r="50" cy="4" fill="#8a6124"/><circle r="50" fill="url(#g-gold)"/><circle r="40" fill="none" stroke="rgba(90,58,10,.45)" stroke-width="2.5"/><text y="11" text-anchor="middle" font-size="31" font-weight="700" fill="#5a3a0a">$100</text></g></g>' +
    '<g transform="translate(118,226)"><rect x="-92" y="-34" width="184" height="68" rx="16" fill="#07090c" stroke="rgba(123,231,218,.5)"/><text y="-5" text-anchor="middle" font-size="21" font-weight="700" fill="#8ff0e2">Registering</text><text y="18" text-anchor="middle" font-size="20" fill="#e9eef3">is free</text></g>'
    '<g transform="translate(524,226)"><rect x="-92" y="-34" width="184" height="68" rx="16" fill="#07090c" stroke="rgba(227,189,107,.5)"/><text y="-5" text-anchor="middle" font-size="21" font-weight="700" fill="#f0cf8a">Taking part</text><text y="18" text-anchor="middle" font-size="20" fill="#e9eef3">is your choice</text></g>'), False)

# what beta testing means: a dress rehearsal. The team fixes a lamp on stage while a small first audience watches and speaks up
def back(x, y, s, hair, top, cls='bob', d=0):
    """somebody in the seats, seen from behind"""
    return f'<g transform="translate({x},{y}) scale({s})"><g class="{cls}" style="animation-delay:{d}s"><path d="M-38 60q0 -46 38 -46t38 46z" fill="{top}"/><rect x="-8" y="4" width="16" height="16" fill="#6d4630"/><circle r="20" cy="-6" fill="{hair}"/></g></g>'


S6 = wrap('A dress rehearsal: a small audience watches while the team on stage fixes a loose lamp', (
    '<rect width="640" height="236" fill="#141a21"/><rect y="236" width="640" height="26" fill="#5a3f2a"/><rect y="236" width="640" height="4" fill="#8a6544"/>'
    '<path d="M322 44 L232 236 H470z" fill="#ffdf9b" opacity=".2"/>'
    '<path d="M0 0h128q-8 60 -34 118t-20 118H0z" fill="#7d2b32"/><path d="M36 0q-2 120 -14 236M78 0q-4 110 -34 236M112 0q-10 90 -40 160" stroke="rgba(0,0,0,.28)" stroke-width="7" fill="none"/>'
    '<path d="M640 0h-128q8 60 34 118t20 118h74z" fill="#7d2b32"/><path d="M604 0q2 120 14 236M562 0q4 110 34 236M528 0q10 90 40 160" stroke="rgba(0,0,0,.28)" stroke-width="7" fill="none"/><rect width="640" height="26" fill="#93363e"/>'
    '<g transform="translate(322,26)"><g class="beat"><path d="M0 0v14" stroke="#c9ced6" stroke-width="4"/><path d="M-20 34q0 -22 20 -22t20 22z" fill="url(#g-sil)"/><ellipse cy="35" rx="20" ry="6" fill="#ffe9b8"/></g></g>'
    '<path d="M286 236V96M330 236V96M286 118h44M286 146h44M286 174h44M286 202h44" stroke="#a9b3bf" stroke-width="5" stroke-linecap="round"/>' +
    person(308, 160, .92, 0, '#2f9c93', '#120d0b') + '<path d="M321 120l14 -30" stroke="#8d5a3b" stroke-width="5.500" stroke-linecap="round"/><path d="M331 92l9 -16" stroke="#dfe5eb" stroke-width="5" stroke-linecap="round"/>' +
    person(420, 240, 1.15, 3, '#5a7fb0', '#2a1a12', face=-1) + '<g transform="translate(396,178) rotate(-6)"><rect x="-16" y="-20" width="32" height="42" rx="4" fill="#eef2f6"/><path d="M-9 -9h18M-9 0h18M-9 9h11" stroke="#7b8590" stroke-width="3"/></g>'
    '<g class="popin"><rect x="96" y="246" width="216" height="46" rx="23" fill="#eef2f6"/><path d="M196 290l10 16 12 -16z" fill="#eef2f6"/><text x="204" y="276" text-anchor="middle" font-size="21" font-weight="700" fill="#11151a">"That lamp is loose"</text></g>' +
    back(120, 330, 1.05, '#14100e', '#b8763a', d=-.2) + back(212, 334, 1.1, '#3b2416', '#4f8f8a', d=-.5) + back(306, 330, 1.05, '#d9b36a', '#7b9a5a', d=-.1) + back(400, 334, 1.1, '#0d0a08', '#c7577a', d=-.6) + back(494, 330, 1.05, '#8b8f96', '#9a7bc0', d=-.35)))
