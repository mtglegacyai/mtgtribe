"""The Parity downloads page: mtgtribe.com/parity/downloads/ (MTG, 21 Dec 2026).

MTG: "create and design a downloads page that will allow the downloading of all the videos and also the PDF presentation slides that I will
upload once they become available. I want my visitors, my clients, to be able to download these videos when they want to do so ... a separate
page ... Even myself, when I want to download some of the videos and post them on my socials, I want to be able to go to that page and easily
download any video and publish it wherever I want to, anytime." Asked which videos: "Parity videos only".

So: one page, one column (the Parity site's layout on every screen), the same ten videos and the same three groups as the video dashboard
(watch.py GROUPS and CARD), each with ONE gold Download Video button (full HD), a quiet Smaller File link (720p, for slow or costly data) and
Watch It First (its own page). Then the presentation slides (SLIDES below: empty today, so the section says Coming Soon), then where a download
lands on an iPhone, an Android phone and a computer.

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

The audit of the same day applies here too: the gold Download button is the site's one gold button (parity.css .cta, with the file's size on
it), the title tag is 60 characters or less and the description tag 160 or less (the long ones are the link preview's), the search data is the
last thing in the page, Where Did My Video Go? opens one answer at a time, and Up and Down step aside from the gold buttons (build.UD_JS)."""
import html, json, os, struct

URL = 'https://mtgtribe.com/parity/downloads/'
OG = 'og-parity-downloads.jpg'

# per video, best first: hd is the 1080p file, sd the 720p file, share=True when the cut ends on mtgtribe.com/parity (made for sharing)
DL = {
 'explainer': [dict(hd='parity-arbitrage-explained-1080p.mp4', sd='parity-arbitrage-explained.mp4')],                    # Parity's own video
 'predict': [dict(hd='parity-what-is-a-prediction-market-mtg-9x16.mp4', sd='parity-what-is-a-prediction-market-mtg-9x16-720p.mp4', share=True),
             dict(hd='what-is-a-prediction-market-parity-arbitrage-9x16-1080p.mp4', sd='what-is-a-prediction-market-parity-arbitrage-9x16.mp4')],
 # episodes 5 and 6: their share cuts (his address) are kept privately on R2 (prenet-media/parity-explainers/), not in parity/media/ yet.
 # Until they are added under these names, the page cut is downloaded.
 'diff': [dict(hd='is-parity-arbitrage-crypto-trading-mtg-9x16-1080p.mp4', sd='is-parity-arbitrage-crypto-trading-mtg-9x16.mp4', share=True),
          dict(hd='is-parity-arbitrage-crypto-trading-9x16-1080p.mp4', sd='is-parity-arbitrage-crypto-trading-9x16.mp4')],
 'game': [dict(hd='parity-everybody-sees-the-game-leo-9x16-1080p.mp4', sd='parity-everybody-sees-the-game-leo-9x16.mp4', share=True),
          dict(hd='parity-arbitrage-everybody-sees-the-game-9x16-1080p.mp4', sd='parity-arbitrage-everybody-sees-the-game-9x16.mp4')],
 'whynow': [dict(hd='parity-arbitrage-why-now-founder-ceo-jd-osorio-9x16-1080p.mp4', sd='parity-arbitrage-why-now-founder-ceo-jd-osorio-9x16.mp4')],   # one cut only
 'week': [dict(hd='how-to-start-parity-arbitrage-first-week-mtg-9x16-1080p.mp4', sd='how-to-start-parity-arbitrage-first-week-mtg-9x16.mp4', share=True),
          dict(hd='how-to-start-parity-arbitrage-first-week-9x16-1080p.mp4', sd='how-to-start-parity-arbitrage-first-week-9x16.mp4')],
 'twofa': [dict(hd='parity-arbitrage-2fa-setup-tutorial-1080p.mp4', sd='parity-arbitrage-2fa-setup-tutorial.mp4', share=True)],     # his tutorials end on his address
 'deposit': [dict(hd='how-to-deposit-on-parity-arbitrage-from-binance-1080p.mp4', sd='how-to-deposit-on-parity-arbitrage-from-binance.mp4', share=True)],
 'proof': [dict(hd='parity-arbitrage-proof-of-payment-deposit-tutorial-1080p.mp4', sd='parity-arbitrage-proof-of-payment-deposit-tutorial.mp4', share=True)],
 'plan': [dict(hd='parity-arbitrage-compensation-plan-mtg-9x16.mp4', sd='parity-arbitrage-compensation-plan-mtg-9x16-720p.mp4', share=True),
          dict(hd='parity-arbitrage-compensation-plan-explained-9x16-1080p.mp4', sd='parity-arbitrage-compensation-plan-explained-9x16.mp4')],
}

# The presentation slides (MTG: "the PDF presentation slides that I will upload once they become available"). One dict per PDF in parity/pdf/:
#   dict(file='parity-arbitrage-presentation.pdf', title='Parity Arbitrage Presentation', line='One short line on what is inside.', pages=24)
# pages is optional. Empty list: the section shows the Coming Soon card.
SLIDES = []

DCSS = """
.dl-how{display:grid;gap:10px;margin:18px 0 0;padding:14px;list-style:none;border-radius:18px;background:rgba(3,12,18,.45);box-shadow:inset 0 0 0 1px var(--line);counter-reset:s}
.dl-how li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:center;font-size:.95rem;line-height:1.4;color:var(--soft);counter-increment:s}
.dl-how li:before{content:counter(s);display:grid;place-items:center;width:30px;height:30px;border-radius:50%;font:800 .82rem/1 var(--mono);color:#1d1400;background:linear-gradient(180deg,#f6d48c,var(--gold))}
.dl-how b{color:#fff}
.dl-card{position:relative;display:flex;flex-direction:column;padding:12px 12px 16px;border-radius:22px;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px var(--line);scroll-margin-top:84px}
.dl-card:target{box-shadow:inset 0 0 0 2px rgba(233,189,102,.85),0 0 34px rgba(233,189,102,.14)}
.dl-cov{position:relative;display:block;border-radius:14px;overflow:hidden;background:#04101a}
.dl-cov img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.dl-cov:focus-visible{outline:3px solid #fff;outline-offset:3px}
.wv .dl-card h3{margin:8px 0 0;font-size:1.13rem;line-height:1.28;letter-spacing:-.01em}
.dl-meta{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 0;padding:0;list-style:none}
.dl-meta li{padding:6px 10px;border-radius:99px;font:700 .68rem/1.2 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--soft);background:rgba(255,255,255,.05);box-shadow:inset 0 0 0 1px var(--line)}
.dl-meta li.sh{color:#ffe3a3;box-shadow:inset 0 0 0 1px rgba(233,189,102,.55)}
.dl-card .cta{align-self:center;margin-top:14px;text-decoration:none}
.dl-card .cta .ic{width:20px;height:20px;flex:none}
.dl-card .cta small{flex:none;white-space:nowrap;font:800 .74rem/1 var(--mono);letter-spacing:.02em;text-transform:none;padding:5px 8px;border-radius:99px;background:rgba(29,20,0,.14)}
.dl-alt{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:4px 14px;margin-top:8px}
.dl-sm{display:inline-flex;align-items:center;gap:7px;min-height:44px;font-size:.86rem;font-weight:700;color:var(--soft);text-decoration:underline;text-decoration-color:rgba(124,197,212,.6);text-underline-offset:4px}
.dl-sm:hover{color:#fff}
.dl-sm .ic{width:15px;height:15px;color:var(--teal)}
.dl-sm:focus-visible{outline:3px solid #fff;outline-offset:3px;border-radius:6px}
.dl-ok{display:flex;gap:9px;align-items:flex-start;margin:10px 0 0;padding:11px 12px;border-radius:14px;font-size:.9rem;line-height:1.45;color:#eaffd0;background:rgba(201,255,77,.08);box-shadow:inset 0 0 0 1px rgba(201,255,77,.4)}
.dl-ok[hidden]{display:none}
.dl-ok .ic{flex:none;width:18px;height:18px;margin-top:2px;color:#c9ff4d}
.dl-empty{display:grid;justify-items:center;gap:8px;margin:16px 0 0;padding:28px 18px;border-radius:22px;text-align:center;background:rgba(255,255,255,.03);box-shadow:inset 0 0 0 1.5px rgba(124,197,212,.35)}
.dl-empty .dl-pdf{display:grid;place-items:center;width:64px;height:64px;border-radius:20px;background:rgba(124,197,212,.1);box-shadow:inset 0 0 0 1px rgba(124,197,212,.45)}
.dl-empty .dl-pdf .ic{width:30px;height:30px;color:var(--teal)}
.dl-soon{margin:4px 0 0;padding:6px 12px;border-radius:99px;font:800 .66rem/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:#1d1400;background:linear-gradient(180deg,#f6d48c,var(--gold))}
.wv .dl-empty h3{margin:4px 0 0;font-size:1.13rem;line-height:1.28}
.dl-empty p.dl-t{margin:0;max-width:30em;font-size:.94rem;line-height:1.5;color:var(--soft)}
.dl-doc{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:center}
.dl-doc .dl-pdf{display:grid;place-items:center;width:52px;height:52px;border-radius:16px;background:rgba(124,197,212,.1);box-shadow:inset 0 0 0 1px rgba(124,197,212,.45)}
.dl-doc .dl-pdf .ic{width:24px;height:24px;color:var(--teal)}
.wv .dl-doc h3{margin:0}
.dl-doc p{margin:4px 0 0;font-size:.9rem;line-height:1.45;color:var(--soft)}
.wv>h2.dl-h{margin-top:34px}
.dl-links{display:grid;gap:2px;margin-top:8px}
.dl-links .back{margin-top:10px}
@media (min-width:760px){.dl-card{padding:16px 16px 20px}.dl-how{padding:16px 18px}}
"""

JS = ("(function(){var d=document;"
      "var tabs=[].slice.call(d.querySelectorAll('.vd-tabs button'));tabs.forEach(function(t){t.addEventListener('click',function(){var f=t.getAttribute('data-f');"
      "tabs.forEach(function(x){x.setAttribute('aria-pressed',x===t?'true':'false')});[].forEach.call(d.querySelectorAll('.vd-grp'),function(g){g.hidden=f!=='all'&&g.getAttribute('data-g')!==f})})});"
      "d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-dl]');if(!a)return;var c=a.closest('.dl-card'),o=c&&c.querySelector('.dl-ok');"
      "if(o){o.hidden=false;o.querySelector('span').textContent='Your download has started: '+a.getAttribute('data-dl')+'. Look for it in your Downloads.'}});"
      "try{var g=location.hash&&d.querySelector(location.hash),s=g&&g.closest('.vd-grp');if(s)s.hidden=false}catch(e){}})();")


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
    esc, ic, a = B.esc, B.ic, B.a
    assert sorted(DL) == sorted(W.SLUG), 'every video of the dashboard has its download, once'
    css = open(os.path.join(B.HERE, 'parity.css')).read() + B.SKY_CSS + W.WCSS + DCSS
    css = B.re.sub(r'/\*.*?\*/', '', css, flags=B.re.S); css = B.re.sub(r'\s*\n\s*', '', css)
    R = f'href="{B.REF}" target="_blank" rel="sponsored noopener"'
    L = f'href="{B.LOGIN}" target="_blank" rel="noopener"'
    NT = '<span class="sr"> (opens in a new tab)</span>'

    def link(f):
        """The saving copy's address, with the file's fingerprint. PARITY_LOCAL=1: the file in the repo."""
        if B.LOCAL: return '/parity/media/' + f
        return B.med(f).replace('https://media.mtgtribe.com/parity/media/', 'https://media.mtgtribe.com/download/parity/media/')

    def cover(k, title, eager):
        v = B.VIDEOS[k]
        pat = v['cover'] if k == 'game' else B.COVER if k == 'explainer' else '/parity/img/' + W.ART[k]['cover'] + '-{}.webp'
        s = [pat.format(w) for w in (640, 768, 960, 1280)]
        return (f'<img src="{a(s[0])}" srcset="{a(s[0])} 640w, {a(s[1])} 768w, {a(s[2])} 960w, {a(s[3])} 1280w" sizes="(max-width:760px) 92vw, 690px" width="1280" height="720" '
                f'loading="{"eager" if eager else "lazy"}" decoding="async" alt="{esc(title + ": the video cover")}">')

    files, n, secs, groups, items = [], 0, 0, [], []
    for gi, (gk, gid, gname, gline, keys) in enumerate(W.GROUPS):
        cards = []
        for k in keys:
            v, c = B.VIDEOS[k], pick(B, k); title, line, tag = W.CARD[k]
            if c['hd'] == v['hd']: c.update(d=v['d'], sec=v['sec'])          # the cut his page plays: the length his page shows
            n += 1; secs += c['sec']; files += [c['hd'], c['sd']]
            slug = W.SLUG[k]; items.append((title, slug))
            meta = [('Wide 16:9' if v['o'] == 'h' else 'Vertical 9:16'), 'Full HD 1080p', 'MP4']
            cards.append(
                f'<li class="dl-card" id="dl-{slug}"><a class="dl-cov" href="/parity/videos/{slug}/" aria-label="{esc("Watch it first: " + title)}">{cover(k, title, n <= 2)}</a>'
                f'<p class="vd-tag"><span class="vd-no">{n}</span>{esc(tag)}<span class="vd-d">{c["d"]}</span></p>'
                f'<h3>{esc(title)}</h3><p class="vd-l">{esc(line)}</p>'
                f'<ul class="dl-meta" aria-label="About this file">' + ''.join(f'<li>{m}</li>' for m in meta)
                + ('<li class="sh">Ready To Share</li>' if c.get('share') else '') + '</ul>'
                f'<a class="cta" href="{link(c["hd"])}" download="{c["hd"]}" data-dl="{esc(title)}" '
                f'aria-label="{esc("Download the video: " + title + ", full HD, " + c["hd_mb"])}">{ic("download")}Download Video<small>{c["hd_mb"]}</small></a>'
                f'<div class="dl-alt"><a class="dl-sm" href="{link(c["sd"])}" download="{c["sd"]}" data-dl="{esc(title)}" '
                f'aria-label="{esc("Download a smaller file of " + title + ", " + c["sd_mb"])}">{ic("download")}Smaller File ({c["sd_mb"]})</a>'
                f'<a class="vd-more" href="/parity/videos/{slug}/">Watch It First{ic("arrow")}</a></div>'
                f'<p class="dl-ok" role="status" hidden>{ic("check")}<span></span></p></li>')
        groups.append(f'<section class="vd-grp" data-g="{gk}" id="{gid}" aria-labelledby="h-{gid}"><div class="vd-gh"><span class="n" aria-hidden="true">0{gi + 1}</span>'
                      f'<div><h2 id="h-{gid}">{esc(gname)}</h2><p>{esc(gline)}</p></div></div><ol class="vd-grid">' + ''.join(cards) + '</ol></section>')

    # the presentation slides: the PDFs in parity/pdf/ (SLIDES), or the Coming Soon card
    docs = []
    for s in SLIDES:
        p = os.path.join(B.REPO, 'parity', 'pdf', s['file'])
        if not os.path.isfile(p): raise SystemExit('downloads: parity/pdf/' + s['file'] + ' is missing')
        size = mb(os.path.getsize(p)); href = a('/parity/pdf/' + s['file'])
        meta = ['PDF'] + ([f'{s["pages"]} Pages'] if s.get('pages') else [])
        docs.append(f'<li class="dl-card"><div class="dl-doc"><span class="dl-pdf" aria-hidden="true">{ic("file")}</span><div><h3>{esc(s["title"])}</h3><p>{esc(s["line"])}</p></div></div>'
                    f'<ul class="dl-meta" aria-label="About this file">' + ''.join(f'<li>{m}</li>' for m in meta) + '</ul>'
                    f'<a class="cta" href="{href}" download="{s["file"]}" data-dl="{esc(s["title"])}" aria-label="{esc("Download the PDF: " + s["title"] + ", " + size)}">'
                    f'{ic("download")}Download PDF<small>{size}</small></a>'
                    f'<div class="dl-alt"><a class="vd-more" href="{href}" target="_blank" rel="noopener">Open It First{NT}{ic("arrow")}</a></div>'
                    f'<p class="dl-ok" role="status" hidden>{ic("check")}<span></span></p></li>')
    slides_body = ('<ol class="vd-grid">' + ''.join(docs) + '</ol>') if docs else (
        f'<div class="dl-empty"><span class="dl-pdf" aria-hidden="true">{ic("file")}</span><p class="dl-soon">Coming Soon</p><h3>The Slides Are On Their Way</h3>'
        '<p class="dl-t">The Parity presentation slides will be right here as a PDF as soon as they are ready: to read offline, print or share. Check back soon.</p></div>')
    gn = len(W.GROUPS) + 1
    slides = (f'<section class="vd-grp" data-g="slides" id="slides" aria-labelledby="h-slides"><div class="vd-gh"><span class="n" aria-hidden="true">0{gn}</span>'
              f'<div><h2 id="h-slides">Presentation Slides (PDF)</h2><p>The presentation, to keep on your phone and walk someone through.</p></div></div>{slides_body}</section>')

    tabs = (f'<nav class="vd-tabs" aria-label="Show the downloads"><button type="button" data-f="all" aria-pressed="true">All <i>{n + len(docs)}</i></button>'
            + ''.join(f'<button type="button" data-f="{gk}" aria-pressed="false">{esc(gname)} <i>{len(keys)}</i></button>' for gk, gid, gname, gline, keys in W.GROUPS)
            + f'<button type="button" data-f="slides" aria-pressed="false">Slides (PDF) <i>{len(docs) if docs else "Soon"}</i></button></nav>')
    hero = (f'<section class="vd-hero" aria-labelledby="h-dl"><p class="eb"><span>&#8595;</span>Downloads</p>'
            f'<h1 id="h-dl">Download The Parity Videos</h1>'
            f'<p class="wl">Every Parity video, ready to save to your phone or computer. Keep one to watch offline, send it to a friend, or post it on your socials.</p>'
            f'<ul class="vd-stats"><li><b>{n}</b><span>Videos</span></li><li><b>{round(secs / 60)}</b><span>Minutes In All</span></li><li><b>1</b><span>Tap To Save</span></li></ul>'
            f'<ol class="dl-how" aria-label="How to download"><li><span>Pick a video below.</span></li><li><span>Tap the gold <b>Download Video</b> button.</span></li>'
            f'<li><span>Find it in your <b>Downloads</b>, ready to share.</span></li></ol></section>')
    help_ = ('<h2 class="dl-h" id="help">Where Did My Video Go?</h2><div class="faq">'
             + ''.join(f'<details class="qa" name="dlhelp"><summary><span>{esc(q)}</span>{ic("chev")}</summary><p>{t}</p></details>' for q, t in [
                 ('On An iPhone Or iPad', 'Safari asks "Do you want to download?": tap <b>Download</b>. The video saves to the <b>Files</b> app, in <b>Downloads</b>. '
                  'To put it with your photos, open it there, tap the Share button, then <b>Save Video</b>.'),
                 ('On An Android Phone', 'The video saves to your <b>Downloads</b> folder. Open your <b>Files</b> or <b>Gallery</b> app and look under Downloads.'),
                 ('On A Computer', 'The video saves to your <b>Downloads</b> folder, unless your browser asks you where to put it.'),
                 ('The Video Plays Instead Of Saving', 'Press and hold the gold button (on a computer, right-click it), then choose <b>Download Linked File</b> or <b>Save Link As</b>.'),
                 ('Slow Or Costly Data?', 'Tap <b>Smaller File</b> under the gold button. It is the same video in a lighter file, and it still looks sharp on a phone.'),
                 ('Can I Share These Videos?', 'Yes, please do. Share them exactly as they are: no cutting, no editing, and no income promises added. Nothing about Parity is guaranteed.'),
             ]) + '</div>')
    join = (f'<div class="end"><span class="endmk">{B.mark("mk")}</span><h2>Ready When You Are.</h2>'
            f'<p>Parity Arbitrage joins by personal invitation. The minimum to start is {B.MIN} today and is expected to rise to {B.RISE}.</p>'
            f'<a class="cta" {R}>Join Parity Now{NT} {ic("arrow", "go")}</a>'
            f'<p class="meta"><span class="min">{ic("wallet")}Minimum To Start: <b>{B.MIN}</b></span><span>{ic("lock")}2FA Protected</span></p>'
            f'<p class="mem">Already a member? <a {L}>{ic("login")}Log In To Parity{NT}</a></p></div>')
    foot = (f'</main>\n<footer class="foot"><p>MTG\'s own pages as an independent Parity member, not Parity\'s official website (parity.club). Invited by someone else? '
            f'Please use their link. Trading and arbitrage involve risk, including loss of capital, and returns are not guaranteed. '
            f'<a href="{B.PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p><p class="mtg">MTG 👑 | Your Digital Architect</p></footer>\n')

    title = 'Download Parity Arbitrage Videos: Every Tutorial And Explainer To Save And Share'
    desc = (f'Download all {n} Parity Arbitrage videos in full HD: how Parity works, what a prediction market is, why it is not crypto trading, the founder and CEO, '
            'your first week, turning on 2FA, a real $1,000 deposit from Binance, your proof of payment and the compensation plan. One tap saves a video to your phone. '
            'Presentation slides (PDF) coming soon.')
    st = 'Download Parity Arbitrage Videos: Tutorials And Explainers'
    sd = (f'Download all {n} Parity Arbitrage videos in full HD: tutorials and explainers to save, watch offline and share. One tap saves a video to your phone.')
    assert len(st) <= W.TITLE_MAX and len(sd) <= W.DESC_MAX, (len(st), len(sd))
    ogu = B.SITE + a('/parity/img/' + OG)
    ld = [{'@type': 'CollectionPage', '@id': URL + '#webpage', 'url': URL, 'name': title, 'description': desc, 'inLanguage': 'en', 'isPartOf': {'@id': B.SITE + '/#website'},
           'about': {'@id': B.URL + '#parity'}, 'breadcrumb': {'@id': URL + '#breadcrumb'}, 'dateModified': B.MODIFIED,
           'mainEntity': {'@type': 'ItemList', 'numberOfItems': n, 'itemListElement': [
               {'@type': 'ListItem', 'position': i + 1, 'url': URL + '#dl-' + s, 'name': 'Download: ' + t} for i, (t, s) in enumerate(items)]}},
          {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': B.SITE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Parity Arbitrage', 'item': B.URL},
              {'@type': 'ListItem', 'position': 3, 'name': 'Downloads', 'item': URL}]},
          {'@type': 'WebSite', '@id': B.SITE + '/#website', 'url': B.SITE + '/', 'name': 'MTG TRIBE'},
          {'@type': 'Organization', '@id': B.SITE + '/#tribe', 'name': 'MTG TRIBE', 'url': B.SITE + '/'},
          {'@type': 'Organization', '@id': B.URL + '#parity', 'name': 'Parity Arbitrage', 'alternateName': ['Parity', 'Parity Club'], 'url': 'https://parity.club'}]
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(st)}</title>
<meta name="description" content="{esc(sd)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="author" content="MTG">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="{B.NAVY}">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{ogu}"><meta property="og:image:secure_url" content="{ogu}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Download the Parity Arbitrage videos: every tutorial and explainer, one tap to save">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{ogu}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/parity/img/app-apple-180.png">
<link rel="preload" href="{a('/prenet/fonts/manrope-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));</script>
<style>@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({a('/prenet/fonts/manrope-latin.woff2')}) format('woff2')}}{css}</style>
</head>
<body>
{B.SKY}
<a class="skip" href="#main">Skip to the page</a>
{B.SPRITE}
<div class="appbar"><header class="top">
 <a class="brand" href="/parity/" aria-label="Parity Arbitrage, MTG's Parity page">{B.mark()}<span class="bn">Parity</span><span class="bt">Arbitrage</span></a>
 <div class="tr"><a class="login" {L}>{ic("login")}<span>Log In</span>{NT}</a></div>
</header></div>
<main id="main" class="wv">
<ol class="crumb"><li><a href="/">MTG TRIBE</a></li><li><a href="/parity/">Parity Arbitrage</a></li><li aria-current="page">Downloads</li></ol>
{hero}{tabs}{''.join(groups)}{slides}{help_}{join}
<div class="dl-links"><a class="back" href="/parity/videos/">{ic("play")}Watch the videos on the video dashboard</a>
<a class="back" href="/parity/">{ic("arrow")}Back to the full Parity Arbitrage page</a></div>
{foot}<script>{JS}{B.UD_JS}{B.sky_js()}</script>
<script src="/assets/updown.js?v=1" defer></script>
{B.SPEC}
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False).replace('</', '<' + chr(92) + '/')}</script>
</body>
</html>
'''
    bad = [c for c in ('\u2014', '\u2013') if c in doc]
    if bad: raise SystemExit('em or en dash on the downloads page')
    d = os.path.join(B.REPO, 'parity', 'downloads'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(doc)
    # the saving copies r2media.py uploads to download/parity/media/ (Content-Disposition: attachment)
    open(os.path.join(B.HERE, 'downloads.json'), 'w').write(json.dumps(sorted(set(files)), indent=1) + '\n')
    return (f'<url><loc>{URL}</loc><lastmod>{B.MODIFIED}</lastmod><image:image><image:loc>{B.SITE}/parity/img/{OG}</image:loc>'
            f'<image:title>Download the Parity Arbitrage videos</image:title></image:image></url>')
