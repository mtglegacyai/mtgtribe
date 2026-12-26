"""The scenes of each stop, built from art.py. Every moving part has a class the page's script or styles move."""
from art import *

def two_ticket_stall(x, y):
    """One exchange sells both tickets: a wider stall with a gold awning."""
    w = 230; L = x - w / 2; n = 9; sw = (w + 18) / n
    o = [f'<rect x="{L+6}" y="{y-158}" width="6" height="158" fill="#5a4630"/><rect x="{L+w-12}" y="{y-158}" width="6" height="158" fill="#5a4630"/><rect x="{L+12}" y="{y-134}" width="{w-24}" height="86" fill="#0c1613"/><rect x="{L+12}" y="{y-134}" width="{w-24}" height="86" fill="{GOLD}" opacity=".13"/>']
    o.append(person(x - 30, y - 34, 1, 'doek', '#7a4a86', acc=GOLD, s=.95, wave=True))
    o.append(f'<rect x="{L}" y="{y-56}" width="{w}" height="10" rx="3" fill="#8a6a45"/><rect x="{L+5}" y="{y-47}" width="{w-10}" height="47" fill="#5f4830"/>' + ''.join(f'<path d="M{L+5+i*(w-10)/8:.1f},{y-47} v47" stroke="#4c3925" stroke-width="2"/>' for i in range(1, 8)))
    o.append(''.join(f'<path d="M{L-9+i*sw:.1f},{y-168} h{sw:.2f} v25 a{sw/2:.2f},{sw/2:.2f} 0 0 1 -{sw:.2f},0z" fill="{GOLD if i%2==0 else CREAM}"/>' for i in range(n)) + f'<rect x="{L-9}" y="{y-172}" width="{w+18}" height="6" rx="3" fill="#c98a22"/>')
    o.append(ticket(x - 104, y - 50, 'YES', '48¢', cls='pick-y') + ticket(x + 12, y - 50, 'NO', '53¢', cls='pick-n'))
    return '<g class="stall">' + ''.join(o) + '</g>'

def s1():
    W, H, g = 1100, 380, 350
    b = backdrop(W, H, g, 640) + tree(120, g - 18, 1.2) + tree(985, g - 18, 1.3) + tree(870, g - 20, 1)
    b += '<g class="busrun">' + bus(560, g - 40) + '</g>' + stop(705, g - 4)
    b += two_ticket_stall(430, g)
    b += person(270, g + 7, 0, 'afro', '#d08a3a', hold='phone', cls='idle', d=.2)
    b += person(610, g + 8, 4, 'short', '#b8503a', hold='bag', acc='#1f9fae', cls='idle', d=.5) + person(655, g + 13, 5, 'bun', '#2f6f68', cls='idle', d=.8) + person(760, g + 9, 2, 'grey', '#5a6a86', flip=True, cls='idle', d=.1)
    b += f'<g class="stamp" transform="translate(560,92)"><rect x="-128" y="-32" width="256" height="58" rx="12" fill="#0b1512" opacity=".82"/><text class="stamp-t" y="8" text-anchor="middle" fill="{CREAM}">7:00</text></g>'
    return svg(W, H, b, 'scene sc1', 'One stall at the bus stop sells both tickets: YES for 48 cents and NO for 53 cents. The bus is on its way.')

def s3():
    W, H, g = 1100, 380, 350
    b = backdrop(W, H, g, 550) + tree(80, g - 18, 1.2) + tree(1020, g - 18, 1.3)
    b += '<g class="busrun">' + bus(400, g - 40) + '</g>' + stop(550, g - 4)
    b += stall(352, g, 'YES', '48¢', person(352, g - 30, 1, 'doek', '#7a4a86', acc=NO, s=.92)).replace('class="stall"', 'class="stall st-y"')
    b += stall(748, g, 'NO', '49¢', person(748, g - 30, 3, 'cap', '#3f6f4d', acc=YES, flip=True, s=.92)).replace('class="stall"', 'class="stall st-n"')
    b += '<g class="walker">' + person(0, g + 10, 0, 'afro', '#d08a3a', hold='both', cls='walk', s=1.12) + '</g>'
    b += person(640, g + 8, 4, 'short', '#b8503a', hold='bag', acc=GOLD, flip=True, cls='idle', d=.5) + person(195, g + 7, 5, 'bun', '#2f6f68', hold='phone', cls='idle', d=.3) + person(905, g + 8, 2, 'grey', '#5a6a86', flip=True, cls='idle', d=.1)
    return svg(W, H, b, 'scene sc3', 'Two stalls at the same bus stop. A shopper buys YES at the first stall, walks across, and buys NO at the second.')

def s4():
    """The till slip."""
    W, H, g = 1100, 330, 300
    b = backdrop(W, H, g, 550, .8)
    b += stall(372, g, 'YES', '48¢', person(372, g - 30, 1, 'doek', '#7a4a86', acc=NO, s=.92, wave=True)) + stall(728, g, 'NO', '49¢', person(728, g - 30, 3, 'cap', '#3f6f4d', acc=YES, flip=True, s=.92))
    def slip(x, y, t, a, cls):
        z = ''.join(f'l5,{6 if i%2==0 else -6} ' for i in range(26))
        return (f'<g transform="translate({x},{y})"><g class="slip {cls}"><path d="M0,0 h130 v112 {z.replace("l5","l-5")}z" fill="{CREAM}"/><text x="65" y="24" text-anchor="middle" class="sl-h" fill="{INK}">{t}</text>'
                f'<path d="M14,36 h102" stroke="#bfae88" stroke-width="1.4" stroke-dasharray="3 3"/><text x="14" y="57" class="sl-r" fill="{INK}">100 tickets</text><text x="14" y="80" class="sl-r" fill="{INK}">Handling fee</text><rect x="10" y="88" width="110" height="20" rx="4" fill="{FEE}"/><text x="65" y="103" text-anchor="middle" class="sl-a" fill="#08120f">{a}</text></g></g>')
    b += slip(415, 22, 'KALSHI', '$1.75', 'sa') + slip(555, 22, 'POLYMARKET', '$1.25', 'sb')
    b += person(502, g + 12, 0, 'afro', '#d08a3a', hold='yes', cls='idle', d=.1) + person(598, g + 12, 4, 'bun', '#2f6f68', hold='no', flip=True, cls='idle', d=.4)
    return svg(W, H, b, 'scene sc4', 'Each stall hands over a till slip with its handling fee: $1.75 on Kalshi and $1.25 on Polymarket for 100 tickets.')

def frame(body, cls, title): return svg(640, 300, body, 'scene scf ' + cls, title, 'xMidYMax slice')
def w1():
    g = 274; b = backdrop(640, 300, g, 320, .9) + bus(170, g - 40)
    b += f'<g><rect x="96" y="60" width="6" height="{g-60}" rx="3" fill="#6d7d74"/>' + clock(99, 74, 36, 7, 2) + f'</g><g><rect x="538" y="60" width="6" height="{g-60}" rx="3" fill="#6d7d74"/>' + clock(541, 74, 36, 7, 0) + '</g>'
    b += f'<g class="cap"><rect x="42" y="124" width="114" height="28" rx="8" fill="{YES}"/><text x="99" y="143" text-anchor="middle" class="sc-c" fill="#08120f">Says: late</text><rect x="478" y="124" width="126" height="28" rx="8" fill="{NO}"/><text x="541" y="143" text-anchor="middle" class="sc-c" fill="#08120f">Says: on time</text></g>'
    b += person(262, g + 10, 0, 'afro', '#d08a3a', hold='both', cls='idle', d=.1, s=1.1) + person(390, g + 8, 4, 'short', '#b8503a', flip=True, hold='phone', cls='idle', d=.4)
    return frame(b, 'f1', 'The bus arrives. One stall reads a clock that says late, the other reads a clock that says on time.')
def w2():
    g = 274; b = backdrop(640, 300, g, 320, .9) + stall(150, g, 'YES', '48¢', person(150, g - 30, 1, 'doek', '#7a4a86', acc=NO, s=.92)) + stall(490, g, 'NO', '49¢', shut=True)
    b += f'<g transform="translate(490,{g-88}) rotate(-6)"><rect x="-58" y="-17" width="116" height="34" rx="5" fill="{CREAM}"/><text y="7" text-anchor="middle" class="sc-c" fill="{INK}">SOLD OUT</text></g>'
    b += person(330, g + 10, 0, 'afro', '#d08a3a', hold='yes', cls='idle', d=.1, s=1.12) + person(585, g + 6, 5, 'bun', '#2f6f68', hold='no', cls='walk', d=.2) + person(612, g + 12, 4, 'cap', '#5a6a86', acc=GOLD, hold='no', cls='walk', d=.5)
    return frame(b, 'f2', 'The shopper holds a YES ticket, but the NO stall has just sold out.')
def w3():
    g = 274; b = backdrop(640, 300, g, 320, .9) + '<g class="busrun in">' + bus(170, g - 40) + '</g>' + stall(110, g, 'YES', '48¢', person(110, g - 30, 1, 'doek', '#7a4a86', acc=NO, s=.92)) + stall(530, g, 'NO', '53¢', person(530, g - 30, 3, 'cap', '#3f6f4d', acc=YES, flip=True, s=.92))
    b += f'<g class="oldp" transform="translate(530,{g-196})"><rect x="-62" y="-19" width="124" height="32" rx="9" fill="#0b1512" opacity=".85"/><text y="3" text-anchor="middle" class="sc-c" fill="{CREAM}">was 49¢</text><path d="M-2,-2 h34" stroke="{NO}" stroke-width="3"/></g>'
    b += person(330, g + 10, 0, 'afro', '#d08a3a', hold='yes', cls='walk', d=.1, s=1.12) + person(415, g + 6, 5, 'bun', '#2f6f68', cls='walk', d=.2) + person(440, g + 13, 4, 'short', '#5a6a86', hold='phone', cls='walk', d=.5)
    return frame(b, 'f3', 'The bus comes around the corner, everyone rushes to the NO stall, and its price jumps from 49 to 53 cents.')
def w4():
    g = 274; b = backdrop(640, 300, g, 320, .9) + stall(150, g, 'YES', '48¢', person(150, g - 30, 1, 'doek', '#7a4a86', acc=NO, s=.92)) + stall(490, g, 'NO', '49¢', person(490, g - 30, 3, 'cap', '#3f6f4d', acc=YES, flip=True, s=.92))
    b += '<g class="runner">' + person(330, g + 10, 3, 'cap', '#26333f', acc=GOLD, hold='bag', cls='walk run', s=1.16) + '</g>' + person(262, g + 6, 0, 'afro', '#d08a3a', cls='idle', d=.1, s=1.05, wave=True)
    return frame(b, 'f4', 'The shopper has handed the money to a runner, who carries it between the two stalls.')

def nb():
    """What Is Neural Bet?: your wallet, the Automatic Deposit gate, the company's desk. The coins roll through when the gate is open."""
    W, H, g = 640, 360, 326; b = backdrop(W, H, g, 320, .9)
    sign = lambda x, y, w, t, c=CREAM, f='#14211c': f'<rect x="{x-w/2}" y="{y}" width="{w}" height="28" rx="8" fill="{c}"/><text x="{x}" y="{y+19.5}" text-anchor="middle" class="sc-c" fill="{f}">{t}</text>'
    # your wallet on its little table
    b += f'<g><rect x="104" y="{g-46}" width="112" height="8" rx="3" fill="#8a6a45"/><path d="M116,{g-38} V{g} M204,{g-38} V{g}" stroke="#5f4830" stroke-width="7"/><rect x="118" y="{g-98}" width="84" height="54" rx="9" fill="#7a4a2c"/><path d="M118,{g-82} h84" stroke="#5f3820" stroke-width="3"/><rect x="172" y="{g-80}" width="36" height="22" rx="7" fill="#9a6238"/><circle cx="184" cy="{g-69}" r="4.5" fill="{GOLD}"/><path d="M128,{g-90} h50" stroke="#a9744a" stroke-width="2" stroke-dasharray="4 4"/></g>'
    b += '<g class="sgn">' + sign(160, g - 140, 116, 'Your wallet') + '</g>' + person(68, g + 8, 0, 'afro', '#d08a3a', cls='idle', d=.1, s=1.2, wave=True)
    # the company's desk
    L, w = 436, 152; n = 7; sw = (w + 16) / n
    b += f'<g><rect x="{L+6}" y="{g-150}" width="6" height="150" fill="#5a4630"/><rect x="{L+w-12}" y="{g-150}" width="6" height="150" fill="#5a4630"/><rect x="{L+12}" y="{g-126}" width="{w-24}" height="80" fill="#0c1613"/><rect x="{L+12}" y="{g-126}" width="{w-24}" height="80" fill="{GOLD}" opacity=".13"/>' + bot(L + w / 2, g - 26, flip=True, s=.9) + f'<rect x="{L}" y="{g-52}" width="{w}" height="10" rx="3" fill="#8a6a45"/><rect x="{L+5}" y="{g-43}" width="{w-10}" height="43" fill="#5f4830"/>' + ''.join(f'<path d="M{L+5+i*(w-10)/5:.1f},{g-43} v43" stroke="#4c3925" stroke-width="2"/>' for i in range(1, 5))
    b += ''.join(f'<path d="M{L-8+i*sw:.1f},{g-158} h{sw:.1f} v24 a{sw/2:.1f},{sw/2:.1f} 0 0 1 -{sw:.1f},0z" fill="{"#8a7fd6" if i%2==0 else CREAM}"/>' for i in range(n)) + f'<rect x="{L-8}" y="{g-162}" width="{w+16}" height="6" rx="3" fill="#5d53a3"/></g>' + '<g class="sgn">' + sign(L + w / 2, g - 196, 128, 'The company') + '</g>'
    # the gate: a boom that lifts
    b += f'<g><rect x="296" y="{g-84}" width="16" height="84" rx="4" fill="#59665d"/><rect x="290" y="{g-4}" width="28" height="8" rx="3" fill="#3c4a42"/><g class="arm"><rect x="298" y="{g-82}" width="112" height="11" rx="5.5" fill="{CREAM}"/>' + ''.join(f'<rect x="{322+i*26}" y="{g-82}" width="13" height="11" fill="{NO}"/>' for i in range(3)) + f'</g><circle cx="304" cy="{g-76}" r="8" fill="#2f3b35"/><circle class="lamp" cx="304" cy="{g-76}" r="4"/></g>' + '<g class="sgn">' + sign(318, g - 226, 168, 'Automatic Deposit') + '</g>'
    # digital dollars, rolling
    b += ''.join(f'<g transform="translate(226,{g+10})"><g class="cn cn{i}"><circle r="15" fill="#c98a22"/><circle r="12" fill="{GOLD}"/><text y="6" text-anchor="middle" class="sc-c" fill="#5a3c08">$</text></g></g>' for i in range(3))
    return svg(W, H, b, 'scene scn', 'Your wallet on the left, the company on the right, and between them a gate called Automatic Deposit. When the gate is open, your digital dollars roll through to the company.', 'xMidYMax slice')

def s6():
    W, H, g = 1100, 330, 300
    b = backdrop(W, H, g, 690, .9) + tree(60, g - 18, 1.2) + tree(1040, g - 18, 1.2) + stall(210, g, 'YES', '48¢', person(210, g - 30, 1, 'doek', '#7a4a86', acc=NO, s=.92)) + stall(890, g, 'NO', '49¢', person(890, g - 30, 5, 'bun', '#3f6f4d', flip=True, s=.92))
    items = ''.join(f'<rect x="-46" y="{-104+i*25}" width="16" height="16" rx="4" fill="none" stroke="#5b5641" stroke-width="2"/><path class="tk{i}" d="M-43,{-96+i*25} l4,5 l8,-10" fill="none" stroke="#14707b" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M-20,{-96+i*25} h{(66,52,62,44)[i]}" stroke="#a99a76" stroke-width="4" stroke-linecap="round"/>' for i in range(4))
    b += f'<g transform="translate(560,{g-46}) rotate(3)"><rect x="-64" y="-134" width="128" height="152" rx="10" fill="#8a6a45"/><rect x="-56" y="-122" width="112" height="132" rx="4" fill="{CREAM}"/><rect x="-24" y="-142" width="48" height="18" rx="5" fill="#59665d"/>{items}</g>'
    b += person(468, g + 10, 0, 'afro', '#d08a3a', cls='idle', d=.1, s=1.2, wave=True) + person(660, g + 10, 3, 'cap', '#26333f', acc=GOLD, hold='bag', flip=True, cls='idle', d=.3, s=1.2)
    return svg(W, H, b, 'scene sc6', 'A shopper with a checklist talks to the runner before handing over any money.')

# ---------------------------------------------------------------- small pictures for the route
def mini(body):
    i = uid('ms')
    return svg(150, 104, f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#143029"/><stop offset=".62" stop-color="#8a7430"/><stop offset="1" stop-color="#f2b93f"/></linearGradient></defs><rect width="150" height="80" fill="url(#{i})"/><circle cx="75" cy="66" r="30" fill="#ffdc86" opacity=".85"/><path d="M0,60 Q38,42 78,60 T150,56 V84 H0Z" fill="#17352b"/><rect y="76" width="150" height="28" fill="#22302a"/><rect y="75" width="150" height="3" fill="#59665d"/>' + body, 'mini', '', 'xMidYMid slice')
def minis():
    from math import sin
    crowd = ''.join(person(14 + (i % 7) * 20, 74 + (i // 7) * 24, i % 6, ('afro', 'short', 'doek', 'bun', 'cap')[i % 5], YES if i < 7 else NO, acc=GOLD, s=.46) for i in range(14))
    slip = f'<g transform="translate(48,14)"><path d="M0,0 h56 v66 ' + ''.join(f'l-4,{5 if i%2==0 else -5} ' for i in range(14)) + f'z" fill="{CREAM}"/><path d="M8,14 h40 M8,26 h30" stroke="#a99a76" stroke-width="3" stroke-linecap="round"/><rect x="7" y="40" width="42" height="15" rx="3.5" fill="{FEE}"/><text x="28" y="51" text-anchor="middle" class="mn" fill="#08120f">fee</text></g>'
    chk = f'<g transform="translate(75,50) rotate(4)"><rect x="-30" y="-40" width="60" height="74" rx="6" fill="#8a6a45"/><rect x="-25" y="-34" width="50" height="63" rx="3" fill="{CREAM}"/>' + ''.join(f'<path d="M-19,{-20+i*17} l4,4 l7,-9" fill="none" stroke="#14707b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M-3,{-21+i*17} h21" stroke="#a99a76" stroke-width="3" stroke-linecap="round"/>' for i in range(3)) + '</g>'
    t = lambda x, y, s, p, r: f'<g transform="translate({x},{y}) scale(.72)">{ticket(0, 0, s, p, rot=r)}</g>'
    return [mini(bus(20, 78).replace('translate(20,78)', 'translate(12,84) scale(.42)') + person(112, 95, 0, 'afro', '#d08a3a', hold='yes', s=.62) + person(132, 97, 5, 'bun', '#2f6f68', s=.6)),
            mini(crowd), mini(t(8, 34, 'YES', '48¢', -7) + t(76, 28, 'NO', '49¢', 7)), mini(slip),
            mini(f'<rect x="38" y="48" width="4" height="50" fill="#6d7d74"/><rect x="108" y="48" width="4" height="50" fill="#6d7d74"/>' + clock(40, 42, 23, 7, 0) + clock(110, 42, 23, 7, 6)), mini(chk)]

def nbmini():
    """The small picture for What Is Neural Bet?: your money, the gate, the company's stall."""
    return mini(person(22, 97, 0, 'afro', '#d08a3a', s=.66) + f'<g transform="translate(116,98) scale(.52)"><rect x="-58" y="-126" width="116" height="126" fill="#0c1613"/><rect x="-66" y="-48" width="132" height="48" fill="#5f4830"/><rect x="-70" y="-56" width="140" height="10" rx="3" fill="#8a6a45"/>' + ''.join(f'<path d="M{-74+i*21.2:.1f},-156 h21.2 v22 a10.6,10.6 0 0 1 -21.2,0z" fill="{"#8a7fd6" if i%2==0 else CREAM}"/>' for i in range(7)) + '</g>'
                + f'<rect x="66" y="60" width="6" height="38" rx="2" fill="#59665d"/><g transform="rotate(-62 69 62)"><rect x="67" y="59" width="40" height="5" rx="2.5" fill="{CREAM}"/><rect x="77" y="59" width="7" height="5" fill="{NO}"/><rect x="92" y="59" width="7" height="5" fill="{NO}"/></g>'
                + ''.join(f'<circle cx="{44+i*17}" cy="92" r="6.5" fill="{GOLD}" stroke="#c98a22" stroke-width="2"/>' for i in range(3)))

def busfront(cls=''):
    """The small bus that marks your place on the route (seen from the front)."""
    return (f'<svg class="bf {cls}" viewBox="0 0 44 52" aria-hidden="true"><rect x="3" y="4" width="38" height="41" rx="8" fill="{CREAM}"/><rect x="3" y="28" width="38" height="17" rx="4" fill="{GOLD}"/><rect x="8" y="11" width="28" height="15" rx="4" fill="#17352b"/><circle cx="16" cy="19" r="3.6" fill="{SKIN[1]}"/><path d="M12,18 a4,4 0 0 1 8,0z" fill="#12100e"/><rect x="13" y="6" width="18" height="4" rx="2" fill="#0c1613"/><circle cx="10" cy="36" r="3.2" fill="#fff7df"/><circle cx="34" cy="36" r="3.2" fill="#fff7df"/><rect x="17" y="35" width="10" height="3" rx="1.5" fill="#8a6a24"/><rect x="7" y="44" width="7" height="6" rx="2" fill="#0b1210"/><rect x="30" y="44" width="7" height="6" rx="2" fill="#0b1210"/></svg>')

def crowd_symbols():
    """Four little people for the 100 people picture. --c is the coat (the side they take)."""
    o = []
    for i, (h, sk) in enumerate((('afro', 0), ('short', 2), ('doek', 1), ('bun', 5), ('cap', 3))):
        o.append(f'<symbol id="pc{i}" viewBox="-15 -88 32 92">' + person(0, 0, sk, h, 'var(--c)', acc=GOLD, legs='#0c1714') + '</symbol>')
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + ''.join(o) + '</svg>'

# ================================================================ Neural Bet: the robot is its engine
PMV, KAV = lambda x, g, s=.92: person(x, g - 30, 1, 'doek', '#7a4a86', acc=NO, s=s), lambda x, g, s=.92: person(x, g - 30, 3, 'cap', '#3f6f4d', acc=YES, flip=True, s=s)
def two(xa, xb, g, w=138, y='48¢', n='49¢'):
    """The two exchanges: YES at Polymarket, NO at Kalshi (the prices of Neural Bet's own example)."""
    return stall(xa, g, 'YES', y, PMV(xa, g), w=w, label='Polymarket').replace('class="stall"', 'class="stall st-y"') + stall(xb, g, 'NO', n, KAV(xb, g), w=w, label='Kalshi').replace('class="stall"', 'class="stall st-n"')
def coin(x, y, r=13, cls=''): return f'<g transform="translate({x},{y})"><g class="{cls}"><circle r="{r}" fill="#c98a22"/><circle r="{r-3}" fill="{GOLD}"/><text y="{r*.38:.1f}" text-anchor="middle" class="sc-c" fill="#5a3c08" style="font-size:{r*1.05:.1f}px">$</text></g></g>'
def wallet(x, y, s=1): return f'<g transform="translate({x},{y}) scale({s})"><rect x="-42" y="-56" width="84" height="56" rx="9" fill="#7a4a2c"/><path d="M-42,-40 h84" stroke="#5f3820" stroke-width="3"/><rect x="12" y="-38" width="36" height="22" rx="7" fill="#9a6238"/><circle cx="24" cy="-27" r="4.5" fill="{GOLD}"/><path d="M-32,-48 h50" stroke="#a9744a" stroke-width="2" stroke-dasharray="4 4"/></g>'
def table(x, y, w=112): return f'<rect x="{x-w/2}" y="{y-46}" width="{w}" height="8" rx="3" fill="#8a6a45"/><path d="M{x-w/2+12},{y-38} V{y} M{x+w/2-12},{y-38} V{y}" stroke="#5f4830" stroke-width="7"/>'

def nhero():
    W, H, g = 1200, 430, 398
    b = backdrop(W, H, g) + tree(250, g - 20, 1.25) + tree(960, g - 20, 1.1) + tree(1075, g - 14, 1.4) + tree(110, g - 14, 1.3) + board(600, g - 14)
    b += two(392, 808, g) + '<g class="dash">' + bot(560, g + 12, hold='both', cls='walk', s=1.3) + '</g>'
    b += person(282, g + 8, 0, 'afro', '#d08a3a', cls='idle', d=.1, wave=True) + person(925, g + 8, 5, 'bun', '#2f6f68', flip=True, hold='phone', cls='idle', d=.6) + person(200, g + 6, 2, 'grey', '#5a6a86', cls='idle', d=.4)
    return svg(W, H, b, 'scene wd', 'A small robot, standing for the Neural Bet engine, runs between two stalls. Polymarket sells a YES ticket for 48 cents. Kalshi sells a NO ticket for 49 cents. The question on the board: is Bitcoin higher in 15 minutes?')
def nhero_phone():
    W, H, g = 430, 430, 398
    b = backdrop(W, H, g, 215) + board(215, g - 74, w=164) + two(80, 350, g, w=132) + '<g class="dash sm">' + bot(196, g + 14, hold='both', cls='walk', s=1.25) + '</g>'
    return svg(W, H, b, 'scene ph', '')

def nwhat():
    g = 274; b = backdrop(640, 300, g, 320, .9) + two(300, 540, g, w=126) + person(66, g + 8, 0, 'afro', '#d08a3a', cls='idle', d=.1, s=1.12, wave=True) + wallet(134, g + 6, .72)
    b += '<g class="runner nr">' + bot(396, g + 14, hold='both', cls='walk', s=1.12) + '</g>' + ''.join(coin(178 + i * 24, g + 12, 9, f'hopc h{i}') for i in range(3))
    return frame(b, 'nw', 'You lend digital dollars. A robot, standing for the Neural Bet engine, uses them to buy YES at the Polymarket stall and NO at the Kalshi stall.')

def nhow():
    W, H, g = 1100, 380, 350
    b = backdrop(W, H, g, 550) + tree(80, g - 18, 1.2) + tree(1020, g - 18, 1.3) + board(550, g - 14) + two(374, 726, g)
    b += '<g class="walker">' + bot(0, g + 12, hold='both', cls='walk', s=1.18) + '</g>' + person(195, g + 7, 5, 'bun', '#2f6f68', hold='phone', cls='idle', d=.3) + person(905, g + 8, 2, 'grey', '#5a6a86', flip=True, cls='idle', d=.1)
    return svg(W, H, b, 'scene sc3', 'The robot buys a YES ticket at the Polymarket stall, runs across, and buys a NO ticket at the Kalshi stall.')

def nio():
    """Paying in: crypto rolls in, or a card with a calendar in front of the way out."""
    W, H, g = 640, 300, 274; b = backdrop(W, H, g, 320, .9) + table(320, g + 4, 132) + wallet(320, g - 41, 1.16)
    b += '<g class="only-c">' + person(118, g + 8, 0, 'afro', '#d08a3a', hold='phone', cls='idle', d=.1, s=1.2) + ''.join(coin(176 + i * 34, g - 58 - (16 if i == 1 else 6), 13, f'hopc h{i}') for i in range(3)) + '</g>'
    b += f'<g class="only-k">{person(118, g + 8, 0, "afro", "#d08a3a", cls="idle", d=.1, s=1.2)}<g transform="translate(196,{g-66}) rotate(-8)"><rect x="-38" y="-24" width="76" height="48" rx="7" fill="#3c5f8a"/><rect x="-38" y="-14" width="76" height="10" fill="#1d2f47"/><rect x="-30" y="4" width="16" height="11" rx="2.5" fill="{GOLD}"/><path d="M-6,10 h34" stroke="#a9c0dc" stroke-width="3" stroke-linecap="round"/></g></g>'
    b += '<g class="only-c">' + person(520, g + 8, 0, 'afro', '#d08a3a', flip=True, cls='idle', d=.3, s=1.2, wave=True) + ''.join(coin(412 + i * 30, g - 62 - (12 if i == 1 else 2), 12, f'hopc h{i}') for i in range(2)) + '</g>'
    b += f'<g class="only-k"><g transform="translate(480,{g-34})"><rect x="-56" y="-78" width="112" height="106" rx="10" fill="{CREAM}"/><path d="M-56,-52 V-68 a10,10 0 0 1 10,-10 H46 a10,10 0 0 1 10,10 V-52z" fill="{NO}"/><path d="M-30,-86 v14 M30,-86 v14" stroke="#3c4a42" stroke-width="6" stroke-linecap="round"/><text y="-6" text-anchor="middle" fill="{INK}" class="big30">30</text><text y="16" text-anchor="middle" fill="{INK}" class="sc-c">days</text></g></g>'
    return frame(b, 'nio', 'A wallet on a table. Digital dollars roll in on the left and out on the right. With a bank card, a calendar showing 30 days stands on the way out.')

def nsplit():
    W, H, g = 640, 300, 274; b = backdrop(W, H, g, 320, .9)
    st = lambda x, n, half=False: ''.join(f'<g transform="translate({x},{g-50-i*13})"><ellipse rx="27" ry="9" cy="5" fill="#a8701a"/><rect x="-27" width="54" height="5" fill="#a8701a"/><ellipse rx="27" ry="9" fill="{GOLD}"/><ellipse rx="19" ry="5.6" fill="none" stroke="#c98a22" stroke-width="2"/></g>' for i in range(n)) + (f'<g transform="translate({x},{g-50-n*13})"><path d="M0,-9 a27,9 0 0 0 0,18 v5 a27,9 0 0 1 -27,-9 v-5z" fill="#a8701a"/><path d="M0,-9 a27,9 0 0 0 0,18z" fill="{GOLD}"/></g>' if half else '')
    b += person(62, g + 8, 0, 'afro', '#d08a3a', cls='idle', d=.1, s=1.2, wave=True) + table(140, g + 4, 92) + st(140, 5)
    b += person(262, g + 6, 2, 'bun', '#8f5a86', cls='idle', d=.4, s=1.1) + person(292, g + 11, 5, 'short', '#5d53a3', cls='idle', d=.7, s=1.1) + table(362, g + 4, 92) + st(362, 3, True)
    b += bot(492, g + 10, cls='idle', d=.2, s=1.15) + table(572, g + 4, 92) + st(572, 1, True)
    return frame(b, 'nsp', 'Ten coins shared out: five for the person who lent the money, three and a half for the people who bring in others, one and a half for the company.')

def nterms():
    W, H, g = 640, 300, 274; b = backdrop(W, H, g, 320, .9); L = [150, 118, 140, 96, 146, 110, 132]
    rows = ''.join(f'<path d="M-80,{-150+i*20} h{w}" stroke="{"#c98a22" if i in (1, 4) else "#b7a884"}" stroke-width="{8 if i in (1, 4) else 5}" stroke-linecap="round" opacity="{1 if i in (1, 4) else .8}"/>' for i, w in enumerate(L))
    b += f'<g transform="translate(330,{g-4})"><path d="M-70,-20 L-92,14 M70,-20 L92,14" stroke="#5f4830" stroke-width="8" stroke-linecap="round"/><rect x="-104" y="-212" width="208" height="206" rx="10" fill="#8a6a45"/><rect x="-96" y="-204" width="192" height="190" rx="5" fill="{CREAM}"/><text x="-80" y="-174" fill="{INK}" class="sc-c">TERMS, VERSION 7</text>{rows}</g>'
    b += f'<g class="lens"><g transform="translate(330,{g-134})"><circle r="30" fill="#ffffff" opacity=".28"/><circle r="30" fill="none" stroke="#33454a" stroke-width="7"/><path d="M22,22 L46,46" stroke="#33454a" stroke-width="10" stroke-linecap="round"/></g></g>'
    b += person(150, g + 8, 0, 'afro', '#d08a3a', cls='idle', d=.1, s=1.22, wave=True) + person(498, g + 8, 4, 'bun', '#2f6f68', flip=True, hold='phone', cls='idle', d=.4, s=1.14)
    return frame(b, 'nt', 'Two people read the terms of service on a large board, with a magnifying glass over the lines that matter.')

def nlegit():
    """The checklist talk, with the robot in place of the runner."""
    x = s6(); a = x.index('<g transform="translate(660,'); z = x.rindex('</svg>')
    return (x[:a] + bot(664, 312, hold='bag', flip=True, cls='idle', d=.3, s=1.24) + x[z:]).replace('A shopper with a checklist talks to the runner before handing over any money.', 'A person with a checklist asks the robot, standing for Neural Bet, for proof before handing over any money.')
def nw4():
    g = 274; b = backdrop(640, 300, g, 320, .9) + two(170, 490, g) + '<g class="runner">' + bot(336, g + 12, hold='bag', cls='walk run', s=1.2) + '</g>' + person(272, g + 6, 0, 'afro', '#d08a3a', cls='idle', d=.1, s=1.05, wave=True)
    return frame(b, 'f4', 'You have handed your money to the robot, and it runs between the two stalls with the bag.')

def nminis():
    m = minis(); sheet = lambda b: mini(b)
    st = lambda x, n: ''.join(f'<g transform="translate({x},{92-i*7})"><rect x="-13" y="-2" width="26" height="5" rx="2" fill="#a8701a"/><ellipse rx="13" ry="4.4" cy="-2" fill="{GOLD}"/></g>' for i in range(n))
    cells = ''.join(f'<rect x="{31+c*13}" y="{16+r*13}" width="10.4" height="10.4" rx="2.6" fill="{NO if (r, c) in ((1, 5), (4, 2)) else LEFT}"/>' for r in range(6) for c in range(7))
    ph = f'<g transform="translate(75,54)"><rect x="-24" y="-46" width="48" height="88" rx="9" fill="#10201c" stroke="#c9b27a" stroke-width="2.5"/><rect x="-18" y="-36" width="26" height="15" rx="5" fill="#2f6f68"/><rect x="-6" y="-16" width="24" height="15" rx="5" fill="{GOLD}"/><path d="M-18,30 L-9,20 L0,24 L18,8" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
    io = wallet(75, 90, .82) + f'<g fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path stroke="{GOLD}" d="M52,12 v18 M44,23 l8,8 l8,-8"/><path stroke="{CREAM}" d="M98,31 v-18 M90,20 l8,-8 l8,8"/></g>'
    doc = f'<g transform="translate(75,52)"><rect x="-32" y="-42" width="64" height="84" rx="5" fill="{CREAM}"/>' + ''.join(f'<path d="M-23,{-28+i*13} h{(40,46,34,44,28)[i]}" stroke="{"#c98a22" if i in (1, 3) else "#b7a884"}" stroke-width="{5.5 if i in (1, 3) else 4}" stroke-linecap="round"/>' for i in range(5)) + '<circle cx="20" cy="18" r="14" fill="#fff" opacity=".5"/><circle cx="20" cy="18" r="14" fill="none" stroke="#33454a" stroke-width="4"/><path d="M30,28 l11,11" stroke="#33454a" stroke-width="6" stroke-linecap="round"/></g>'
    return dict(what=mini(bot(75, 100, cls='', s=.9, wave=True)), how=m[2], app=mini(ph), money=nbmini(), io=mini(io), split=mini(st(38, 8) + st(75, 5) + st(112, 2)), results=mini(f'<rect x="25" y="10" width="101" height="88" rx="8" fill="#10201c"/>' + cells), risk=m[4], terms=mini(doc), legit=m[5], b_what=m[0], b_price=m[1], b_fees=m[3])

def botface(cls=''):
    """The robot's face: it marks your place on the dashboard."""
    return (f'<svg class="bf {cls}" viewBox="0 0 44 52" aria-hidden="true"><path d="M22,12 V5" stroke="#c3cfcd" stroke-width="3"/><circle cx="22" cy="5" r="4" fill="{GOLD}"/><rect x="1" y="22" width="6" height="14" rx="3" fill="#c3cfcd"/><rect x="37" y="22" width="6" height="14" rx="3" fill="#c3cfcd"/><rect x="4" y="11" width="36" height="35" rx="13" fill="#e4ebea"/>'
            f'<rect x="9" y="18" width="26" height="21" rx="8" fill="#10201c"/><circle cx="17" cy="27" r="3" fill="{GOLD}"/><circle cx="27" cy="27" r="3" fill="{GOLD}"/><path d="M18,33 q4,3 8,0" fill="none" stroke="{GOLD}" stroke-width="1.8" stroke-linecap="round"/></svg>')
