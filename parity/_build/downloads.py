"""The Parity downloads page: mtgtribe.com/parity/downloads/ (MTG, 21 Dec 2026).

MTG: "create and design a downloads page that will allow the downloading of all the videos and also the PDF presentation slides that I will
upload once they become available. I want my visitors, my clients, to be able to download these videos when they want to do so ... a separate
page ... Even myself, when I want to download some of the videos and post them on my socials, I want to be able to go to that page and easily
download any video and publish it wherever I want to, anytime." Asked which videos: "Parity videos only".

THE DESIGN (MTG, 23 Dec 2026: "I really like the dashboard you created for me for the other videos, and I want you to do the same thing for the
downloads page videos as well"): the video dashboard's own design. Its two sections, order, numbers, one line per video, pictures and styles come from
dash.py (SECTIONS, SHORT, CSS, NAV), so the two pages always match. Tapping a picture plays the video right there; under it one filled Download button
(full HD) and one outlined Smaller File button (720p, for slow or costly data). A third section holds the presentation slides (SLIDES below: empty today,
so it says Coming Soon), then where a download lands on an iPhone, an Android phone and a computer. What this visitor downloaded is ticked, in their own
browser only (localStorage parity-videos-downloaded).

WHICH CUT IS DOWNLOADED (DL below). A downloaded video leaves the page, so it must not say "tap any gold Join button on this page". Where a
video has a cut made for sharing (it ends on mtgtribe.com/parity: MTG's rule, 19 Dec 2026, "the address belongs only on the cuts for his socials"),
that cut is the download; otherwise the cut his page plays. Each video lists its candidates, best first; the first one whose files are in
parity/media/ is used, so dropping a share cut into parity/media/ under the name given here and rebuilding upgrades the page by itself.
"How Parity Finds The Gap" is not here: MTG took it off the website on 19 Dec 2026 (CLAUDE.md); do not add it unless he asks.

HOW A DOWNLOAD SAVES. The buttons point at https://media.mtgtribe.com/download/parity/media/<file>: the saving copy that
tools/media/r2media.py uploads with Content-Disposition: attachment (the site's own way since 4 Dec 2026), so a phone saves the file instead of
playing it. This build writes the list of those files to parity/_build/downloads.json, which r2media.py reads: after any change here run
`python3 tools/media/r2media.py sync` BEFORE the page goes live, or the buttons answer 404. Every address carries the file's fingerprint (?v=).

ADDING THE SLIDES. Put the PDF in parity/pdf/ (served by the website itself), add one line to SLIDES, run build.py. The Coming Soon card goes
away by itself. Sizes and lengths on the page are measured from the files at build time, never typed.

This page is MTG's own (like the video pages): the client copies do not get it. Built by build.py, never by hand. No em or en dashes.

The site's standards: the title tag is 60 characters or less and the description tag 160 or less (the long ones are the link preview's), the search
data is the last thing in the page, Where Did My Video Go? opens one answer at a time, Up and Down step aside from the gold Join button (build.UD_JS)."""
import json, os, struct

URL = 'https://mtgtribe.com/parity/downloads/'
OG = 'og-parity-downloads.jpg'

# per video, best first: hd is the 1080p file, sd the 720p file, share=True when the cut ends on mtgtribe.com/parity (made for sharing)
DL = {
 'explainer': [dict(hd='parity-arbitrage-explained-1080p.mp4', sd='parity-arbitrage-explained.mp4')],                    # Parity's own video
 # the remakes of 24 Dec 2026 (16:9): the share cut ends on mtgtribe.com/parity, the other one is the cut his page plays
 'predict': [dict(hd='what-is-a-prediction-market-explained-mtg-1080p.mp4', sd='what-is-a-prediction-market-explained-mtg.mp4', share=True),
             dict(hd='what-is-a-prediction-market-explained-1080p.mp4', sd='what-is-a-prediction-market-explained.mp4')],
 'arb': [dict(hd='how-does-arbitrage-work-mtg-1080p.mp4', sd='how-does-arbitrage-work-mtg.mp4', share=True),
         dict(hd='how-does-arbitrage-work-1080p.mp4', sd='how-does-arbitrage-work.mp4')],
 'diff': [dict(hd='is-parity-arbitrage-crypto-trading-explained-mtg-1080p.mp4', sd='is-parity-arbitrage-crypto-trading-explained-mtg.mp4', share=True),
          dict(hd='is-parity-arbitrage-crypto-trading-explained-1080p.mp4', sd='is-parity-arbitrage-crypto-trading-explained.mp4')],
 'luck': [dict(hd='is-parity-arbitrage-gambling-1080p.mp4', sd='is-parity-arbitrage-gambling.mp4')],                    # the page cut (no share version made)
 'game': [dict(hd='parity-everybody-sees-the-game-leo-9x16-1080p.mp4', sd='parity-everybody-sees-the-game-leo-9x16.mp4', share=True),
          dict(hd='parity-arbitrage-everybody-sees-the-game-9x16-1080p.mp4', sd='parity-arbitrage-everybody-sees-the-game-9x16.mp4')],
 'whynow': [dict(hd='parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-mtg-1080p.mp4', sd='parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-mtg.mp4', share=True),
             dict(hd='parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-1080p.mp4', sd='parity-arbitrage-why-now-founder-ceo-jd-osorio-explained.mp4')],
 'week': [dict(hd='how-to-start-parity-arbitrage-explained-mtg-1080p.mp4', sd='how-to-start-parity-arbitrage-explained-mtg.mp4', share=True),
             dict(hd='how-to-start-parity-arbitrage-explained-1080p.mp4', sd='how-to-start-parity-arbitrage-explained.mp4')],
 'timing': [dict(hd='when-does-parity-arbitrage-start-trading-mtg-1080p.mp4', sd='when-does-parity-arbitrage-start-trading-mtg.mp4', share=True),
             dict(hd='when-does-parity-arbitrage-start-trading-1080p.mp4', sd='when-does-parity-arbitrage-start-trading.mp4')],
 'lead': [dict(hd='how-to-build-a-parity-arbitrage-team-1080p.mp4', sd='how-to-build-a-parity-arbitrage-team.mp4')],    # his page's cut: it says "right here on this page"
 'invite': [dict(hd='how-to-invite-people-without-chasing-1080p.mp4', sd='how-to-invite-people-without-chasing.mp4')],
 'twofa': [dict(hd='parity-arbitrage-2fa-setup-tutorial-1080p.mp4', sd='parity-arbitrage-2fa-setup-tutorial.mp4', share=True)],     # his tutorials end on his address
 'deposit': [dict(hd='how-to-deposit-on-parity-arbitrage-from-binance-1080p.mp4', sd='how-to-deposit-on-parity-arbitrage-from-binance.mp4', share=True)],
 'proof': [dict(hd='parity-arbitrage-proof-of-payment-deposit-tutorial-1080p.mp4', sd='parity-arbitrage-proof-of-payment-deposit-tutorial.mp4', share=True)],
 'plan': [dict(hd='parity-arbitrage-compensation-plan-3-levels-explained-mtg-1080p.mp4', sd='parity-arbitrage-compensation-plan-3-levels-explained-mtg.mp4', share=True),
          dict(hd='parity-arbitrage-compensation-plan-3-levels-explained-1080p.mp4', sd='parity-arbitrage-compensation-plan-3-levels-explained.mp4')],
}

# the line under each section's big title on this page
LINE = {'explainers': 'Keep them to watch offline, send to a friend, or post on your socials.',
        'tutorials': "I talk you through every tap. Keep them on your phone while you do each step."}

# The presentation slides (MTG: "the PDF presentation slides that I will upload once they become available"). One dict per PDF in parity/pdf/:
#   dict(file='parity-arbitrage-presentation.pdf', title='Parity Arbitrage Presentation', line='One short line on what is inside.', pages=24)
# pages is optional. Empty list: the section shows the Coming Soon card.
SLIDES = []

DCSS = """
.vs.sd{--c:#a9cdb0}
.vh{grid-template-columns:minmax(0,1fr)}
.vf .th-b,.vr .th{font:inherit}
.vr button.th{width:100%;border:0;color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}
.vr button.th:focus-visible{outline:3px solid #fff;outline-offset:4px}
.vr button.th:active i{transform:translate(-50%,-50%) scale(.9)}
.vr button.th:hover i{transform:translate(-50%,-50%) scale(1.1)}
.vr.dr{padding:20px 8px 18px}
.dr:hover{background:none}
.vf,.vr{scroll-margin-top:96px}
.vf:target,.vr:target,.vr.dr:target{border-radius:18px;box-shadow:0 0 0 2px var(--c),0 0 0 10px color-mix(in srgb,var(--c) 10%,transparent)}
.shr{display:inline-flex;align-items:center;font-weight:700;color:var(--muted)}
.got .wst.w{display:inline-flex;color:#6fe6b8}
.got .th img{filter:none}
.da{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:10px;grid-column:2/-1;margin-top:14px}
.vf .da{margin-top:18px}
.db{display:flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:8px 10px;border-radius:17px;text-decoration:none;text-align:left;font-weight:800;font-size:1rem;line-height:1.15;letter-spacing:-.01em;-webkit-tap-highlight-color:transparent;transition:transform .25s var(--ease)}
.db .ic{flex:none;width:21px;height:21px;stroke-width:2.6}
.db small{display:block;margin-top:2px;font-weight:700;font-size:.78rem;line-height:1.2;letter-spacing:0;font-variant-numeric:tabular-nums}
.db.hd{color:#071821;background:linear-gradient(180deg,color-mix(in srgb,var(--c) 84%,#fff),var(--c));box-shadow:0 12px 22px -14px color-mix(in srgb,var(--c) 80%,transparent)}
.db.lo{color:#fff;box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 50%,transparent)}
.db.lo small{color:var(--soft)}
.db:hover{transform:translateY(-2px)}.db:active{transform:scale(.98)}
.db:focus-visible{outline:3px solid #fff;outline-offset:3px}
.dl-ok{grid-column:2/-1;display:flex;gap:9px;align-items:flex-start;margin:12px 0 0;font-size:.92rem;line-height:1.45;font-weight:600;color:#a5f0d2}
.vf .dl-ok{grid-column:1/-1}
.dl-ok[hidden]{display:none}
.dl-ok .ic{flex:none;width:18px;height:18px;margin-top:2px;stroke-width:3}
.cont.dn2{display:block;text-align:center}.cont.dn2[hidden]{display:none}
.slim{--c:#a9cdb0;display:flex;align-items:center;gap:12px;width:100%;margin:12px 0 0;padding:13px 16px;border-radius:20px;text-align:left;text-decoration:none;color:#fff;
 background:linear-gradient(180deg,#123140,#081a23);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 45%,transparent)}
.slim>.ic{flex:none;width:24px;height:24px;color:var(--c)}
.slim b{flex:1;min-width:0;font-size:1.02rem;line-height:1.2;letter-spacing:-.01em}
.slim i{font-style:normal;font-weight:800;font-size:.84rem;line-height:1.2;color:var(--c)}
.slim:focus-visible{outline:3px solid #fff;outline-offset:3px}
.soon{display:grid;justify-items:center;gap:8px;padding:22px 6px 20px;text-align:center}
.pdf{display:grid;place-items:center;width:64px;height:64px;border-radius:20px;color:var(--c);background:color-mix(in srgb,var(--c) 10%,transparent);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 45%,transparent)}
.pdf .ic{width:30px;height:30px}
.wv .soon h3{margin:8px 0 0;font-size:1.3rem;line-height:1.2}
.soon p{margin:0;max-width:30em;line-height:1.5;color:var(--soft);text-wrap:balance}
.vr.doc{grid-template-columns:64px minmax(0,1fr)}
.vr.doc .da{grid-template-columns:minmax(0,1.3fr) minmax(0,1fr)}
.wv .dl-h{margin:44px 0 0;max-width:none;text-align:center;font-size:1.5rem}
@media (max-width:599px){.vr .wst.w b{position:static;width:auto;height:auto;overflow:visible;clip-path:none}.got .shr{display:none}}
@media (max-width:359px){.db{gap:8px;padding:8px;font-size:.94rem}.vr.dr .da{grid-column:1/-1}}
@media (min-width:600px){.slim{margin-top:18px;padding:18px 24px}.vr.dr{padding:26px 8px 24px}.vr.dr .da,.vr.dr .dl-ok{grid-column:3}.vr.dr .no,.vr.dr .th{grid-row:1/3}.vr.dr .vr-t{align-self:end}.vr.doc .pdf{grid-row:1/3}.vr.doc .da,.vr.doc .dl-ok{grid-column:2}}
@media (prefers-reduced-motion:reduce){.db{transition:none}}
"""

JS = """(function(){var d=document,w=window,h=d.documentElement,K='parity-videos-downloaded',W={};try{W=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){}
var A=[].slice,items=A.call(d.querySelectorAll('[data-k][data-i]')),cont=d.getElementById('cont');
function save(){try{localStorage.setItem(K,JSON.stringify(W))}catch(e){}}
function paint(){var n=0;items.forEach(function(c){var s=!!W[c.getAttribute('data-k')];if(s)n++;c.classList.toggle('got',s)});
A.call(d.querySelectorAll('.pips i')).forEach(function(p){p.classList.toggle('on',!!W[p.getAttribute('data-p')])});
A.call(d.querySelectorAll('[data-sn]')).forEach(function(x){var ks=x.getAttribute('data-sn').split(','),c=ks.filter(function(k){return W[k]}).length;x.textContent=c?c+' of '+ks.length+' downloaded':x.getAttribute('data-t')});
cont.hidden=!n;d.getElementById('vn').textContent=n}
d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-dl]');if(!a)return;var c=a.closest('li'),o=c.querySelector('.dl-ok'),k=c.getAttribute('data-k');
o.hidden=false;o.querySelector('span').textContent='Your download has started. Look for it in your Downloads.';if(k&&!W[k]){W[k]=1;save();paint()}});
d.getElementById('vreset').addEventListener('click',function(){W={};save();paint();var m=d.getElementById('h-dl');m.setAttribute('tabindex','-1');m.focus({preventScroll:true})});
__NAV__
paint();spot()})();"""


def mp4_seconds(path):
    """The length of an MP4 from its own header (moov/mvhd), so the page never shows a typed length."""
    with open(path, 'rb') as f:
        end = os.path.getsize(path); pos = 0
        while pos < end:
            f.seek(pos); h = f.read(16)
            if len(h) < 8: break
            size, kind = struct.unpack('>I4s', h[:8]); hdr = 8
            if size == 1: size = struct.unpack('>Q', h[8:16])[0]; hdr = 16
            elif size == 0: size = end - pos
            if kind == b'moov':
                f.seek(pos + hdr); body = f.read(size - hdr); i = body.find(b'mvhd')
                ver = body[i + 4]
                if ver == 1: scale, dur = struct.unpack('>IQ', body[i + 24:i + 36])
                else: scale, dur = struct.unpack('>II', body[i + 16:i + 24])
                return dur / scale
            pos += size
    raise SystemExit('no length found in ' + path)


def mb(n):
    v = n / 2**20
    return f'{v:.1f} MB' if v < 10 else f'{round(v)} MB'


def pick(B, k):
    """The first candidate of DL[k] whose two files are in parity/media/."""
    for c in DL[k]:
        ps = [os.path.join(B.REPO, 'parity', 'media', c[q]) for q in ('hd', 'sd')]
        if all(os.path.isfile(p) for p in ps):
            s = round(mp4_seconds(ps[0]))
            return dict(c, hd_mb=mb(os.path.getsize(ps[0])), sd_mb=mb(os.path.getsize(ps[1])), sec=s, d=f'{s // 60}:{s % 60:02d}')
    raise SystemExit(f'downloads: no files in parity/media/ for the video {k}')


def write(B, W):
    """Writes parity/downloads/index.html and parity/_build/downloads.json; returns the page's sitemap <url> entry. B is build.py, W is watch.py."""
    import dash as D
    esc, ic, a, H = B.esc, B.ic, B.a, W.H
    assert sorted(DL) == sorted(W.SLUG), 'every video of the dashboard has its download, once'
    order = [k for s in D.SECTIONS for k in s['keys']]
    nh = lambda s: s.get('nh') or esc(s['name'])

    def link(f):
        """The saving copy's address, with the file's fingerprint. PARITY_LOCAL=1: the file in the repo."""
        if B.LOCAL: return '/parity/media/' + f
        return B.med(f).replace('https://media.mtgtribe.com/parity/media/', 'https://media.mtgtribe.com/download/parity/media/')

    cut, dv = {}, {}
    for k in order:
        v, c = B.VIDEOS[k], pick(B, k)
        if c['hd'] == v['hd']: c.update(d=v['d'], sec=v['sec'])              # the cut his page plays: the length his page shows
        cut[k] = c
        dv[k] = {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': v['o'], 's': B.med(v['file']), 'h': B.med(v['hd']),
                 'p': a(B.poster(v)) if v['o'] == 'v' else a(H['cover_img'](k)[1]), **H['lite_of'](v)}
    ok = f'<p class="dl-ok" role="status" hidden>{ic("check")}<span></span></p>'
    secs = []
    for si, s in enumerate(D.SECTIONS):
        items = []
        for i, k in enumerate(s['keys']):
            v, c = B.VIDEOS[k], cut[k]; title = W.CARD[k][0]; n = i + 1; tut = s['c'] == 'tu'
            what = f'{s["unit"]} {n}: {title} ({v["d"]})'
            step = f'<span class="stp">Step {n}<span class="sr">: </span></span>' if tut else ''
            meta = (f'<div class="vm"><span class="du">{ic("pf")}{c["d"]}</span>' + ('<span class="shr">Ready To Share</span>' if c.get('share') else '')
                    + f'<span class="wst w">{ic("check")}<b>Downloaded</b></span></div>')
            acts = (f'<div class="da"><a class="db hd" href="{link(c["hd"])}" download="{c["hd"]}" data-dl aria-label="{esc("Download " + title + ", full HD, " + c["hd_mb"])}">'
                    f'{ic("download")}<span>Download<small>Full HD, {c["hd_mb"]}</small></span></a>'
                    f'<a class="db lo" href="{link(c["sd"])}" download="{c["sd"]}" data-dl aria-label="{esc("Download a smaller file of " + title + ", " + c["sd_mb"])}">'
                    f'<span>Smaller File<small>{c["sd_mb"]}</small></span></a></div>' + ok)
            if i == 0:                    # the first video of a section in the big laptop, like the dashboard
                im = H['cover_img'](k, '(max-width:760px) 92vw, 652px', si == 0, f'{title}: the video cover')[0]
                if v['o'] == 'v':
                    btn = f'<button type="button" class="vplay pulse" data-play="{k}" aria-label="{esc("Watch " + what)}"><span class="pbtn">{ic("pf")}</span></button>'
                else:
                    btn = (f'<button type="button" class="vplay pulse" data-code="{k}" data-src="{B.med(v["file"])}" data-src-hd="{B.med(v["hd"])}"{B.lite_attr(v["file"])} '
                           f'aria-label="{esc("Watch " + what)}"><span class="pbtn">{ic("pf")}</span></button>')
                items.append(f'<li class="vf" id="dl-{W.SLUG[k]}" data-k="{k}" data-i="{n}"><div class="pl pl-h"><div class="pl-dev">{B.bar(v["bar"], v["d"])}<div class="pl-scr">{im}{btn}</div></div>'
                             f'<i class="pl-deck" aria-hidden="true"><i></i></i></div><div class="vf-t"><span class="no" aria-hidden="true">{n}</span><h3>{step}{esc(title)}</h3>'
                             f'<p class="vf-l">{esc(D.short(B, k))}</p>{meta}</div>{acts}</li>')
            else:
                items.append(f'<li class="vr dr" id="dl-{W.SLUG[k]}" data-k="{k}" data-i="{n}"><span class="no" aria-hidden="true">{n}</span>'
                             f'<button type="button" class="th" data-play="{k}" aria-label="{esc("Watch " + what)}"><img src="{a("/parity/img/" + W.THUMBS[k])}" width="400" height="225" loading="lazy" decoding="async" alt=""><i>{ic("pf")}</i></button>'
                             f'<div class="vr-t"><h3>{step}{esc(title)}</h3><span class="vr-l">{esc(D.short(B, k))}</span>{meta}</div>{acts}</li>')
        secs.append(f'<section class="vs {s["c"]}" id="{s["id"]}" aria-labelledby="h-{s["id"]}"><div class="vsh"><p class="cnt">{ic("download")}{len(s["keys"])} videos</p>'
                    f'<h2 id="h-{s["id"]}">{nh(s)}</h2><p class="sl">{esc(LINE[s["id"]])}</p></div><ol class="vl">' + ''.join(items) + '</ol></section>')

    # the presentation slides: the PDFs in parity/pdf/ (SLIDES), or Coming Soon
    docs = []
    for s in SLIDES:
        p = os.path.join(B.REPO, 'parity', 'pdf', s['file'])
        if not os.path.isfile(p): raise SystemExit('downloads: parity/pdf/' + s['file'] + ' is missing')
        size = mb(os.path.getsize(p)); href = a('/parity/pdf/' + s['file']); pg = f'{s["pages"]} pages, ' if s.get('pages') else ''
        docs.append(f'<li class="vr dr doc"><span class="pdf" aria-hidden="true">{ic("file")}</span><div class="vr-t"><h3>{esc(s["title"])}</h3><span class="vr-l">{esc(s["line"])}</span></div>'
                    f'<div class="da"><a class="db hd" href="{href}" download="{s["file"]}" data-dl aria-label="{esc("Download the PDF: " + s["title"] + ", " + size)}">{ic("download")}<span>Download<small>PDF, {pg}{size}</small></span></a>'
                    f'<a class="db lo" href="{href}" target="_blank" rel="noopener"><span>Open It First{H["NT"]}</span></a></div>{ok}</li>')
    sn = f'{len(docs)} PDF' + ('s' if len(docs) != 1 else '')
    slides = (f'<section class="vs sd" id="slides" aria-labelledby="h-slides"><div class="vsh"><p class="cnt">{ic("file")}{sn if docs else "Coming Soon"}</p>'
              f'<h2 id="h-slides">Presentation Slides</h2>'
              + (f'<p class="sl">The presentation as a PDF, to keep on your phone and walk someone through.</p></div><ol class="vl">' + ''.join(docs) + '</ol>' if docs else
                 f'</div><div class="soon"><span class="pdf" aria-hidden="true">{ic("file")}</span><h3>The Slides Are On Their Way</h3>'
                 '<p>They will be right here as a PDF as soon as they are ready: to read offline, print or share.</p></div>') + '</section>')

    def door(s):
        ks = s['keys']; t = f'{len(ks)} videos'; l, m, r = s['fan']
        return (f'<a class="door {s["c"]}" href="#{s["id"]}"><span class="fan" aria-hidden="true">'
                + ''.join(f'<img src="{a("/parity/img/" + W.FANS[k])}" width="171" height="304" decoding="async" alt="">' for k in (l, r, m)) + '</span>'
                f'<b>{nh(s)}</b><span class="dm">{esc(s["door"])}</span>'
                f'<span class="pips" aria-hidden="true">' + ''.join(f'<i data-p="{k}"></i>' for k in ks) + f'</span><span class="dn" data-sn="{",".join(ks)}" data-t="{t}">{t}</span><span class="go">See All {len(ks)}{ic("arrow")}</span></a>')
    n = len(order)
    hero = ('<section class="vh" id="top" aria-labelledby="h-dl"><h1 id="h-dl">Download The Parity Videos</h1>'
            '<p class="wl">Keep them for yourself, or send one to a friend who keeps asking you about Parity. Tap Download to save a video, or tap its picture to watch it first.</p>'
            f'<div class="cont dn2" id="cont" hidden><p><span><b id="vn">0</b> of {n} videos downloaded</span><button type="button" class="vreset" id="vreset">Start over</button></p></div>'
            '<nav class="doors" aria-label="Sections">' + ''.join(door(s) for s in D.SECTIONS) + '</nav>'
            f'<a class="slim" href="#slides">{ic("file")}<b>Presentation Slides</b><i>{sn if docs else "Coming Soon"}</i></a></section>')
    help_ = ('<section id="help" aria-labelledby="h-help"><h2 class="dl-h" id="h-help">Where Did My Video Go?</h2><div class="faq">'
             + ''.join(f'<details class="qa" name="dlhelp"><summary><span>{esc(q)}</span>{ic("chev")}</summary><p>{t}</p></details>' for q, t in [
                 ('On An iPhone Or iPad', 'Safari asks "Do you want to download?": tap <b>Download</b>. The video saves to the <b>Files</b> app, in <b>Downloads</b>. '
                  'To put it with your photos, open it there, tap the Share button, then <b>Save Video</b>.'),
                 ('On An Android Phone', 'The video saves to your <b>Downloads</b> folder. Open your <b>Files</b> or <b>Gallery</b> app and look under Downloads.'),
                 ('On A Computer', 'The video saves to your <b>Downloads</b> folder, unless your browser asks you where to put it.'),
                 ('The Video Plays Instead Of Saving', 'Press and hold the <b>Download</b> button (on a computer, right-click it), then choose <b>Download Linked File</b> or <b>Save Link As</b>.'),
                 ('Slow Or Costly Data?', 'Tap <b>Smaller File</b>, next to Download. It is the same video in a lighter file, and it still looks sharp on a phone.'),
                 ('Can I Share These Videos?', 'Yes, please do. The ones marked <b>Ready To Share</b> end with the address mtgtribe.com/parity, so people know where to go next. '
                  'Share them exactly as they are: no cutting, no editing, and no income promises added. Nothing about Parity is guaranteed.'),
             ]) + '</div></section>')
    links = (f'<div class="vlinks"><a class="back" href="/parity/videos/">{ic("play")}Watch the videos on the video dashboard</a>'
             f'<a class="back" href="/parity/">{ic("home")}Back to the full Parity Arbitrage page</a></div>')
    e, t = D.SECTIONS
    dock = (f'<nav class="dock" aria-label="Quick links"><a href="/parity/">{ic("home")}<span>Parity</span></a>'
            f'<a href="#{e["id"]}" data-k="{e["id"]}">{ic("download")}<span>{e["tab"]}</span></a>'
            f'<a class="go" {H["R"]} aria-label="Join Parity: opens Parity\'s sign-up page in a new tab"><span class="disc">{ic("userplus")}</span><span>Join</span></a>'
            f'<a href="#{t["id"]}" data-k="{t["id"]}">{D.PHONE}<span>{t["tab"]}</span></a>'
            f'<a href="/parity/videos/">{ic("play")}<span>Watch</span></a></nav>')

    title = 'Download Parity Arbitrage Videos: Every Tutorial And Explainer To Save And Share'
    desc = (f'Download all {n} Parity Arbitrage videos in full HD: how Parity works, what a prediction market is, why it is not crypto trading, the founder and CEO, '
            'how to start, when your deposit starts trading, turning on 2FA, a real $1,000 deposit from Binance, your proof of payment and the compensation plan. One tap saves a video to your phone. '
            'Presentation slides (PDF) coming soon.')
    st = 'Download Parity Arbitrage Videos: Tutorials And Explainers'
    sd = (f'Download all {n} Parity Arbitrage videos in full HD: tutorials and explainers to save, watch offline and share. One tap saves a video to your phone.')
    ld = [{'@type': 'CollectionPage', '@id': URL + '#webpage', 'url': URL, 'name': title, 'description': desc, 'inLanguage': 'en', 'isPartOf': {'@id': B.SITE + '/#website'},
           'about': {'@id': B.URL + '#parity'}, 'breadcrumb': {'@id': URL + '#breadcrumb'}, 'dateModified': B.MODIFIED,
           'mainEntity': {'@type': 'ItemList', 'numberOfItems': n, 'itemListElement': [
               {'@type': 'ListItem', 'position': i + 1, 'url': URL + '#dl-' + W.SLUG[k], 'name': 'Download: ' + W.CARD[k][0]} for i, k in enumerate(order)]}},
          {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': B.SITE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Parity Arbitrage', 'item': B.URL},
              {'@type': 'ListItem', 'position': 3, 'name': 'Downloads', 'item': URL}]},
          {'@type': 'WebSite', '@id': B.SITE + '/#website', 'url': B.SITE + '/', 'name': 'MTG TRIBE'}, H['tribe'], H['parity']]
    doc = (H['head'](st, sd, URL, OG, 'Download the Parity Arbitrage videos: every tutorial and explainer, one tap to save', ogt=title, ogd=desc)
           .replace('</head>', '<style>' + D.squeeze(B, D.BASE + D.CSS + DCSS) + '</style>\n</head>', 1)
           .replace('<main id="main" class="wv">', '<div class="sky" aria-hidden="true"><canvas></canvas></div>\n<main id="main" class="wv vb mtgp">', 1)
           + hero + secs[0] + secs[1] + slides + help_ + H['join'] + links + H['foot'] + dock + H['sheet']
           + f'\n<script>window.MTGV={json.dumps(dv, separators=(",", ":"))};{B.SLOW_JS}</script>\n<script src="{a("/assets/tribe/mtg-player.js")}" defer></script>'
           + f'\n<script>{JS.replace("__NAV__", D.NAV)}{B.UD_JS}</script>\n<script>{B.minjs(open(os.path.join(B.HERE, "sky.js")).read())}</script>'
           + f'\n<script src="{a("/assets/video-return.js")}" defer></script>' + H['tail'](ld) + '\n</body>\n</html>\n')
    bad = [c for c in ('\u2014', '\u2013') if c in doc]
    if bad: raise SystemExit('em or en dash on the downloads page')
    d = os.path.join(B.REPO, 'parity', 'downloads'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(doc)
    # the saving copies r2media.py uploads to download/parity/media/ (Content-Disposition: attachment)
    files = {f for c in cut.values() for f in (c['hd'], c['sd'])}
    open(os.path.join(B.HERE, 'downloads.json'), 'w').write(json.dumps(sorted(files), indent=1) + '\n')
    return (f'<url><loc>{URL}</loc><lastmod>{B.MODIFIED}</lastmod><image:image><image:loc>{B.SITE}/parity/img/{OG}</image:loc>'
            f'<image:title>Download the Parity Arbitrage videos</image:title></image:image></url>')
