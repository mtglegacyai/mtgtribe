"""The dashboard and the pull-down menu: one glass panel of icon tiles, the look of MTG's Parity menu (MTG, 26 Dec 2026: "a proper, professional,
elegant, premium dashboard similar to the one attached"). build.py calls panel() and menu().

Rules: every page of the guide is one tile, 3 across on every screen; thin gold line icons (lucide, ISC licence, so nothing of Neural Bet's own look);
labels of 1 or 2 lines, Every Word Capitalised. Take Action never holds a join, log-in or referral button for Neural Bet (build.py stops on the link)."""

ICONS = {
 'people': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.870"/><path d="M16 3.130a4 4 0 0 1 0 7.750"/>',
 'pulse': '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
 'play': '<circle cx="12" cy="12" r="10"/><path d="m10 8 6 4-6 4z"/>',
 'flag': '<path d="M4 22V4a1 1 0 0 1 .4-.8A6 6 0 0 1 8 2c3 0 5 2 7.330 2q2 0 3.070-.8A1 1 0 0 1 20 4v10a1 1 0 0 1-.4.8A6 6 0 0 1 16 16c-3 0-5-2-8-2a6 6 0 0 0-4 1.530"/>',
 'chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'bot': '<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
 'scale': '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
 'phone': '<rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/>',
 'wallet': '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
 'inout': '<path d="m3 16 4 4 4-4"/><path d="M7 20V4"/><path d="m21 8-4-4-4 4"/><path d="M17 4v16"/>',
 'pie': '<path d="M21 12c.552 0 1.005-.449.95-.998a10 10 0 0 0-8.953-8.951c-.55-.055-.998.398-.998.95v8a1 1 0 0 0 1 1z"/><path d="M21.21 15.89A10 10 0 1 1 8 2.83"/>',
 'chart': '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
 'umbrella': '<path d="M22 12a10.06 10.06 1 0 0-20 0Z"/><path d="M12 12v8a2 2 0 0 0 4 0"/><path d="M12 2v1"/>',
 'file': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
 'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 'checks': '<path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/>',
 'calc': '<rect width="16" height="20" x="4" y="2" rx="2"/><path d="M8 6h8"/><path d="M16 14v4"/><path d="M16 10h.01"/><path d="M12 10h.01"/><path d="M8 10h.01"/><path d="M12 14h.01"/><path d="M8 14h.01"/><path d="M12 18h.01"/><path d="M8 18h.01"/>',
 'help': '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
 'ticket': '<path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M13 5v2"/><path d="M13 17v2"/><path d="M13 11v2"/>',
 'tag': '<path d="M12.586 2.586A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l6.58-6.58a2.426 2.426 0 0 0 0-3.42z"/><path d="M7.5 7.5h.01"/>',
 'receipt': '<path d="M4 2v20l2-1 2 1 2-1 2 1 2-1 2 1 2-1 2 1V2l-2 1-2-1-2 1-2-1-2 1-2-1-2 1Z"/><path d="M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8"/><path d="M12 17.5v-11"/>',
 'share': '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.59 13.51 6.83 3.98"/><path d="m15.41 6.51-6.82 3.98"/>',
 'grid': '<rect width="7" height="7" x="3" y="3" rx="1.5"/><rect width="7" height="7" x="14" y="3" rx="1.5"/><rect width="7" height="7" x="14" y="14" rx="1.5"/><rect width="7" height="7" x="3" y="14" rx="1.5"/>',
 'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
}
WA = '<svg class="wm" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#07151c"/><path fill="#25d366" d="M12 3.6a8.3 8.3 0 0 0-7.1 12.6L3.8 20.3l4.2-1.1A8.3 8.3 0 1 0 12 3.6zm0 1.6a6.7 6.7 0 1 1-3.5 12.5l-.3-.2-2.3.6.6-2.2-.2-.4A6.7 6.7 0 0 1 12 5.200zm-2.700 3.100c-.200 0-.500.100-.700.300-.300.300-.900.900-.900 2s.900 2.300 1 2.400c.100.200 1.700 2.700 4.200 3.700 2 .800 2.500.600 2.900.600.500 0 1.400-.600 1.600-1.100.200-.600.200-1.100.100-1.200-.100-.100-.200-.200-.500-.300l-1.500-.700c-.200-.100-.400-.100-.500.100l-.700.900c-.100.100-.300.200-.500.100-.700-.300-2.300-1-3.300-2.800-.200-.300 0-.400.100-.500l.500-.600c.100-.100.100-.300 0-.500l-.700-1.700c-.200-.500-.400-.500-.600-.500z"/></svg>'
ic = lambda n: f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'

# key, icon, label on the tile, a few words that show from tablets up
MAIN = [('what', 'bot', 'What Is Neural Bet?'), ('how', 'scale', 'How It Works'), ('team', 'people', 'The Founders'), ('app', 'phone', 'Inside The App'), ('track', 'pulse', 'Your Daily View'),
        ('money', 'wallet', 'Where Your Money Goes'), ('io', 'inout', 'Deposits And Withdrawals'), ('split', 'pie', 'The Profit Split'),
        ('results', 'chart', 'The Results'), ('nums', 'checks', 'The Numbers, Checked'), ('risk', 'umbrella', 'The Risks'), ('terms', 'file', 'The Terms'),
        ('legit', 'search', 'Is It Legit?'), ('start', 'flag', 'Get Started In 5 Steps'), ('sim', 'calc', 'Try The Simulator')]   # Quick Answers is in the bottom bar and under People Ask
BASE3 = [('b_what', 'ticket', 'Prediction Markets'), ('b_price', 'tag', 'Reading A Price'), ('b_fees', 'receipt', 'Exchange Fees')]
MORE = {'sim': 'What $100 or more could add up to.', 'ans': 'Short answers to what people ask.'}

def tile(i, k, icon, label, url, one, no=0, cur=False):
    n = f'<em class="tn" aria-hidden="true">{no}</em>' if no else ''
    return f'<li{f" data-s={k}" if no else ""} style="--i:{i}"><a href="{url}"{" aria-current=page" if cur else ""}>{n}<span class="ti">{ic(icon)}</span><b>{label}</b><small>{one}</small></a></li>'

def tiles(U, order, lines, cur=None):
    """The 15 tiles, then the three basics: (main list, basics list)."""
    one = {**lines, **MORE}
    a = ''.join(tile(i, k, icn, lb, U[k], one[k], order.index(k) + 1 if k in order else 0, cur == k) for i, (k, icn, lb) in enumerate(MAIN))
    b = ''.join(tile(i + 15, k, icn, lb, U[k], one[k], 0, cur == k) for i, (k, icn, lb) in enumerate(BASE3))
    return a, b

def act(go, wa):
    """Take Action: MTG on WhatsApp, with this page's own message, sharing, then the bright button. Never the group (MTG, 27 Dec 2026)."""
    return (f'<div class="acs"><a class="ac wa" href="{wa}" target="_blank" rel="noopener"><span class="fc"><img src="/parity/img/mtg-face-96.webp" width="38" height="38" alt="">{WA}</span><span>WhatsApp MTG</span></a>'
            f'<button type="button" class="ac" data-share>{ic("share")}<span>Share This Guide</span></button>'
            f'</div>{go}')

def go(url, text, extra=''): return f'<a class="pgo" href="{url}" {extra}><span>{text}</span>{ic("arrow")}</a>'

def panel(U, order, lines, mins, wa):
    a, b = tiles(U, order, lines)
    more = f'<a class="ac wide" href="{U["tut"]}">{ic("play")}<span>Watch: Deposit And Withdraw</span></a><a class="ac wide" href="/dashboard/">{ic("grid")}<span>MTG\u2019s Income Streams And Tools</span></a>'
    return (f'<div class="gp" id="pages"><h2 class="gl0">Neural Bet In {mins} Minutes</h2><ul class="tls" id="tiles">{a}</ul>'
            f'<h2 class="gl0">Take Action</h2>{act(go(U["what"], "Start At Page 1", "data-go data-sim=" + U["sim"]), wa)}'
            f'<h2 class="gl0">New To This? The Basics</h2><ul class="tls">{b}</ul>{more}</div>')

def menu(U, order, lines, mins, cur, wa):
    a, b = tiles(U, order, lines, cur)
    return (f'<dialog class="menu gp" id="menu" aria-label="Menu"><div class="mhd"><h2 class="gl0">Neural Bet In {mins} Minutes</h2><button type="button" class="mx" data-close aria-label="Close the menu">{ic("x")}</button></div>'
            f'<ul class="tls">{a}</ul><h2 class="gl0">Take Action</h2>{act(go(U["guide"], "Open The Dashboard"), wa)}<h2 class="gl0">The Basics</h2><ul class="tls">{b}</ul></dialog>')
