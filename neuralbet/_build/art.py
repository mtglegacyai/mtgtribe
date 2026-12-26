"""The bus stop world of the Prediction Markets guide, drawn in code (SVG). One picture for the whole guide:
the 7:00 bus, a YES stall, a NO stall and the people in the queue. People are people, never dots (MTG, 18 Dec 2026)."""
SKIN = ['#6b4226', '#8d5a34', '#c68642', '#e0ac7e', '#4a2c1a', '#f1c9a5']
YES, NO, FEE, LEFT, GOLD, CREAM, INK = '#1f9fae', '#e66a4a', '#8a7fd6', '#c98a22', '#f2b93f', '#f6ecd6', '#111e24'
_n = [0]
def uid(p='u'):
    _n[0] += 1; return f'{p}{_n[0]}'

HAIR = {
    'short': '<path d="M-9,-68 a10,10 0 0 1 19,-3 q-6,-2 -11,-1 q-3,4 -8,4z" fill="#17100c"/>',
    'afro': '<circle cx="-1" cy="-73" r="12" fill="#1a110c"/><circle cx="2" cy="-65" r="8.6" fill="SKIN"/>',
    'bun': '<path d="M-9,-67 a10,10 0 0 1 19,-4 q-8,-2 -12,0 q-2,5 -7,4z" fill="#2a1a12"/><circle cx="-8" cy="-77" r="5" fill="#2a1a12"/>',
    'doek': '<path d="M-10,-68 q0,-13 11,-13 q10,0 10,9 q-10,-3 -21,4z" fill="ACC"/><path d="M-9,-76 q-8,-5 -9,2 q3,5 10,4z" fill="ACC"/>',
    'cap': '<path d="M-9,-69 q0,-11 10,-11 q9,0 9,8z" fill="ACC"/><path d="M8,-72 h9 q1,3 -2,3 h-8z" fill="ACC"/>',
    'grey': '<path d="M-9,-66 a10,10 0 0 1 19,-5 q-6,-1 -11,0 q-2,6 -8,5z" fill="#cfd3cd"/>',
}
def person(x, y, skin=0, hair='short', coat='#2f6f68', legs='#1b2a2c', acc=GOLD, hold='', flip=False, s=1, cls='', d=0, wave=False):
    """Feet at (x,y), about 88 tall at s=1, facing right unless flip."""
    sk = SKIN[skin % 6]
    h = HAIR[hair].replace('SKIN', sk).replace('ACC', acc)
    head = f'<circle cx="1" cy="-66" r="9.6" fill="{sk}"/>{h}<circle cx="6.2" cy="-66" r="1.2" fill="#12100e"/><path d="M4,-61.6 q3,1.6 4.6,-.4" fill="none" stroke="#12100e" stroke-width="1" stroke-linecap="round"/>'
    item = {'': '', 'yes': f'<g transform="translate(17,-47) rotate(8)"><rect x="-9" y="-13" width="18" height="24" rx="2.5" fill="{CREAM}"/><rect x="-9" y="-13" width="18" height="7" rx="2.5" fill="{YES}"/></g>',
            'no': f'<g transform="translate(17,-47) rotate(8)"><rect x="-9" y="-13" width="18" height="24" rx="2.5" fill="{CREAM}"/><rect x="-9" y="-13" width="18" height="7" rx="2.5" fill="{NO}"/></g>',
            'both': f'<g transform="translate(17,-49)"><g transform="rotate(-14)"><rect x="-10" y="-14" width="17" height="24" rx="2.5" fill="{CREAM}"/><rect x="-10" y="-14" width="17" height="7" rx="2.5" fill="{YES}"/></g><g transform="rotate(14) translate(4,0)"><rect x="-7" y="-14" width="17" height="24" rx="2.5" fill="#fff6e2"/><rect x="-7" y="-14" width="17" height="7" rx="2.5" fill="{NO}"/></g></g>',
            'bag': f'<rect x="7" y="-26" width="16" height="13" rx="2.5" fill="{acc}"/><path d="M11,-26 q4,-6 8,0" fill="none" stroke="{acc}" stroke-width="2"/>',
            'phone': '<rect x="15" y="-50" width="7" height="12" rx="1.6" fill="#dfe9e2"/>'}[hold]
    if wave: arm = f'<g class="wv"><path d="M4,-47 q9,-6 11,-20" fill="none" stroke="{coat}" stroke-width="6.4" stroke-linecap="round"/><circle cx="15.4" cy="-70" r="3.6" fill="{sk}"/></g>'
    elif hold in ('yes', 'no', 'both', 'phone'): arm = f'<path d="M1,-45 q5,9 14,4" fill="none" stroke="{coat}" stroke-width="6.4" stroke-linecap="round"/><circle cx="16" cy="-41" r="3.4" fill="{sk}"/>'
    else: arm = f'<path d="M1,-45 q3,11 11,17" fill="none" stroke="{coat}" stroke-width="6.4" stroke-linecap="round"/><circle cx="13" cy="-27" r="3.4" fill="{sk}"/>'
    f = ' scale(-1,1)' if flip else ''
    return (f'<g transform="translate({x},{y}) scale({s}){f}"><ellipse cx="1" cy="1" rx="13" ry="2.6" fill="#000" opacity=".28"/><g class="pp {cls}" style="--d:{d}s">'
            f'<path class="lg la" d="M-4,-25 L-5,-2" stroke="{legs}" stroke-width="7" stroke-linecap="round"/><path class="lg lb" d="M5,-25 L6,-2" stroke="{legs}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M-12,-23 C-14,-47 -9,-55 0,-55 C9,-55 13,-47 12,-23 Q0,-19 -12,-23Z" fill="{coat}"/><path d="M-12,-23 C-14,-47 -9,-55 -3,-55 C-7,-46 -7,-34 -6,-21.6Z" fill="#000" opacity=".16"/>'
            f'{head}{item}{arm}</g></g>')

def ticket(x, y, side, price, w=92, h=64, rot=0, cls='', sub='pays $1.00'):
    """A paper ticket with a perforated stub."""
    c = YES if side == 'YES' else NO
    m = uid('tk'); r = 6
    return (f'<g transform="translate({x},{y}) rotate({rot})" class="tkt {cls}"><mask id="{m}"><rect width="{w}" height="{h}" rx="7" fill="#fff"/><circle cx="0" cy="{h/2}" r="{r}" fill="#000"/><circle cx="{w}" cy="{h/2}" r="{r}" fill="#000"/></mask>'
            f'<g mask="url(#{m})"><rect width="{w}" height="{h}" fill="{CREAM}"/><rect width="{w}" height="21" fill="{c}"/><path d="M10,{h-17} H{w-10}" stroke="#bfae88" stroke-width="1.4" stroke-dasharray="2.5 3.5"/></g>'
            f'<text x="{w/2}" y="15.5" text-anchor="middle" class="tk-s" fill="#060f14">{side}</text><text x="{w/2}" y="{h-22}" text-anchor="middle" class="tk-p" fill="{INK}">{price}</text><text x="{w/2}" y="{h-6}" text-anchor="middle" class="tk-m" fill="#5b5641">{sub}</text></g>')

def stall(x, y, side, price, vendor='', w=138, shut=False, label=''):
    """Counter at ground (x is the centre)."""
    c = YES if side == 'YES' else NO; dk = '#14707b' if side == 'YES' else '#a8452b'
    L = x - w / 2; o = [f'<g class="stall">']
    o.append(f'<rect x="{L+6}" y="{y-150}" width="6" height="150" fill="#5a4630"/><rect x="{L+w-12}" y="{y-150}" width="6" height="150" fill="#5a4630"/>')
    o.append(f'<rect x="{L+12}" y="{y-126}" width="{w-24}" height="80" fill="#0a1318"/>')
    if shut: o.append(f'<g><rect x="{L+12}" y="{y-126}" width="{w-24}" height="80" fill="#364349"/>' + ''.join(f'<path d="M{L+12},{y-126+i*10} h{w-24}" stroke="#283237" stroke-width="2"/>' for i in range(1, 8)) + '</g>')
    else: o.append(f'<rect x="{L+12}" y="{y-126}" width="{w-24}" height="80" fill="{GOLD}" opacity=".13"/>{vendor}')
    o.append(f'<rect x="{L}" y="{y-52}" width="{w}" height="10" rx="3" fill="#8a6a45"/><rect x="{L+5}" y="{y-43}" width="{w-10}" height="43" fill="#5f4830"/>' + ''.join(f'<path d="M{L+5+i*(w-10)/5:.1f},{y-43} v43" stroke="#4c3925" stroke-width="2"/>' for i in range(1, 5)))
    n = 7; sw = (w + 16) / n
    o.append('<g>' + ''.join(f'<path d="M{L-8+i*sw:.1f},{y-158} h{sw:.1f} v24 a{sw/2:.1f},{sw/2:.1f} 0 0 1 -{sw:.1f},0z" fill="{c if i%2==0 else CREAM}"/>' for i in range(n)) + f'<rect x="{L-8}" y="{y-162}" width="{w+16}" height="6" rx="3" fill="{dk}"/></g>')
    o.append(ticket(x - 46, y - 38, side, price, w=92, h=0 or 62) if not shut else '')
    if label: o.append(f'<text x="{x}" y="{y-170}" text-anchor="middle" class="sc-l" fill="{CREAM}">{label}</text>')
    return ''.join(o) + '</g>'

def bus(x, y, cls='', sign='7:00', lit=True):
    """x,y = left and wheel bottom. About 300 x 118."""
    win = '#ffe3a1' if lit else '#192a33'
    o = [f'<g transform="translate({x},{y})"><g class="bus {cls}"><ellipse cx="150" cy="2" rx="150" ry="5" fill="#000" opacity=".35"/>']
    o.append(f'<path d="M8,-14 V-98 Q8,-114 26,-114 H266 Q286,-114 291,-96 L298,-52 V-14 Q298,-10 294,-10 H12 Q8,-10 8,-14Z" fill="{CREAM}"/><path d="M8,-40 H298 V-14 Q298,-10 294,-10 H12 Q8,-10 8,-14Z" fill="{GOLD}"/><path d="M8,-44 H298" stroke="#c98a22" stroke-width="3"/>')
    for i in range(5): o.append(f'<rect x="{22+i*42}" y="-98" width="35" height="37" rx="5" fill="{win}"/>')
    o.append(f'<path d="M262,-98 h10 q8,0 10,8 l6,29 h-26 q-4,0 -4,-4 v-29 q0,-4 4,-4z" fill="{win}"/>')
    # passengers and driver
    for px, sk, hr in ((40, 1, '#1a110c'), (82, 3, '#3a2417'), (124, 0, GOLD), (209, 4, '#1a110c')):
        o.append(f'<circle cx="{px}" cy="-74" r="7.5" fill="{SKIN[sk]}"/><path d="M{px-8},-75 a8,8 0 0 1 16,0 q-8,-3 -16,0z" fill="{hr}"/><path d="M{px-10},-61 q2,-7 10,-7 q8,0 10,7z" fill="#2f6f68"/>')
    o.append(f'<circle cx="272" cy="-75" r="6.6" fill="{SKIN[1]}"/><path d="M264.5,-77 q1,-7 8,-7 q7,0 7,6z" fill="#0b2938"/><path d="M264,-61 q1,-8 8,-8 q6,0 7,8z" fill="#0b2938"/>')
    o.append(f'<rect x="226" y="-94" width="26" height="82" rx="4" fill="#d9c79e"/><rect x="229" y="-90" width="9" height="46" rx="2" fill="{win}"/><rect x="240" y="-90" width="9" height="46" rx="2" fill="{win}"/>')
    o.append(f'<rect x="26" y="-111" width="84" height="11" rx="3" fill="#0a1318"/><text x="68" y="-102.4" text-anchor="middle" class="bs-t" fill="{GOLD}">{sign} TOWN</text>')
    o.append('<circle cx="293" cy="-26" r="5" fill="#fff3cf"/>')
    for wx in (66, 236): o.append(f'<circle cx="{wx}" cy="-10" r="17" fill="#091014"/><g class="wh" style="transform-origin:{wx}px -10px"><circle cx="{wx}" cy="-10" r="9.5" fill="#89949a"/><path d="M{wx-8},-10 h16 M{wx},-18 v16" stroke="#394348" stroke-width="2.4"/></g>')
    return ''.join(o) + '</g></g>'

def clock(x, y, r=17, hh=7, mm=0, cls=''):
    import math
    ma = math.radians(mm * 6 - 90); ha = math.radians((hh % 12) * 30 + mm * .5 - 90)
    t = ''.join(f'<path d="M{x+math.cos(math.radians(a))*(r-3):.1f},{y+math.sin(math.radians(a))*(r-3):.1f} L{x+math.cos(math.radians(a))*(r-5.5):.1f},{y+math.sin(math.radians(a))*(r-5.5):.1f}" stroke="#5b5641" stroke-width="1.6"/>' for a in range(0, 360, 30))
    return (f'<g class="ck {cls}"><circle cx="{x}" cy="{y}" r="{r+3}" fill="#1e3039"/><circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}"/>{t}'
            f'<path d="M{x},{y} L{x+math.cos(ha)*r*.5:.1f},{y+math.sin(ha)*r*.5:.1f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path class="mh" style="transform-origin:{x}px {y}px" d="M{x},{y} L{x+math.cos(ma)*r*.74:.1f},{y+math.sin(ma)*r*.74:.1f}" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="2" fill="{NO}"/></g>')

def stop(x, y, mm=0, name='BUS'):
    return (f'<rect x="{x-3}" y="{y-176}" width="6" height="176" rx="3" fill="#697981"/><ellipse cx="{x}" cy="{y}" rx="11" ry="3" fill="#000" opacity=".3"/>'
            f'<rect x="{x-24}" y="{y-152}" width="48" height="24" rx="5" fill="{GOLD}"/><text x="{x}" y="{y-135}" text-anchor="middle" class="bs-s" fill="#111e24">{name}</text>{clock(x, y-181, 17, 7, mm)}')

def tree(x, y, s=1, c='#13394c'):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-3" y="-34" width="6" height="34" fill="#3b2c1d"/><g class="tr"><circle cx="0" cy="-54" r="22" fill="{c}"/><circle cx="-14" cy="-42" r="15" fill="{c}"/><circle cx="14" cy="-43" r="16" fill="{c}"/><circle cx="6" cy="-60" r="9" fill="#1f4e65" opacity=".7"/></g></g>'

def backdrop(W, H, g, sun=600, glow=1):
    """Sky before sunrise, hills, town, road and pavement. g = ground line of the pavement (people's feet)."""
    s, r = uid('sk'), uid('sn'); road = g - 58
    import random; rnd = random.Random(7)
    town = ''.join((lambda bx, bw, bh: f'<rect x="{bx}" y="{road-34-bh}" width="{bw}" height="{bh+34}" fill="#0a1b24"/>' + ''.join(f'<rect x="{bx+4+i*7}" y="{road-28-bh+j*10}" width="3" height="4" fill="{GOLD}" opacity="{rnd.choice([.75,.4,0,0])}"/>' for i in range(max(1, (bw-6)//7)) for j in range(max(1, bh//10))))(bx, rnd.randint(18, 34), rnd.randint(14, 52)) for bx in range(-10, W, 31))
    return (f'<defs><linearGradient id="{s}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07151c"/><stop offset=".45" stop-color="#0e2936"/><stop offset=".74" stop-color="#5b5a2c"/><stop offset=".9" stop-color="#c98a22"/><stop offset="1" stop-color="#f2b93f"/></linearGradient>'
            f'<radialGradient id="{r}"><stop offset="0" stop-color="#ffd977" stop-opacity=".8"/><stop offset=".4" stop-color="#f2b93f" stop-opacity=".28"/><stop offset="1" stop-color="#f2b93f" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{W}" height="{road-14}" fill="url(#{s})"/><g class="sun" opacity="{glow}"><circle cx="{sun}" cy="{road-60}" r="230" fill="url(#{r})"/><circle cx="{sun}" cy="{road-62}" r="66" fill="#ffdc86"/></g>'
            f'<path d="M0,{road-70} Q{W*.14},{road-120} {W*.3},{road-76} T{W*.62},{road-70} T{W},{road-104} V{road} H0Z" fill="#102d3c"/>{town}'
            f'<path d="M0,{road-22} Q{W*.25},{road-48} {W*.5},{road-26} T{W},{road-30} V{road} H0Z" fill="#09171e"/>'
            f'<rect y="{road-14}" width="{W}" height="52" fill="#172329"/><path d="M0,{road+8} H{W}" stroke="#75806f" stroke-width="3" stroke-dasharray="26 22" opacity=".55"/><rect y="{road+34}" width="{W}" height="6" fill="#566369"/><rect y="{road+40}" width="{W}" height="{H-road-40}" fill="#1f2c33"/>'
            + ''.join(f'<path d="M{i*70-20},{H} L{i*70+14},{road+40}" stroke="#172329" stroke-width="2"/>' for i in range(W // 70 + 2)))

def svg(W, H, body, cls='', title='', par='xMidYMax slice'):
    a = f'role="img" aria-label="{title}"' if title else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 {W} {H}" preserveAspectRatio="{par}" {a} focusable="false" data-overlay>{body}</svg>'

def hero():
    W, H, g = 1200, 430, 398
    b = backdrop(W, H, g) + tree(250, g - 20, 1.25) + tree(960, g - 20, 1.1) + tree(1075, g - 14, 1.4) + tree(110, g - 14, 1.3)
    b += bus(452, g - 40, 'arr')
    b += stop(600, g - 4)
    b += stall(402, g, 'YES', '48¢', person(402, g - 30, 1, 'doek', '#7a4a86', acc='#e66a4a', s=.92))
    b += stall(798, g, 'NO', '49¢', person(798, g - 30, 3, 'cap', '#3f6f4d', acc='#1f9fae', flip=True, s=.92))
    b += person(505, g + 8, 0, 'afro', '#d08a3a', hold='yes', cls='hop', d=.1)
    b += person(545, g + 14, 5, 'bun', '#2f6f68', hold='bag', acc='#e66a4a', cls='hop', d=.35)
    b += person(655, g + 12, 4, 'short', '#b8503a', hold='phone', flip=True, cls='hop', d=.22)
    b += person(700, g + 7, 2, 'grey', '#5a6a86', hold='no', flip=True, cls='hop', d=.5)
    b += person(270, g + 6, 1, 'cap', '#3c5f8a', acc=NO, hold='bag', cls='idle', d=.6)
    b += person(925, g + 8, 0, 'doek', '#8f7a2f', acc='#1f9fae', flip=True, cls='idle', d=.9)
    return svg(W, H, b, 'scene', 'A bus stop at sunrise. The 7:00 bus arrives. One stall sells a YES ticket for 48 cents, the other sells a NO ticket for 49 cents, and people wait in the queue.')

def hero_phone():
    """The same morning, framed for a phone: both stalls and their tickets stay in the picture."""
    W, H, g = 430, 430, 398
    b = backdrop(W, H, g, 215) + bus(65, g - 40, 'arr') + stop(215, g - 4)
    b += stall(84, g, 'YES', '48¢', person(84, g - 30, 1, 'doek', '#7a4a86', acc='#e66a4a', s=.92), w=132)
    b += stall(346, g, 'NO', '49¢', person(346, g - 30, 3, 'cap', '#3f6f4d', acc='#1f9fae', flip=True, s=.92), w=132)
    b += person(181, g + 4, 0, 'afro', '#d08a3a', hold='yes', cls='hop', d=.1) + person(250, g + 5, 2, 'grey', '#5a6a86', hold='no', flip=True, cls='hop', d=.5)
    b += person(212, g + 17, 5, 'bun', '#2f6f68', hold='bag', acc='#e66a4a', cls='hop', d=.3)
    return svg(W, H, b, 'scene ph', '')

def bot(x, y, hold='', flip=False, s=1, cls='', d=0, wave=False):
    """The engine as a small friendly robot (our own drawing, not Neural Bet's logo or mascot). Feet at (x,y), about 96 tall."""
    m, mk, dk = '#e4ebea', '#c0ccd2', '#33454a'
    it = {'': '', 'both': f'<g transform="translate(21,-46)"><g transform="rotate(-14)"><rect x="-10" y="-15" width="18" height="26" rx="2.5" fill="{CREAM}"/><rect x="-10" y="-15" width="18" height="8" rx="2.5" fill="{YES}"/></g><g transform="rotate(14) translate(5,0)"><rect x="-7" y="-15" width="18" height="26" rx="2.5" fill="#fff6e2"/><rect x="-7" y="-15" width="18" height="8" rx="2.5" fill="{NO}"/></g></g>',
          'bag': f'<path d="M12,-28 q8,-9 16,0 q8,18 -8,18 q-16,0 -8,-18z" fill="#8a6a45"/><path d="M12,-28 h16" stroke="#5f4830" stroke-width="3" stroke-linecap="round"/><circle cx="20" cy="-18" r="5.4" fill="{GOLD}"/>'}[hold]
    arm = (f'<g class="wv"><path d="M10,-48 q9,-5 11,-19" fill="none" stroke="{mk}" stroke-width="6.4" stroke-linecap="round"/><circle cx="21.4" cy="-70" r="4" fill="{dk}"/></g>' if wave else
           f'<path d="M6,-46 q4,{9 if hold == "both" else 12} 13,{5 if hold == "both" else 17}" fill="none" stroke="{mk}" stroke-width="6.4" stroke-linecap="round"/><circle cx="20" cy="{-40 if hold == "both" else -28}" r="3.8" fill="{dk}"/>')
    f = ' scale(-1,1)' if flip else ''
    return (f'<g transform="translate({x},{y}) scale({s}){f}"><ellipse cx="1" cy="1" rx="15" ry="2.8" fill="#000" opacity=".28"/><g class="pp {cls}" style="--d:{d}s">'
            f'<path class="lg la" d="M-6,-24 L-7,-3" stroke="{dk}" stroke-width="7" stroke-linecap="round"/><path class="lg lb" d="M7,-24 L8,-3" stroke="{dk}" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="-15" y="-56" width="30" height="35" rx="10" fill="{m}"/><path d="M-15,-46 q0,-10 10,-10 h1 q-5,14 -3,35 h1 q-9,0 -9,-10z" fill="#000" opacity=".1"/><rect x="-4" y="-48" width="13" height="9" rx="3" fill="{dk}"/><path class="hb" d="M-2,-43.5 h2.5 l1.5,-2.5 l2,4.5 l1.5,-2 h2" fill="none" stroke="{GOLD}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M1,-88 v-8" stroke="{mk}" stroke-width="2.6"/><circle class="ant" cx="1" cy="-98" r="4" fill="{GOLD}"/><rect x="-16" y="-88" width="34" height="29" rx="11" fill="{m}"/><rect x="-19" y="-79" width="5" height="11" rx="2.5" fill="{mk}"/><rect x="-10" y="-83" width="26" height="18" rx="7" fill="#0c1c24"/>'
            f'<g class="eye"><circle cx="-1" cy="-75" r="2.5" fill="{GOLD}"/><circle cx="8" cy="-75" r="2.5" fill="{GOLD}"/></g><path d="M0,-69.5 q3.5,2.400 7,0" fill="none" stroke="{GOLD}" stroke-width="1.4" stroke-linecap="round"/>'
            f'{it}{arm}</g></g>')

def board(x, y, a='Bitcoin: higher', b='in 15 minutes?', w=172):
    """The question both stalls sell tickets on, on a board (y = ground)."""
    return (f'<g><rect x="{x-w/2+16}" y="{y-150}" width="6" height="150" fill="#5a4630"/><rect x="{x+w/2-22}" y="{y-150}" width="6" height="150" fill="#5a4630"/><rect x="{x-w/2}" y="{y-206}" width="{w}" height="68" rx="12" fill="{CREAM}"/><rect x="{x-w/2}" y="{y-206}" width="{w}" height="68" rx="12" fill="none" stroke="#c98a22" stroke-width="4"/>'
            f'<text x="{x}" y="{y-177}" text-anchor="middle" class="bd" fill="{INK}">{a}</text><text x="{x}" y="{y-153}" text-anchor="middle" class="bd" fill="{INK}">{b}</text></g>')
