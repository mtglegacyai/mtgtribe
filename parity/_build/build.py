"""Builds mtgtribe.com/parity: MTG's Parity Arbitrage page (MTG, 15 Dec 2026).

python3 parity/_build/build.py                        writes parity/index.html and its sitemap-home.xml entry
PARITY_LOCAL=1 python3 parity/_build/build.py         the same page, playing the videos from this repo (local checks only)

The job (MTG, 15 Dec 2026): "a one page similar to mtgtribe.com/prenet ... very, very compelling because I'll be promoting it on
ClickBaitPays ... the most compelling title, description, CTA, video is above fold ... connect my ... referral link ... the minimum to
get started with Parity is $1,000 ... upfront and crystal clear ... link to my WhatsApp number ... do not insert any images ... don't
make this page too big or too long ... that orbiting thing ... and then that web thing ... in the colors of Parity."

So: the hero is one screen (headline, one line, Parity's 2:18 explainer in the laptop, the gold Join button to REF, the $1,000 minimum
right under it, WhatsApp MTG), then four short parts: how the gap works (drawn, from the video's own example), why now (pre-launch,
the dates), the 3 steps (with the 2FA tutorial in the pop-up phone), quick answers, and one last call to action. No pictures on the
page apart from the video's cover. The background is the one of Parity's own sign-in screen (sky.js, SKY).

Honest, and calm (MTG's rules): no returns, rates or ROI figures (Parity labels its own as internally reported and unverified), no
income promises; Parity's figures are named as Parity's; the risk lives in one FAQ answer and one footer line.

Videos: parity/media/ (kept in the repo, left out of the website by _config.yml) play from https://media.mtgtribe.com/parity/media/
(R2 bucket mtgtribe-media): run `python3 tools/media/r2media.py sync` after a video changes. Covers: tools/parity/covers.py.
No em or en dashes anywhere."""
import hashlib, html, json, os, re, subprocess, sys, tempfile, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = 'https://mtgtribe.com'
URL = SITE + '/parity/'
REF = 'https://parity.club/join?ref=64A37BC04B7F'          # MTG's Parity invitation link (MTG, 15 Dec 2026)
WA_NUM = '27721714626'
WA = 'https://wa.me/' + WA_NUM + '?text=' + urllib.parse.quote("Hi MTG, I'm on your Parity page (mtgtribe.com/parity) and I have a question.")
LOCAL = os.environ.get('PARITY_LOCAL') == '1'
MEDIA = '/parity/media/' if LOCAL else 'https://media.mtgtribe.com/parity/media/'
# A video's address carries its fingerprint (21 Dec 2026): Cloudflare keeps a copy of each video at its edge for 4 hours and this session's key may
# not purge it, so a video rebuilt under the same name (the new minimums) got a new address: ?v= and the first 8 characters of its MD5.
_MED = {}
def med(f):
    if f not in _MED:
        q = os.path.join(REPO, 'parity', 'media', f)
        _MED[f] = MEDIA + f + ('' if LOCAL or not os.path.isfile(q) else '?v=' + hashlib.md5(open(q, 'rb').read()).hexdigest()[:8])
    return _MED[f]
PUBLISHED = '2026-12-15'
MODIFIED = '2026-12-22'
UPLOADED = '2026-12-15T09:00:00+02:00'
PRIVACY = 'https://www.musathegiant.com/privacy-policy.html'
MIN = '$1,000'                                             # MTG: "the minimum to get started with Parity is $1,000"
# The rising minimum: MTG, 15 Dec 2026, "the minimum of $1000 will be increased to be $5000, I am not sure when"; then Parity's program materials
# (MTG's screenshots, same day): "$1,000 minimum, for now ... expected to rise to $5,000 to $10,000 ... terms can change". Always "expected", never a date.
# Commission eligibility (MTG, 17 Dec 2026, Parity's notice "PARITY | READY WHEN YOU ARE."): commissions from your personal referral link need a
# minimum TRADING BALANCE of $1,000 in your own Parity account; registering and sharing the link alone does not qualify. Section #eligible, FAQ.
ELIG = '$1,000'
# More flexibility (MTG, 21 Dec 2026, Parity's notice "PARITY | MORE FLEXIBILITY." on its Telegram channel, with its flyer): existing funded
# members can make ADDITIONAL deposits from $250 (the initial deposit stays $1,000), and the minimum withdrawal is $20 "across all withdrawal
# categories" (so commissions too: the page said "no minimum" on commission withdrawals before). "Both changes are now live."
# ADD_MIN and WD_MIN feed the terms (the two tiles marked New), step 3, the FAQ, the HowTo, the abstract and llms.txt.
ADD_MIN = '$250'
WD_MIN = '$20'
# Parity's "Everybody sees the game" card for section 01 (18 Dec 2026; MTG: "Put the Everybody Sees The Game card live", the same day).
# False takes it off the page.
GAME_CARD = True
# Timing (MTG, 18 Dec 2026, Parity Essentials "TIMING IS EVERYTHING."): every trading cycle is posted, trades, results; funds trade the day after
# they are posted, results (with any resulting profits available to withdraw) the day after that; the 7 PM Panama cutoff for new deposits;
# up to 24 hours to post. Trading cycles run 12:01 AM to 11:59 PM Panama time (UTC-5). Section #timing, drawn in code, no picture.
TIMING = [
 ('Automatic Compounding', 'Profits posted on Monday are compounded and trade on Tuesday.',
  [('Mon', 'post', 'Profits Posted'), ('Tue', 'trade', 'Funds Trade'), ('Wed', 'res', 'Results Posted'), ('Thu', '', '')]),
 ('New Deposit, Before 7 PM', 'Generally posted the same day.',
  [('Mon', 'post', 'Sent & Posted'), ('Tue', 'trade', 'Funds Trade'), ('Wed', 'res', 'Results Posted'), ('Thu', '', '')]),
 ('New Deposit, After 7 PM', 'Example: sent at 11 PM on Monday.',
  [('Mon', 'sent', 'Sent 11 PM'), ('Tue', 'post', 'Deposit Posted'), ('Wed', 'trade', 'Funds Trade'), ('Thu', 'res', 'Results Posted')]),
]
RISE = 'between $5,000 and $10,000'                        # in sentences: "expected to rise to between $5,000 and $10,000"
RISE_PILL = '$5,000 To $10,000'                            # on the gold pills
LOGIN = 'https://parity.club/account'                      # MTG, 15 Dec 2026: "so that those who already have accounts can login directly"

def ver(rel):
    p = os.path.join(REPO, rel.lstrip('/'))
    return hashlib.md5(open(p, 'rb').read()).hexdigest()[:8] if os.path.exists(p) else 'x'
def a(rel): return rel + '?v=' + ver(rel)
# speed (MTG, 18 Dec 2026): the shared player's styles go inside the page (one file less to wait for before the first paint);
# a change to /assets/tribe/mtg-player.css reaches this page at its next build, as the ?v= hash did before
def mincss(css):
    """comments out, every run of blank space one space, none around braces and semicolons: the same rules in fewer bytes"""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    return re.sub(r'\s*([{};])\s*', r'\1', re.sub(r'\s+', ' ', css)).strip()
PLAYER_CSS = mincss(open(os.path.join(REPO, 'assets/tribe/mtg-player.css'), encoding='utf-8').read())
def esc(s): return html.escape(s, quote=True)

# speed (MTG, 21 Dec 2026: "make sure that it performs very fast ... loads faster across all internet connections"): the page's own scripts
# (parity.js, sky.js, the video pages' scripts) go through terser before they go into the page: the notes and the long names stay here in the
# repository, the visitor downloads about half. The result is kept by its fingerprint in the temp folder, so only a changed script is squeezed
# again. Where npx or terser is out of reach the script goes in as written, and the build says so. The copies for other builders are built
# readable (page(readable=True), copykit.py), the hosted ones squeezed again at their end.
_MIN_DIR = os.path.join(tempfile.gettempdir(), 'parity-min')
def minjs(js):
    key = hashlib.md5(('1' + js).encode('utf-8')).hexdigest()
    os.makedirs(_MIN_DIR, exist_ok=True)
    kept = os.path.join(_MIN_DIR, key + '.min.js')
    if os.path.isfile(kept): return open(kept, encoding='utf-8').read()
    src = os.path.join(_MIN_DIR, key + '.js')
    open(src, 'w', encoding='utf-8').write(js)
    try:
        out = subprocess.run(['npx', '-y', 'terser@5', src, '-c', '-m'], capture_output=True, text=True, check=True, timeout=240).stdout.strip()
        assert out and '</script' not in out.lower()
    except Exception as e:
        print('NOTE: terser did not run (' + str(e)[:90] + '): this script goes into the page as written')
        return js
    open(kept, 'w', encoding='utf-8').write(out)
    return out

# slow connections (MTG, 21 Dec 2026: "all the videos ... loads faster across all internet connections"): every video has a light cut next to its
# 720p file, <name>-lite.mp4 (480p, about 300 kbps; tools/parity/lite.py). SLOW_JS runs right after window.MTGV on every Parity page: where the
# browser itself reports Save-Data or a 2G or 3G connection (Chrome on Android does; iPhones do not, so they keep the 720p file), every player
# plays the light cut. A copy cut has its own light cut under its own name, so a copy never plays MTG's.
def lite(f):
    n = f[:-4] + '-lite.mp4'
    return med(n) if os.path.isfile(os.path.join(REPO, 'parity', 'media', n)) else ''
SLOW_JS = ("(function(){var c=navigator.connection||navigator.mozConnection||navigator.webkitConnection;"
           "if(!c||!(c.saveData||/(^|-)2g$|^3g$/.test(c.effectiveType||'')))return;var V=window.MTGV||{},k,i,b;"
           "for(k in V)if(V[k].l){V[k].s=V[k].h=V[k].l}"
           "b=document.querySelectorAll('[data-src-lite]');for(i=0;i<b.length;i++){b[i].setAttribute('data-src',b[i].getAttribute('data-src-lite'));b[i].removeAttribute('data-src-hd')}"
           "document.documentElement.classList.add('lite')})();")
# The video pages and the dashboard have no parity.js: this is its Up and Down rule on its own (they step aside while they would lie on a gold
# Join button, parity.css .ud-off) with the buttons' shine only on screen (.vis). The main page does both inside parity.js.
UD_JS = ("(function(){var d=document,h=d.documentElement,g=[].slice.call(d.querySelectorAll('.cta')),u=[],t=0;"
         "if(!g.length||!('IntersectionObserver' in window))return;h.classList.add('cta-io');"
         "function run(){if(!u.length)u=[].slice.call(d.querySelectorAll('.mtg-ud'));var hit=false;g.forEach(function(x){if(!x.classList.contains('vis'))return;"
         "var a=x.getBoundingClientRect();u.forEach(function(b){var l=b.offsetLeft,p=b.offsetTop,w=b.offsetWidth,q=b.offsetHeight;"
         "if(w&&l<a.right&&l+w>a.left&&p<a.bottom&&p+q>a.top)hit=true})});h.classList.toggle('ud-off',hit)}"
         "var io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('vis',e.isIntersecting)});run()});"
         "g.forEach(function(x){io.observe(x)});"
         "addEventListener('scroll',function(){if(!t){t=1;requestAnimationFrame(function(){t=0;run()})}},{passive:true});"
         "addEventListener('resize',run);addEventListener('load',function(){setTimeout(run,300)})})();")
def lite_attr(f): return f' data-src-lite="{lite(f)}"' if lite(f) else ''
# The faces (MTG, 21 Dec 2026: "make the profile pictures a little bit bigger, such that it is easy to see the face, clearly ... the one at the
# very top of the page, on the top navigation bar, and the one of the CEO ... I also want to have a profile pic as well next to the WhatsApp
# number, next to the WhatsApp link ... the person who's going to contact me on WhatsApp to already have a picture of ... how do I look. So that
# is going to be the same for my client as well ... that connection between the visitor and the image on the page").
# face(n): his photo, n pixels round (parity/img/mtg-face-96 and -192.webp: a closer crop of assets/tribe/mtg-photo-720.jpg, box 147,0,577,430).
# wav(n): the same photo with the green WhatsApp mark on its corner, for EVERY WhatsApp link: the hero, the menu, "Stuck on a step?" under the
# 3 steps (missed on the first day; MTG, 21 Dec 2026: "you forgot to put my profile picture on the MTG is one message away WhatsApp link"), the
# FAQ and the last card. A new WhatsApp link is written with wav(), never with the bare icon: the build stops when one is not (page()).
# On a copy, copykit.py puts the client's own photo (or their initial, .pf.ini) in every one of them: never write the <img> by hand.
def face(n, lazy=False):
    p96, p192 = a('/parity/img/mtg-face-96.webp'), a('/parity/img/mtg-face-192.webp')
    return (f'<img class="pf" src="{p96}" srcset="{p96} 96w, {p192} 192w" sizes="{n}px" width="{n}" height="{n}"'
            + (' loading="lazy"' if lazy else '') + ' decoding="async" alt="">')
# data-overlay: the mark lies on the photo's corner by design (tools/qa/overlap.js leaves designed overlays alone)
def wav(n, lazy=True): return f'<span class="wav" data-overlay style="--pf:{n}px">{face(n, lazy)}{ic("wa", "wai")}</span>'
# JD Osorio's photo, 112 pixels round (it was 76): the main page's Who Is Behind Parity? card and the founder video's page
JD_IMG = ('<img class="jdp" src="/parity/img/parity-arbitrage-founder-ceo-jd-osorio-192.webp" srcset="/parity/img/parity-arbitrage-founder-ceo-jd-osorio-96.webp 96w, '
          '/parity/img/parity-arbitrage-founder-ceo-jd-osorio-192.webp 192w, /parity/img/parity-arbitrage-founder-ceo-jd-osorio-384.webp 384w" sizes="112px" '
          'width="112" height="112" loading="lazy" decoding="async" alt="JD Osorio, founder and CEO of Parity Arbitrage">')
# moving between the Parity pages starts loading the next one the moment a link is hovered or touched (browsers that can; the others as before)
SPEC = '<script type="speculationrules">{"prefetch":[{"where":{"href_matches":"/parity/*"},"eagerness":"moderate"}]}</script>'
# every video's own page, for the footer of the main page (all ten: three were missing before 21 Dec 2026)
VIDEO_LINKS = [('parity-arbitrage-explained', 'Parity Explained'), ('what-is-a-prediction-market', 'What Is A Prediction Market?'),
               ('is-parity-arbitrage-crypto-trading', 'Not Crypto Trading'), ('everybody-sees-the-game', 'Everybody Sees The Game'),
               ('founder-ceo-jd-osorio', 'Founder &amp; CEO JD Osorio'), ('how-to-start-parity-arbitrage', 'Your First Week'),
               ('2fa-setup', '2FA Setup'), ('how-to-deposit-on-parity-arbitrage', 'How To Deposit'), ('proof-of-payment', 'Proof Of Payment'),
               ('compensation-plan', 'The Compensation Plan')]

# ------------------------------------------------------------------ icons (lucide, ISC licence), plus the player's own
ICONS = {
 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'menu': '<line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/>',
 'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 'play': '<polygon points="6 3 20 12 6 21 6 3"/>',
 'home': '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 'scale': '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
 'steps': '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'help': '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
 'login': '<path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/><polyline points="10 17 15 12 10 7"/><line x1="15" x2="3" y1="12" y2="12"/>',
 'trend': '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
 'net': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
 'user': '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/>',
 'hourglass': '<path d="M5 22h14"/><path d="M5 2h14"/><path d="M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12l-4.414 4.414A2 2 0 0 0 7 17.828V22"/><path d="M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2"/>',
 'userplus': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6"/><path d="M22 11h-6"/>',
 'wallet': '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
 'coins': '<circle cx="8" cy="8" r="6"/><path d="M18.09 10.37A6 6 0 1 1 10.34 18"/><path d="M7 6h1v4"/><path d="m16.71 13.88.7.71-2.82 2.82"/>',
 'drop': '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
 'file': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
 'zap': '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
 'pin': '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
 'rocket': '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>',
 'radio': '<path d="M4.9 19.1C1 15.2 1 8.8 4.9 4.9"/><path d="M7.8 16.2c-2.3-2.3-2.3-6.1 0-8.5"/><circle cx="12" cy="12" r="2"/><path d="M16.2 7.8c2.3 2.3 2.3 6.1 0 8.5"/><path d="M19.1 4.9C23 8.8 23 15.1 19.1 19"/>',
 'lock': '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 'plus': '<path d="M5 12h14"/><path d="M12 5v14"/>',
 'calendar': '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
 'chart': '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 'receipt': '<path d="M4 2v20l2-1 2 1 2-1 2 1 2-1 2 1 2-1 2 1V2l-2 1-2-1-2 1-2-1-2 1-2-1-2 1Z"/><path d="M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8"/><path d="M12 17.5v-11"/>',
 'hash': '<path d="M4 9h16"/><path d="M4 15h16"/><path d="M10 3 8 21"/><path d="M16 3l-2 18"/>',
 'chev': '<path d="m6 9 6 6 6-6"/>',
 'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
}
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' +
  ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICONS.items()) +
  '<symbol id="i-max" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></symbol>'
  '<symbol id="i-min" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/></symbol>'
  '<symbol id="i-pf" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M8 5.2v13.6a1 1 0 0 0 1.5.86l11-6.8a1 1 0 0 0 0-1.72l-11-6.8A1 1 0 0 0 8 5.2z"/></symbol>'
  '<symbol id="i-wa" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M17.47 14.38c-.3-.15-1.75-.86-2.02-.96-.27-.1-.47-.15-.67.15-.2.3-.77.96-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.25-.46-2.38-1.47-.88-.79-1.47-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.08 1.75-.72 2-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35M12.04 21.5h-.01a9.45 9.45 0 0 1-4.82-1.32l-.35-.21-3.58.94.96-3.49-.23-.36a9.43 9.43 0 0 1-1.45-5.03c0-5.22 4.25-9.46 9.48-9.46 2.53 0 4.9.99 6.69 2.78a9.4 9.4 0 0 1 2.77 6.69c0 5.22-4.25 9.46-9.46 9.46m8.05-17.51A11.32 11.32 0 0 0 12.04.65C5.77.65.66 5.75.66 12.02c0 2 .52 3.96 1.52 5.69L.56 23.6l6.03-1.58a11.4 11.4 0 0 0 5.44 1.39h.01c6.27 0 11.38-5.1 11.38-11.37 0-3.04-1.18-5.9-3.33-8.05"/></symbol>'
  '</defs></svg>')
def ic(name, cls=''): return f'<svg class="ic{(" " + cls) if cls else ""}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'

# Parity's mark (tools/parity/covers.py draws the same one): navy, teal, sage and yellow rounded squares
def mark(cls='mk'):
    return (f'<svg class="{cls}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            '<path d="M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z" fill="#1a3e66" stroke="rgba(255,255,255,.28)" stroke-width="1.5"/>'
            '<path d="M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z" fill="#5e9ba9"/>'
            '<path d="M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z" fill="#99b79d"/>'
            '<path d="M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z" fill="#e9bd66"/></svg>')

# ------------------------------------------------------------------ the videos (Parity's own 2:18 explainer, MTG's tutorials and explainers)
VIDEOS = {
 'explainer': dict(file='parity-arbitrage-explained.mp4', hd='parity-arbitrage-explained-1080p.mp4', d='2:18', iso='PT2M18S', sec=138, o='h',
   t='Parity Arbitrage Explained', bar='Parity · How It Works',
   name='Parity Arbitrage explained: how prediction market arbitrage works (2:18)',
   desc=("Parity's official 2:18 explainer: prediction markets grew from $50 billion in 2025 to over $640 billion in 2026, each platform sets "
         "its own prices, and the same event can be priced differently. A simple example (YES at 41 cents on one platform, NO at 55 cents on "
         "another, 96 cents together for a contract that pays $1), and how Parity's technology checks costs, liquidity, settlement and execution "
         "risk before acting."),
   transcript=("In just two years, prediction markets have grown from a niche corner of finance into one of the fastest growing markets in the world. "
     "In 2025, trading volume passed 50 billion dollars. In 2026, it has already passed 640 billion. Platforms like Polymarket and Kalshi now let "
     "people trade real-world events, from the economy and politics to sports and digital assets, around the clock. And as the number of platforms "
     "grows, something interesting appears. Each one sets its own prices. So the same event can be priced differently from one platform to the next. "
     "That's the idea behind Parity Arbitrage. It doesn't try to predict what will happen. It looks for the gap between the prices. Here's a simple "
     "example. On one platform, a YES contract is priced at 41 cents. On another, the matching NO contract is priced at 55 cents. The combined cost "
     "is 96 cents. If both positions are executed and settle consistently, one contract pays a dollar, creating a potential 4 cent spread before "
     "trading costs. Simple in theory, exceptionally complex in execution. These pricing discrepancies can disappear in milliseconds. Market depth "
     "fluctuates, liquidity shifts, and even minor execution delays can transform a profitable opportunity into an exposed position. Parity "
     "Arbitrage architecture addresses these challenges through real-time data aggregation, cross-platform contract matching, quantitative "
     "filtering, and coordinated order execution. Every opportunity must be evaluated against transaction costs, available liquidity, settlement "
     "conditions, and execution risk before capital is deployed. At scale, this becomes an engineering challenge involving probability mathematics, "
     "market microstructure, algorithmic decision making, and disciplined capital management. The objective is not to predict the future, but to "
     "mathematically identify and systematically pursue market inefficiencies. Discover the technology, the methodology, and the strategy behind "
     "Parity Arbitrage. Ask your referrer for their link."),
   tags=['Parity Arbitrage', 'Parity Club', 'prediction markets', 'prediction market arbitrage', 'Polymarket', 'Kalshi', 'arbitrage explained', 'AI trading'],
   moments=[(0, 'Prediction markets: from niche to $640 billion'), (17, 'Trading real-world events, around the clock'), (28, 'Same event, different prices'),
            (39, 'The idea behind Parity Arbitrage'), (47, 'A simple example: 41 cents plus 55 cents'), (70, 'Simple in theory, complex in execution'),
            (87, "How Parity's technology works"), (108, 'Probability maths and capital management'), (119, 'Not predicting the future')]),
 # MTG's own 2FA tutorial (20 Dec 2026: "Find the Turn On 2FA video from my Parity page, replace the voice in it with mine, and edit it as if I
 # am the one who did it in the first place like ... 'Submit Your Proof Of Payment'"): tools/parity-2fa/ (Parity's own screens, masked, in the proof
 # video's look, his V3 voice). It replaced Parity's 0:53 video, which builders' copies keep (standalone.py). It plays in the pop-up phone.
 'twofa': dict(file='parity-arbitrage-2fa-setup-tutorial.mp4', hd='parity-arbitrage-2fa-setup-tutorial-1080p.mp4', d='2:35', iso='PT2M35S', sec=155, o='v', by='mtg',
   poster='/parity/img/parity-arbitrage-2fa-setup-tutorial-poster.webp', up='2026-12-20T18:00:00+02:00',
   t='How To Turn On 2FA On Parity', bar='Parity · 2FA Setup',
   name='Parity Arbitrage 2FA setup: how to turn on 2FA on Parity with Google Authenticator, step by step (2:35)',
   desc=("MTG's 2:35 step-by-step tutorial: download Google Authenticator, log in to Parity and tap Set up 2FA, confirm the email, scan the QR "
         "code or copy the setup key, enter the six-digit code, save your eight backup codes, and turn on 2FA for logins too if you like. "
         "Plus two smart habits: never share your codes, and keep your backup codes away from your phone."),
   transcript="Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video. Well done on creating your Parity account. Now, before you add any funds, let's protect it with 2FA: two-factor authentication. Think of it as a second lock on your door. Even if someone learns your password, they still need the code from your phone. In this video, I'll show you how to connect Google Authenticator, enter your six-digit code, and save your backup codes. Take your time. You can pause any step and follow along with me. Step 1. Download Google Authenticator. It's free on the App Store and Google Play. Step 2. Log in to Parity. When the 2FA pop-up appears, tap Set up 2FA. Step 3. Parity emails you a confirmation link. Open the email, and tap Confirm 2FA. Step 4. Back on Parity, you'll see a QR code. Open Google Authenticator, tap the plus button, then Scan a QR code, and point your camera at it. Using the same phone? Tap Copy setup key instead. Then, in the app, tap Enter a setup key, paste it, and tap Add. Step 5. Your app now shows a six-digit code for Parity. It changes every thirty seconds, so always use the newest one. Type it into Parity, and it's checked as soon as you enter the sixth digit. Step 6. Save your eight backup codes somewhere safe. Think of them as the spare key to your house: if you ever lose or change your phone, they get you back in. Each code works only once. Tick I saved these codes, and tap Finish. Done! 2FA is now on for your withdrawals. For extra security, you can also use 2FA every time you log in. It's optional, and you can turn it off any time. Two smart habits: never share your codes with anyone, and keep your backup codes away from your phone. Let's recap. In this video, you learned how to connect Google Authenticator, enter your six-digit code, and save your backup codes. Questions? Message me on WhatsApp, from mtgtribe.com/parity. This video is for every team, so feel free to share it. We learn best when we teach others. It pays to pay attention, and take action. This is education, not financial advice, so always do your own research. Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect, and I'll see you in the next one.",
   tags=['Parity Arbitrage 2FA', 'Parity two-factor authentication', 'Google Authenticator', 'Parity account security', 'Parity backup codes', 'Parity Club'],
   moments=[[0, "Hi, and well done on your Parity account"], [15, "2FA: a second lock on your door"], [21, "In this video: 3 simple moves"], [32, "Step 1: Download Google Authenticator"], [38, "Step 2: Log in and tap Set up 2FA"], [45, "Step 3: Confirm your email"], [52, "Step 4: Scan the QR code"], [62, "Same phone? Copy the setup key"], [72, "Step 5: Enter your six-digit code"], [85, "Step 6: Save your eight backup codes"], [100, "2FA is on for your withdrawals"], [104, "Optional: 2FA every time you log in"], [112, "Two smart habits"], [117, "Recap"]]),
 # MTG's own tutorial (15 Dec 2026: "a short tutorial video to demonstrate how to send proof of payment ... a similar play button like the one for
 # the 2FA video ... the same button in the FAQ as well"): tools/parity-proof/ (script, stage, voice, mix). It plays in the pop-up phone.
 'proof': dict(file='parity-arbitrage-proof-of-payment-deposit-tutorial.mp4', hd='parity-arbitrage-proof-of-payment-deposit-tutorial-1080p.mp4', d='2:11', iso='PT2M11S', sec=131, o='v', by='mtg',
   poster='/parity/img/parity-arbitrage-proof-of-payment-poster.webp', up='2026-12-15T18:00:00+02:00',
   t='How To Submit Your Proof Of Payment', bar='Parity · Proof Of Payment',
   name='Parity Arbitrage deposit: how to submit your proof of payment on Parity, Amount sent and Transaction hash (2:11)',
   desc=("MTG's 2:11 step-by-step tutorial: tap Funds, accept the deposit conditions with the wallet access button, send USDT or USDC on ERC20 "
         "or BEP20, copy your transaction hash (it starts with 0x; Binance calls it TxID), fill in Amount sent / to send and Transaction hash, "
         "and tap Submit payment for verification. Keep your payment receipt, and do not send a second payment while verification is pending."),
   transcript="Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video. Well done on funding your Parity account. Now, one more step makes it count: your proof of payment. In this video, I'll show you how to send your deposit, copy your transaction hash, and submit your proof of payment. Take your time. You can pause any step and follow along with me. Step 1. In your Parity dashboard, tap Funds, at the bottom of your screen. Step 2. Tap the wallet access button, and accept the deposit conditions. That unlocks the form. Step 3. Send USDT or USDC, on ERC20 or BEP20, to the deposit address Parity gives you. Sending from your own wallet? Keep a little ETH on ERC20, or BNB on BEP20, for the network fee. Step 4. Copy your transaction hash. Think of it as the tracking number on a parcel: it proves your payment was sent, and anyone can look it up. It starts with 0x, and on Binance, it's called TxID. And it's not a password, so it's safe to share. Step 5. Back on Funds, type the exact amount you sent under Amount sent, then paste your hash under Transaction hash. Step 6. Tap Submit payment for verification. Done! Parity checks your payment, and credits it once it's verified. Two smart habits: keep your payment receipt, and while verification is pending, don't send a second payment. Let's recap. In this video, you learned how to send your deposit, copy your transaction hash, and submit your proof of payment. Questions? Message me on WhatsApp, from mtgtribe.com/parity. This video is for every team, so feel free to share it. We learn best when we teach others. It pays to pay attention, and take action. This is education, not financial advice, so always do your own research. Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect, and I'll see you in the next one.",
   tags=['Parity proof of payment', 'Parity deposit verification', 'Parity transaction hash', 'Submit payment for verification', 'TxID',
         'Parity Arbitrage deposit', 'Parity Club', 'USDT BEP20 deposit'],
   moments=[]),
}
# "Everybody Sees The Game" (MTG, 18 Dec 2026: "put my URL mtgtribe.com/parity ... on the CTA button ... the commentator says the strongest call
# to action ... put it in the section that was actually created for this video ... the horizontal one will look perfect with a beautiful thumbnail").
# MTG's own cut (his address on the end card, four pointing fingers, the spoken call to action); the neutral cuts are for builders' copies.
# Kit: tools/parity-game/ (VARIANT=mtg). MTG, the same day, after seeing it live: "Replace the horizontal video with the [vertical one], leave the
# thumbnail as is, the vertical video looks much better": the 9:16 cut plays in the pop-up phone from the laptop cover of the game card (#v-game).
# Leo's voice (MTG, 18 Dec 2026: "Swap the commentator voice with Leo voice ... Approved, put Leo's version live"): HeyGen "Leo deep (MTG mascot lion)",
# the Bitcoin Wealth presentation's voice; tools/parity-game/README.md, "Leo's voice". 2:02, the same script.
# the cut for this page (MTG, 19 Dec 2026: "tell the person who is already on my website ... click the button ... register and create their account"):
# no address, the page's own Join button, register, the $1,000 minimum (tools/parity-game/README.md, "The cut on his page")
VIDEOS['game'] = dict(file='parity-arbitrage-everybody-sees-the-game-9x16.mp4', hd='parity-arbitrage-everybody-sees-the-game-9x16-1080p.mp4', d='2:08', iso='PT2M8S', sec=128,
   o='v', by='mtg', cover='/parity/img/parity-arbitrage-everybody-sees-the-game-cover-{}.webp', poster='/parity/img/parity-arbitrage-everybody-sees-the-game-poster.webp', up='2026-12-18T18:00:00+02:00', anchor='#v-game',
   t='Everybody Sees The Game', bar='Parity · Everybody Sees The Game',
   name='Parity Arbitrage: everybody sees the game, not everybody sees the market. Prediction market arbitrage in one basketball shot (2:08)',
   desc=("Parity's own story, told as one basketball shot: everybody sees the game, not everybody sees the market. What a prediction market is, "
         "how the same event can be priced differently (YES at 41 cents on one platform, NO at 55 cents on another, 96 cents together for a "
         "contract that pays $1), why the opportunity is the gap between the prices and not the outcome of the game, and Parity's technology: "
         "find the gaps, filter out the false ones, execute with speed and precision."),
   transcript=("Panama City. Final second. Number eleven rises, and lets it fly! The clock hits zero! The ball is in the air. Thousands of fans, all "
     "hoping for one outcome. And Papi? Papi is cheering for Panama. But there's another game being played, entirely. Everybody sees the game. But "
     "not everybody sees the market. On a prediction market, people buy YES or NO on real events. The price is the crowd's best guess. And the side "
     "that turns out right pays one dollar. But across prediction markets, the same event can be priced differently. On one platform, YES costs "
     "forty one cents. On another, NO costs fifty five cents. Together, that's ninety six cents. And one of them pays a full dollar. That's the gap. "
     "Shot goes in? YES pays one dollar. Shot misses? NO pays one dollar. If both positions are executed, and the contracts settle as expected, it "
     "doesn't matter whether the shot goes in, or misses. The opportunity lies in the difference between the prices. Not in the outcome of the game. "
     "But gaps like this can close in milliseconds. Finding them, filtering out the false ones, and executing with speed and precision. That's where "
     "Parity's technology comes into play. So let the fans predict the outcome. Let the AI find the inefficiencies. And Papi? Papi can enjoy the "
     "game. Same event. Two prices. Parity finds the gap. Everybody sees the game. Now, you see the market. Your invitation is right here, on this "
     "page! Tap any gold Join button, register, and create your account. Then fund it with a minimum of $1,000, and claim your place today!"),
   tags=['Parity Arbitrage', 'Parity Club', 'prediction market arbitrage', 'what is a prediction market', 'prediction markets explained',
         'arbitrage explained', 'Everybody sees the game'],
   moments=[(0, 'Panama City: the final shot'), (5, 'The clock hits zero'), (12, 'Papi cheers for Panama'),
            (18, 'Everybody sees the game. Not everybody sees the market'), (23, 'How a prediction market works'),
            (34, 'Same event, two prices: 41 cents and 55 cents'), (45, 'Together 96 cents, one side pays $1'),
            (52, 'Shot goes in, shot misses: one side pays either way'), (68, 'The opportunity is the gap, not the score'),
            (74, "Find, filter, execute: Parity's technology"), (86, 'Let the AI find the inefficiencies'), (94, 'Same event. Two prices. Parity finds the gap')])
# Parity explainer 1 (MTG, 19 Dec 2026: "Put explainer 1 live on my Parity page"): "What Is A Prediction Market?" in Leo's voice, the cut for this page
# (the viewer is already here: "Keep scrolling ... tap any gold Join button to register and create your account", no address). Kit:
# tools/parity-explainers/ (VAR site). It plays in the pop-up phone from the button at the top of 01 and from its FAQ answer.
VIDEOS['predict'] = dict(file='what-is-a-prediction-market-parity-arbitrage-9x16.mp4', hd='what-is-a-prediction-market-parity-arbitrage-9x16-1080p.mp4', d='3:02',
   iso='PT3M2S', sec=182, o='v', by='mtg', poster='/parity/img/what-is-a-prediction-market-parity-arbitrage-poster.webp', up='2026-12-19T09:00:00+02:00', anchor='#how',
   t='What Is A Prediction Market?', bar='Parity · Prediction Markets 101',
   name='What is a prediction market? Prediction markets explained simply: Kalshi, Polymarket and the price gap Parity Arbitrage finds (3:02)',
   desc=("A 3 minute explainer in plain words: on a prediction market people buy and sell YES or NO on real questions about the future. Each side "
         "costs between 0 and 1 dollar, the right answer pays $1.00, and the price is the crowd's best guess: YES at 70 cents means about a 70% chance. "
         "A worked example, what people trade on, the 1988 Iowa Electronic Markets, Kalshi and Polymarket today, and why the same question can carry "
         "two prices: the price gap Parity is built to find."),
   transcript="What if you could put a price on tomorrow? Will it rain? Will interest rates fall? Who wins the final? People trade billions of dollars on questions like these. It's called a prediction market. Here's how it works, in two minutes. A prediction market is where people buy and sell answers to real questions about the future. Every question has two sides. YES, or NO. Each side has a price, between zero and $1.00. When it's over, the right answer pays $1.00. The wrong answer pays nothing. Here's the clever part. The price is the crowd's best guess. If YES costs 70 cents, the market is saying: about a 70 percent chance. Like a weather forecast. Seventy percent chance of rain. But this number doesn't come from one weather service. It comes from thousands of people, backing what they believe with real money. And it moves as the news comes in. Let's try it. Will it rain in Cape Town tomorrow? YES costs 70 cents. Then the clouds roll in. More people buy YES, and the price climbs to 85 cents. The next day, it rains. YES pays $1.00. NO pays zero. And you can sell any time before the end, at the market's price. There are markets on almost anything. Elections. Sports. The economy. Crypto. Even award shows. And the idea isn't new. In 1988, the University of Iowa opened a small market to forecast elections, and its prices often beat the polls. Today, the big names are Kalshi, regulated in the United States, and Polymarket, built on the blockchain. Tens of billions of dollars now trade on them every month. But here's what most people never notice. Each platform has its own buyers and sellers. So the same question can carry two different prices. On one platform, YES costs 41 cents. On another, NO costs 55 cents. Together, that's 96 cents, for a pair where one side pays a full $1.00. That difference is called a price gap. Gaps like this can close in milliseconds. Finding them, checking them, and acting fast, is exactly what Parity is built to do. So now you know. A prediction market turns a question into a price. And the price shows what the crowd believes. Everybody sees the question. Now, you see the market. Want to see how Parity finds the gaps? Keep scrolling: it's all explained, step by step, right here on this page. And when you're ready, tap any gold Join button to register and create your account.",
   tags=['what is a prediction market', 'prediction markets explained', 'how prediction markets work', 'Kalshi', 'Polymarket',
         'Iowa Electronic Markets', 'prediction market arbitrage', 'Parity Arbitrage'],
   moments=[])
# Parity explainer 4, "The Compensation Plan" for the builders (Leo, Papi reacting; kit tools/parity-explainers/ep04/, MTG, 19 Dec 2026): MTG's
# example worked out on screen (10, 100, 1,000 people at Parity's own $100 example: $90 + $400 + $2,000 = $2,490 a day from a team of 1,110),
# labelled EXAMPLE ONLY, NOT A PROMISE. Its own cut for this page ("tap any gold Join button ... fund your account with at least $1,000").
VIDEOS['plan'] = dict(file='parity-arbitrage-compensation-plan-explained-9x16.mp4', hd='parity-arbitrage-compensation-plan-explained-9x16-1080p.mp4', d='4:46',
   iso='PT4M46S', sec=286, o='v', by='mtg', poster='/parity/img/parity-arbitrage-compensation-plan-poster.webp', up='2026-12-19T17:00:00+02:00', anchor='#plan',
   t='The Compensation Plan', bar='Parity · The Compensation Plan',
   name='Parity Arbitrage compensation plan explained: 9%, 4% and 2% on 3 levels, worked out with an example, and how to lead your team (4:46)',
   desc=("For builders: Parity's optional plan pays referral bonuses daily on 3 levels, 9%, 4% and 2% of the team's daily earnings, never of deposits, "
         "and commissions need a $1,000 trading balance. Worked out with Parity's own $100 example: 10 people, then 100, then 1,000; $90 + $400 + $2,000 "
         "= $2,490 a day from a team of 1,110. Then how to lead: show up to the Zoom calls and presentations with your team, never go to live events alone, "
         "support each other, be on time, lead by example, go live and teach, and find 10 strong partners with big dreams. An example, not a promise: "
         "teams grow at their own pace and daily income varies. Each one, teach ten."),
   transcript="Ten people. That's where it starts. Just ten. By the end of this video, you'll see how ten becomes one thousand, one hundred and ten. And why the smallest number in this plan becomes the biggest. This one is for the builders. The ones who see the bigger picture, and never settle for okay. First, the plan. It's optional, paid daily, three levels deep. Nine percent from the people you invite. Four percent from the people they invite. Two percent from the level after that. All from your team's daily earnings, never from their deposits. And to qualify, you keep at least one thousand dollars trading in your own account. Now, the example: Parity's own number. One hundred dollars of daily income per person, on a given day. Real income goes up and down; this just shows how the plan works. Level one. You introduce ten people. Ten times one hundred, is one thousand dollars of daily income. Nine percent of that: ninety dollars a day. Now picture a candle. Light ten others, and your flame doesn't shrink. The whole room just gets brighter. Level two. Each of your ten teaches ten. That's one hundred people, most of them strangers to you. One hundred times one hundred, is ten thousand. Four percent: four hundred dollars a day. Level three. Each of those hundred teaches ten. One thousand people. One thousand times one hundred, is one hundred thousand. Two percent: two thousand dollars a day. Read that again. The smallest percentage. The biggest number. Because that's where the people are. Put it all together: ninety, plus four hundred, plus two thousand. That's two thousand, four hundred and ninety dollars a day, from a team of one thousand, one hundred and ten. And you introduced just ten. So the secret isn't recruiting. It's teaching. Each one, teach ten. Then teach them to teach. Because we learn best, when we teach others. If you want to go fast, go alone. If you want to go far, go together. So, what does it take to lead? Not a title. Not a big speech. It's the small things, done every single day. Show up. Join the Zoom calls and the presentations. And don't join alone: invite your team, every time. When there's a live event near you, don't go alone. Go with your team. Sit together, learn together, grow together. Support each other. Attend the trainings. Always be on time. And lead by example. You can't expect your team to do what you don't do yourself. They won't do what you say. They'll do what you do. If you know TikTok, go live. Explain what Parity Arbitrage is, and how it works. Teach more people. Some will join you. Some won't. Some will join, and do nothing. Some will join, and do something. And some will join, and build with you. Those are the ones you're looking for. Ten strong partners, with big dreams. People who are sick and tired of being sick and tired. Hungry for the next level. Ready to change their family's financial story. The ones whose salary runs out before the month does. Who want to give their children what they never had. Who want to look after the parents who looked after them. The ones who have carried a dream for ten, twenty years, still waiting for the right vehicle. You don't need a hundred people. You need ten. Running with you, side by side. Each one, teaching their ten to do the same. If you've been waiting for your vehicle, here it is. Where it takes you is up to you, and your ten. This is an example, not a promise: real teams grow at their own pace, and daily income varies. But now you see why builders build. Sleep on that. If you can. Your ten starts today. Tap any gold Join button, register, and fund your account with at least one thousand dollars. Then teach your ten to do the same.",
   tags=['Parity Arbitrage compensation plan', 'Parity compensation plan explained', 'Parity referral bonus', 'Parity 3 levels 9% 4% 2%',
         'Parity Arbitrage commissions', 'Parity Arbitrage team building', 'Parity Arbitrage leadership', 'Parity Arbitrage'],
   moments=[[0, "Ten people: how 10 becomes 1,110"], [21, "The plan: 9%, 4% and 2%, paid daily"], [33, "From daily earnings, never deposits; the $1,000 rule"], [43, "The example: Parity's own $100 number"], [56, "Level 1: 10 people, $90 a day"], [68, "A candle lights ten"], [76, "Level 2: 100 people, $400 a day"], [90, "Level 3: 1,000 people, $2,000 a day"], [104, "The smallest percentage, the biggest number"], [111, "All together: $2,490 a day from a team of 1,110"], [125, "The secret is teaching: each one, teach ten"], [142, "What does it take to lead?"], [151, "Show up: Zoom calls and presentations, with your team"], [159, "Live events: don't go alone"], [173, "Lead by example"], [183, "Go live and teach more people"], [191, "Some will, some won't, some will build with you"], [208, "Who are your 10?"], [234, "You don't need 100 people. You need 10."], [251, "An example, not a promise"]])
# Parity explainer 3 (MTG, 19 Dec 2026: "identify ... a section ... on my Parity page ... explain that section even much better through a video ...
# Papi ... react"): "Why Now", the section video for 03 Why Now, Leo narrating, Papi reacting without a word. One cut: this page and builders' copies
# alike (no MTG, no address: "tap any gold Join button"). Kit: tools/parity-explainers/ep03/. It plays in the pop-up phone from the card at the top of 03.
VIDEOS['whynow'] = dict(file='parity-arbitrage-why-now-founder-ceo-jd-osorio-9x16.mp4', hd='parity-arbitrage-why-now-founder-ceo-jd-osorio-9x16-1080p.mp4', d='2:32', iso='PT2M32S', sec=152, o='v', by='mtg',
   poster='/parity/img/parity-arbitrage-why-now-founder-ceo-jd-osorio-poster.webp', up='2026-12-19T12:00:00+02:00', anchor='#now',
   t='Why Now?', bar='Parity · Why Now',
   name='Who is the founder and CEO of Parity Arbitrage? JD Osorio, prediction market growth in 2026, and why now (2:32)',
   desc=("A 2 minute explainer of Parity's Why Now: monthly prediction market volume grew from $27 billion in January 2026 to $79.5 billion in "
         "September (face value, not deposits, revenue or profits), daily activity up 24 times, traders up 10 times, Bernstein's $10 trillion "
         "forecast for 2035 (not a promise), founder JD Osorio and Parity's story so far, and the pre-launch start at $1,000, expected to rise."),
   transcript="Twenty seven billion dollars in January. Seventy nine and a half billion in September. That's one month of prediction market trading, then and now: nearly three times bigger, in nine months. Let's unpack what's behind it, who's behind Parity, and why now matters. First, what that number means. It's volume: the face value of every contract traded. Like adding up the price printed on every ticket at a concert. A big number, but not money in anyone's pocket. Not deposits, revenue or profits. Now, the growth. Daily activity is up twenty four times: from ninety nine million contracts a day, to two point four billion. Like your phone going from one message an hour, to twenty four. Traders are up ten times: from six hundred and sixty thousand, to six point eight million. From a few packed stadiums, to a whole city. Why does that matter? More activity can create more price differences between platforms. More gaps for Parity to find. And looking ahead, Bernstein forecasts ten trillion dollars a year by twenty thirty five. A forecast, not a promise. So, who's behind Parity? Founder JD Osorio, a mechanical engineer and technology entrepreneur. Parity says he worked with Binance as a technology contractor. He started building Parity in March. In August, the team traded its own capital first, like a chef tasting the dish before serving guests. And in October, Parity opened to members. Which brings us to now: pre-launch. The minimum to start is one thousand dollars, and Parity's materials say it's expected to rise, to between five and ten thousand. Early-bird pricing, in plain words. Next: the Parity Panama Leaders Summit in January, for qualifying members. Then the official launch, expected around mid February. A booming market. A team that tested first. An early start. Take your time with this page. When you're ready, tap any gold Join button, register, and create your account. Then fund it with a minimum of one thousand dollars, and claim your early place.",
   tags=['Parity Arbitrage founder', 'Parity Arbitrage CEO', 'JD Osorio', 'who is behind Parity Arbitrage', 'prediction market growth', 'prediction market volume 2026', 'Parity Arbitrage',
         'Parity Panama Leaders Summit', 'Parity minimum deposit'],
   moments=[(0, '$27 billion to $79.5 billion a month'), (20, 'What volume means: face value, not money in a pocket'), (37, 'Daily activity up 24 times'), (51, 'Traders up 10 times'), (61, 'More activity, more gaps for Parity to find'), (70, 'The $10 trillion forecast (Bernstein)'), (79, "Who's behind Parity Arbitrage: founder and CEO JD Osorio"), (105, 'Now: pre-launch, $1,000 to start'), (120, 'The Panama Leaders Summit and the launch')])
# Parity explainer 5, "This Is Not Crypto Trading" (Leo narrating, Papi asking and acting; kit tools/parity-explainers/ep05/; MTG, 19 Dec 2026: "this
# video is perfect for the 'Let's Be Clear: This Is Not Crypto Trading', make a version with the CTA of a video that goes to my website ... Put it live"):
# section 02 in pictures, the crystal ball against the measuring tape. Its own cut for this page ("Keep scrolling ... tap any gold Join button", the
# page's sections scrolling past on the end card, no address); builders' copies play the same cut (nothing of MTG in it).
VIDEOS['diff'] = dict(file='is-parity-arbitrage-crypto-trading-9x16.mp4', hd='is-parity-arbitrage-crypto-trading-9x16-1080p.mp4', d='2:45', iso='PT2M45S', sec=165, o='v', by='mtg',
   poster='/parity/img/is-parity-arbitrage-crypto-trading-poster.webp', up='2026-12-19T23:30:00+02:00', anchor='#diff',
   t='Is Parity Crypto Trading?', bar='Parity · Not Crypto Trading',
   name='Is Parity Arbitrage crypto trading? Prediction market arbitrage vs crypto trading, the crystal ball and the measuring tape (2:45)',
   desc=("No. Crypto trading is a crystal ball: will the price go up or down? You buy and hope, one bad headline can sink it, and fear and greed take "
         "the wheel. Prediction market arbitrage is a measuring tape: the same question priced differently on two platforms, YES at 44 cents plus NO "
         "at 53 cents is 97 cents for a pair where one side settles at $1.00, a 3 cent gap measured, not guessed. Gaps can close in milliseconds, so "
         "Parity's technology watches prices around the clock and checks every gap first: trading costs, liquidity, settlement rules and execution "
         "risk. Nothing is guaranteed, and every method has its risks."),
   transcript="Wait... isn't this just crypto trading? Short answer, Papi: no. And once you see the difference, you can't unsee it. Picture two tools: a crystal ball, and a measuring tape. One guesses. One measures. Guess which one Parity uses. Crypto trading is the crystal ball. Will the price go up, or down? You buy, and hope you guessed right. Then one bad headline, and your position is underwater. So you stay glued to the screen. Charts at breakfast. News at midnight. Hype in every group chat. And emotions take the wheel. Fear sells low. Greed buys high. Now, put the crystal ball down, and pick up the measuring tape. Take a question on a prediction market: will the new bridge open this year? Two sides, YES, or NO. When it is decided, the right side settles at $1.00. Platform A sells YES for 44 cents. Platform B sells NO for 53 cents. Together: 97 cents, for $1.00 at the end. That's a 3 cent gap. Nobody guessed. It was measured. Bridge opens or not, one side settles at a dollar. Maths, not opinion. But here's the catch: gaps like that can close in milliseconds. By the time you unlock your phone, it's gone. That's why Parity uses technology that watches prices around the clock, while you live your life. And before it acts, every gap goes through a checklist, like a pilot before take off. Trading costs? Checked. Enough liquidity? Checked. Same settlement rules on both platforms? Checked. Execution risk? Checked. One box fails? No go. So, side by side: the crystal ball guesses the future. The measuring tape measures a gap that's already there. Or, as Parity puts it: we're not trying to predict the future. We're identifying inefficiencies in how markets price it. Nothing is guaranteed, and every method has its risks. But now you know: this isn't crypto trading. So which one were you using? The crystal ball, or the tape? Want the full picture? Keep scrolling: it's all explained, step by step, right here on this page. And when you're ready, tap any gold Join button to register and create your account.",
   tags=['is Parity crypto trading', 'Parity Arbitrage vs crypto trading', 'prediction market arbitrage vs crypto trading', 'prediction market arbitrage',
         'what is arbitrage', 'Parity Arbitrage', 'Parity Club', 'crypto trading'],
   moments=[[0, "Is Parity just crypto trading?"], [10, "Two tools: the crystal ball and the measuring tape"], [19, "Crypto trading: guessing up or down"], [27, "One bad headline, underwater"], [31, "Glued to the screen"], [39, "Fear sells low, greed buys high"], [50, "A prediction market question: the new bridge"], [61, "YES 44 cents + NO 53 cents = 97 cents"], [73, "The 3 cent gap, measured, not guessed"], [78, "Maths, not opinion"], [85, "Gaps close in milliseconds"], [92, "Technology watching prices around the clock"], [100, "The pre-flight checklist: costs, liquidity, settlement rules, execution risk"], [119, "Crypto trading vs prediction market arbitrage, side by side"], [127, "Parity's own words"], [137, "Now you know: this isn't crypto trading"]])
# Parity explainer 6, "Your First Week With Parity" (Leo narrating, Papi asking and acting; kit tools/parity-explainers/ep06/; MTG, 20 Dec 2026: "I like this
# video so much, and I want it to be on my website ... the only thing that needs to change ... is the call to action", then "Put it live on my Parity page"):
# the 3 steps, the terms and the timing as one week. Its own cut for this page ("Every step is right here on this page ... tap any gold Join button", the
# page's sections scrolling past on the end card, no address); builders' copies play the same cut (nothing of MTG in it).
VIDEOS['week'] = dict(file='how-to-start-parity-arbitrage-first-week-9x16.mp4', hd='how-to-start-parity-arbitrage-first-week-9x16-1080p.mp4', d='3:00', iso='PT3M', sec=180, o='v', by='mtg',
   poster='/parity/img/how-to-start-parity-arbitrage-first-week-poster.webp', up='2026-12-20T16:00:00+02:00', anchor='#start',
   t='Your First Week With Parity', bar='Parity · Your First Week',
   name='How to start with Parity Arbitrage: your first week step by step, deposits, proof of payment, when trading starts, withdrawals and the 90-day hold (3:00)',
   desc=("Your first week with Parity Arbitrage, step by step. Your invitation: a free account, no joining fee, no monthly fee. A second lock: two-factor "
         "authentication with Google Authenticator, needed before any withdrawal. Add funds under Funds: USDT or USDC on ERC20 or BEP20, no deposit fee, "
         "$1,000 to start, expected to rise to $5,000 to $10,000; already funded, add more from $250. Then your proof of payment: Amount sent / to send, the Transaction hash, Submit payment for "
         "verification. When your deposit starts trading: posted to your dashboard, trades the day after, results the day after that, with a 7 PM Panama time "
         "cutoff. Posted profits are added back automatically. Withdrawals from $20, in up to 48 hours with a 1% fee, and a 90-day hold with an extra 5% early. "
         "Nothing is guaranteed."),
   transcript="Okay, I'm in! So... what happens next? Great question, Papi. Let's walk through your first week with Parity, step by step. No surprises. Step one: your invitation. Parity joins by personal invitation only. Tap the link of the person who invited you, and create your account. It's free: no joining fee, no monthly fee. Step two: a second lock. Turn on two-factor authentication, with Google Authenticator. Parity needs it before any withdrawal. Step three: add funds. In your dashboard, tap Funds, and send USDT or USDC, both digital dollars, on ERC20, or BEP20. There's no deposit fee. The minimum to start is $1,000, and it's expected to rise to between $5,000 and $10,000. Already funded? You can add more, from $250. Then, the step people forget: your proof of payment. Fill in the amount you sent, paste your transaction hash, the receipt number from your wallet, and tap Submit payment for verification. Keep that receipt, and never pay twice while it's being checked. Wait... so when does my deposit start trading? Think of it like a parcel: dispatched, in transit, delivered. Parity has three stages too: posted, trades, and results. Your deposit is posted to your dashboard. It trades the day after. And the results are reported the day after that. And like a courier, there's a daily cutoff: 7 PM, Panama time. Send before 7, and it's generally posted the same day. After 7, usually the next day. Sent on Monday afternoon? Posted Monday. Trading Tuesday. Results on Wednesday. And any profits that are posted are added back automatically, to trade the next day. Taking funds out? Withdrawals start from $20. They are processed in up to 48 hours, with a 1% fee. Each deposit has a 90-day hold. Take trading funds out earlier, and there's an extra 5%. After 90 days, no early charge. Clear rules, up front. So, your first week: invitation, second lock, funds, proof. Then posted, trades, results. 7 stops, and no surprises. Nothing is guaranteed, and results go up and down. But now you know exactly how it works. Ready for day one? Every step is right here on this page, with videos to help. When you're ready, tap any gold Join button to register and create your account.",
   tags=['how to start Parity Arbitrage', 'how to join Parity Arbitrage', 'Parity Arbitrage deposit', 'Parity Arbitrage minimum deposit', 'Parity Arbitrage proof of payment',
         'Parity Arbitrage withdrawal', 'Parity Arbitrage 90 day hold', 'when does Parity start trading', 'Parity Arbitrage', 'Parity Club'],
   moments=[[0, "Okay, I'm in! What happens next?"], [5, "Your first week, step by step"], [12, "Step 1: your invitation, free to join"], [26, "Step 2: a second lock, two-factor authentication"], [36, "Step 3: add funds, USDT or USDC on ERC20 or BEP20"], [50, "$1,000 to start, expected to rise to $5,000 to $10,000"], [58, "Already funded? Add more from $250"], [63, "The step people forget: your proof of payment"], [80, "When does my deposit start trading?"], [83, "Posted, trades, results: like a parcel"], [101, "The daily cutoff: 7 PM Panama time"], [113, "Example: sent on Monday afternoon"], [120, "Profits added back automatically"], [126, "Withdrawals: from $20, up to 48 hours, 1% fee"], [134, "The 90-day hold"], [147, "Recap: 7 stops, no surprises"], [158, "Now you know exactly how it works"]])
# The copies of this page for other builders (MTG, 20 Dec 2026: "create a template for the copies of my clients ... all the videos, and get updated
# MTG's real $1,000 deposit (20 Dec 2026: his narrated screen recording, "make it so that it's not this long ... just goes through to the point and shows
# them exactly how to do what I'm doing ... be very very careful because the transactions are not reversible ... be very patient", then his screenshots of
# the credited $1,000; "Put it live on my Parity page"): tools/parity-deposit/ (his real screens, masked, his V3 voice). It plays in the pop-up phone from
# step 3, the eligibility card and the deposits FAQ. Like the other tutorials it ends "Questions? Message me on WhatsApp, from mtgtribe.com/parity".
VIDEOS['deposit'] = dict(file='how-to-deposit-on-parity-arbitrage-from-binance.mp4', hd='how-to-deposit-on-parity-arbitrage-from-binance-1080p.mp4', d='4:10', iso='PT4M10S', sec=250,
   o='v', by='mtg', poster='/parity/img/how-to-deposit-on-parity-arbitrage-from-binance-poster.webp', up='2026-12-20T20:00:00+02:00', anchor='#start',
   t='How To Deposit On Parity', bar='Parity · Deposit From Binance',
   name='How to deposit on Parity Arbitrage from Binance: USDT on BEP20, your deposit address, the network fee and your proof of payment, step by step (4:10)',
   desc=("MTG's real $1,000 deposit, step by step. On Parity: tap Add funds or Funds, choose USDT on BNB Smart Chain (BEP20), read the deposit "
         "conditions, Accept & Continue, and copy your own deposit address. In Binance: Send, Withdraw Asset, paste the address, choose the same network "
         "(BSC), and send $1,001, because Binance takes its network fee out of the amount. Then copy the transaction ID (TxID) and submit your proof of "
         "payment on Parity. Plus the verified deposit, and what happens next: posted, trades, results, and the 7 PM Panama time cutoff. Adding more later? Once you are funded, additional deposits start at $250, with the same steps."),
   transcript="Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video. Well done on opening your Parity account. Now, let's fund it together, just like I funded mine. Sending crypto is like posting a letter with no return address: once it's sent, it can't be called back. So we check everything twice. In this video, you'll get your Parity deposit address, send your USDT from Binance, and submit your proof of payment. Take your time. You can pause any step and follow along with me. Step 1. On your Parity dashboard, tap Add funds, or Funds at the bottom. Every deposit is checked before it's credited, so allow up to 24 hours. Step 2. Choose your coin and network. I'm sending USDT on BNB Smart Chain, BEP20. The golden rule: send only the selected token, on the selected network. Sending from your own wallet? Keep a little ETH on ERC20, or BNB on BEP20, for the network fee. Step 3. Tap Click here to deposit and view QR, and take a minute to read the conditions. They matter. Enter the amount you'll deposit, tick the box, and tap Accept & Continue. Step 4. Your QR code and your own deposit address appear. Tap Copy address. Check the first and last few characters. And never copy an address from a video: always use your own. Step 5. Open the wallet you're sending from. Any wallet that sends USDT works. In Binance: Send, then Withdraw Asset. Paste your Parity address, and check those characters again. Step 6. Choose the same network you chose on Parity. For me, that's BSC. Then tap Next. Step 7. Binance takes its fee out of the amount, so $1,000 would arrive as $999.99. That's why I send $1,001. A Web3 wallet adds the fee on top instead. Step 8. Tap Withdraw, answer Binance's questions honestly, tick the declaration, and tap Submit. Now check the amount, the network, and the address one last time. Then slide to confirm, and enter your security codes. Your withdrawal is processing. Binance can take a few minutes, so be patient. Step 9. When it's done, copy the transaction ID from your Binance History, or from Binance's email. It starts with 0x, and on Binance, it's called TxID. And it's not a password, so it's safe to share. Step 10. Back on Parity, fill in Amount sent, paste your transaction hash, and check its last few characters. Then tap Submit payment for verification. Payment submitted! Your dashboard now shows one pending deposit, while Parity checks it. Two smart habits: keep your payment receipt, and while verification is pending, don't send a second payment. And here it is: verified, and my trading total shows $1,000. So, what happens next? Your deposit is posted, it trades the day after, and its results are reported the day after that. Send before 7 PM Panama time, and it's generally posted the same day. And until your first results arrive, your daily report says Awaiting first report. That's normal. Adding more later? Once you're funded, additional deposits start at $250. The steps are exactly the same. Let's recap. You learned how to get your Parity deposit address, send your USDT on the right network, and submit your proof of payment. Questions? Message me on WhatsApp, from mtgtribe.com/parity. This video is for every team, so feel free to share it. We learn best when we teach others. It pays to pay attention, and take action. This is education, not financial advice, so always do your own research. Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect, and I'll see you in the next one.",
   tags=['How to deposit on Parity', 'Parity Arbitrage deposit', 'Parity deposit from Binance', 'USDT BEP20 deposit', 'Binance withdraw USDT',
         'Parity proof of payment', 'TxID', 'Parity Club'],
   moments=[[0, "Hi, and well done on opening your Parity account"], [12, "Crypto can't be called back: check everything twice"], [20, "In this video: 3 simple moves"], [31, "Step 1: Add funds, or Funds"], [42, "Step 2: USDT on BNB Smart Chain (BEP20)"], [50, "The golden rule: the right token, the right network"], [63, "Step 3: Read the conditions, Accept & Continue"], [77, "Step 4: Copy your own deposit address"], [83, "Check the first and last characters"], [89, "Step 5: Binance, Send, Withdraw Asset"], [102, "Step 6: The same network, BSC"], [110, "Step 7: Why I send $1,001"], [122, "Step 8: Withdraw, confirm, security codes"], [139, "Be patient: Withdrawal Processing"], [144, "Step 9: Copy the transaction ID (TxID)"], [158, "Step 10: Submit your proof of payment"], [170, "Pending deposit, and two smart habits"], [181, "Verified: a $1,000 trading total"], [187, "What happens next: posted, trades, results"], [194, "The 7 PM Panama time cutoff"], [205, "Adding more later: from $250"], [213, "Recap"]])
# accordingly when I update my original page ... on my step-by-step tutorial videos, which are using my voice ... remove my theme music ... my
# branding ... my signature ... They must contact the person who shared Parity with them"). parity/_build/copykit.py builds every copy from this
# page with each video below swapped for its copy cut; build.py rebuilds the hosted copies (parity/_build/clients/) every time it runs.
# Every video on this page is in CLEAN (nothing of MTG in it: it plays on the copies as it is) or in COPY (the cut the copies play: no MTG name,
# voice introduction, theme song, signature, address or socials; questions go to the person who shared Parity). A new video in neither stops the
# copies from building until its copy cut exists (MTG's voice tutorials: tools/parity-copies/client_cut.py; Leo's explainers: the neutral cut).
CLEAN = {'explainer', 'whynow', 'diff', 'week'}
COPY = {
 'twofa': dict(file='parity-arbitrage-2fa-setup-client.mp4', hd='parity-arbitrage-2fa-setup-client-1080p.mp4', d='2:28', iso='PT2M28S', sec=148,
               poster='/parity/img/parity-arbitrage-2fa-setup-client-poster.webp'),
 'proof': dict(file='parity-arbitrage-proof-of-payment-client.mp4', hd='parity-arbitrage-proof-of-payment-client-1080p.mp4', d='2:04', iso='PT2M4S', sec=124,
               poster='/parity/img/parity-arbitrage-proof-of-payment-client-poster.webp'),
 'deposit': dict(file='parity-arbitrage-deposit-tutorial-client.mp4', hd='parity-arbitrage-deposit-tutorial-client-1080p.mp4', d='4:03', iso='PT4M3S', sec=243,
                 poster='/parity/img/parity-arbitrage-deposit-tutorial-client-poster.webp'),
 'game': dict(file='parity-everybody-sees-the-game-9x16-720p.mp4', hd='parity-everybody-sees-the-game-9x16.mp4', d='1:57', iso='PT1M57S', sec=117),
 'predict': dict(file='parity-what-is-a-prediction-market-9x16-720p.mp4', hd='parity-what-is-a-prediction-market-9x16.mp4', d='2:56', iso='PT2M56S', sec=176),
 'plan': dict(file='parity-arbitrage-compensation-plan-9x16-720p.mp4', hd='parity-arbitrage-compensation-plan-9x16.mp4', d='4:43', iso='PT4M43S', sec=283),
}
COVER = '/parity/img/parity-arbitrage-explained-cover-{}.webp'
POSTER = '/parity/img/parity-arbitrage-2fa-setup-poster.webp'
poster = lambda v: v.get('poster', POSTER)

def bar(left, dur):
    return ('<div class="pl-bar"><span class="pl-l"><span class="pl-tx">' + esc(left) + '</span><button type="button" class="pl-b pl-max" data-pl-max aria-label="Full Screen">'
            '<svg class="ic i-max" aria-hidden="true" focusable="false"><use href="#i-max"/></svg><svg class="ic i-min" aria-hidden="true" focusable="false"><use href="#i-min"/></svg>'
            '<span class="t t-max">Full Screen</span><span class="t t-min">Exit Full Screen</span></button></span><i class="pl-cam" aria-hidden="true"></i>'
            '<span class="pl-r"><span class="pl-tx">' + esc(dur) + '</span><button type="button" class="pl-b pl-x" data-pl-x aria-label="Close the video"><span class="t">Close</span>'
            '<svg class="ic" aria-hidden="true" focusable="false"><use href="#i-x"/></svg></button></span></div>')

def hero_video():
    v = VIDEOS['explainer']
    s640, s768, s960, s1280 = (COVER.format(w) for w in (640, 768, 960, 1280))
    img = (f'<img src="{a(s640)}" srcset="{a(s640)} 640w, {a(s768)} 768w, {a(s960)} 960w, {a(s1280)} 1280w" sizes="(max-width:660px) 92vw, 620px" width="1280" height="720" '
           'loading="eager" fetchpriority="high" decoding="async" alt="Parity Arbitrage explained: same event, two prices. Platform A YES 41 cents, Platform B NO 55 cents, together 96 cents, pays $1.00, the gap is 4 cents">')
    btn = (f'<button type="button" class="vplay pulse" data-code="explainer" data-src="{med(v["file"])}" data-src-hd="{med(v["hd"])}"{lite_attr(v["file"])} '
           f'aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}"><span class="pbtn">{ic("pf")}</span></button>')
    return (f'<figure class="vid mtgp" id="v-explainer"><div class="pl pl-h"><div class="pl-dev">{bar(v["bar"], v["d"])}<div class="pl-scr">{img}{btn}</div></div>'
            '<i class="pl-deck" aria-hidden="true"><i></i></i></div></figure>')

def game_video():
    v = VIDEOS['game']
    s640, s768, s960, s1280 = (v['cover'].format(w) for w in (640, 768, 960, 1280))
    img = (f'<img src="{a(s640)}" srcset="{a(s640)} 640w, {a(s768)} 768w, {a(s960)} 960w, {a(s1280)} 1280w" sizes="(max-width:700px) 86vw, 620px" width="1280" height="720" '
           'loading="lazy" decoding="async" alt="Everybody sees the game, not everybody sees the market: the ball frozen over the rim at 0.0, '
           'Papi with his popcorn, YES 41 cents and NO 55 cents, together 96 cents, pays $1.00">')
    btn = (f'<button type="button" class="vplay pulse" data-play="game" '   # vertical: the laptop cover opens the pop-up phone (standing rule, 17 Nov 2026)
           f'aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}"><span class="pbtn">{ic("pf")}</span></button>')
    return (f'<figure class="vid mtgp" id="v-game"><div class="pl pl-h"><div class="pl-dev">{bar(v["bar"], v["d"])}<div class="pl-scr">{img}{btn}</div></div>'
            '<i class="pl-deck" aria-hidden="true"><i></i></i></div></figure>')

# ------------------------------------------------------------------ words
TITLE = 'Parity Arbitrage: Join Parity Club With MTG ($1,000 To Start)'
DESC = ('What is Parity Arbitrage (Parity Club)? AI built to spot price gaps between prediction markets like Polymarket and Kalshi. '
        'Not crypto trading. $1,000 to start.')
assert len(DESC) <= 160, len(DESC)                         # search shows about 160 characters (21 Dec 2026 audit)
# Search and AI search (MTG, 15 Dec 2026: "make sure it's optimised for search engines discovery plus AI search results ... Don't change
# anything on the front end"): the phrases people type about Parity. Head tags and structured data only; the page itself stays as approved.
KEYWORDS = ['Parity Arbitrage', 'Parity Club', 'parity.club', 'what is Parity Arbitrage', 'how does Parity Arbitrage work', 'how to join Parity Arbitrage',
            'Parity Arbitrage sign up', 'Parity Arbitrage invitation link', 'Parity Arbitrage minimum deposit', 'Parity Arbitrage $1,000',
            'Parity Arbitrage withdrawal', 'Parity Arbitrage fees', 'Parity Arbitrage USDT deposit', 'Parity deposit verification', 'Parity transaction hash', 'Parity proof of payment', 'Parity Arbitrage 90 day hold',
            'prediction market arbitrage vs crypto trading', 'Parity Arbitrage $10,000', 'Parity Arbitrage compensation plan', 'Parity commission eligibility', 'Parity deposit posting time', 'Parity trading cycle', 'Parity 7 PM cutoff', 'Parity Panama time', 'when do Parity results post', 'Parity automatic compounding', 'Parity minimum trading balance', 'Parity referral commission requirements', 'Parity comp plan', 'Parity referral bonus', 'Parity Arbitrage 2FA', 'Parity Arbitrage login', 'what is a prediction market', 'prediction markets explained', 'parity.club account', 'Parity Arbitrage $5,000', 'Parity Panama Leaders Summit', 'prediction market arbitrage', 'Polymarket Kalshi arbitrage',
            'AI arbitrage platform', 'cross-platform arbitrage', 'JD Osorio', 'Eduardo Castillo', 'who is behind Parity Arbitrage', 'Parity Arbitrage founder', 'Parity Arbitrage CEO', 'Parity Arbitrage founder and CEO', 'Parity Arbitrage owner', 'who owns Parity Arbitrage', 'JD Osorio Parity Arbitrage', 'Parity Club founder', 'Parity Arbitrage CTO',
            'prediction market growth 2026', 'prediction market volume', 'is Parity Arbitrage legit', 'Parity Arbitrage review', 'Parity Arbitrage legit or not',
            'do I have to recruit Parity', 'how to buy USDT for Parity', 'MTG']
# the link preview's words (MTG, 22 Dec 2026: the "Watches The Gap" version; tools/parity/covers.py OG draws its picture)
OG_T = 'Everyone Watches The Game. Parity Watches The Gap.'
OG_D = 'AI that spots price gaps between prediction markets. Not crypto trading. $1,000 to start, by invitation. See how it works in 2 minutes.'

# The sample prices on the tape come from the ticker in Parity's own video (labelled as samples on the page)
TAPE = [('S&amp;P 500 &gt; 7,400', '47&cent;', 'up', '0.8'), ('NBA FINALS · GAME 7', '71&cent;', 'up', '3.1'), ('CPI &ge; 3.0% · JAN', '38&cent;', 'dn', '1.4'),
        ('UK ELECTION TURNOUT', '55&cent;', 'up', '0.1'), ('OIL &gt; $80 · Q1', '29&cent;', 'dn', '2.3'), ('EPL WINNER', '34&cent;', 'up', '2.0'),
        ('GOLD &gt; $3K', '66&cent;', 'up', '1.2'), ('RATE HIKE · DEC', '5&cent;', 'dn', '0.1')]

# The terms, up front (MTG, 15 Dec 2026: "make my page more compelling, more clearer ... optimised for conversions and rankings", from Parity's
# program materials in his screenshots). Never the program's daily payout range (1.2% to 2.3%): a return figure, like the ROI.
# A fourth value 'new' puts the small gold New badge on a tile (the two terms Parity changed on 21 Dec 2026).
TERMS = [('gift', 'Free Account', 'No joining fee and no monthly fee. Creating your account costs nothing.'),
         ('wallet', 'USDT Or USDC', 'Deposit on ERC20 or BEP20, with no deposit fee.'),
         ('trend', f'{MIN} To Start, For Now', f'Your first deposit. The minimum is expected to rise to {RISE}.'),
         ('plus', f'Add More From {ADD_MIN}', f'Already funded? Additional deposits now start at {ADD_MIN}.', 'new'),
         ('clock', f'Withdraw From {WD_MIN}', f'The minimum withdrawal is {WD_MIN}, in every withdrawal category. Processed in up to 48 hours, with a 1% fee.', 'new'),
         ('hourglass', 'A 90-Day Hold', 'From each deposit. Taking trading funds out early costs an extra 5% (6% in total); after 90 days, no early charge.'),
         ('coins', 'Commissions Any Time', f'No 90-day rule on commissions. The {WD_MIN} minimum withdrawal applies.')]
# This is not crypto trading (the same screenshots, in our own words)
VS_NO = ['You bet on direction: up or down, you are guessing.', 'One bad headline can put your position underwater.',
         'You stay glued to charts, news and hype.', 'Emotions run the account: fear sells low, greed buys high.']
VS_YES = ["You don't predict the outcome: you target the <b>price gap</b> between platforms.",
          'Both sides of the same event, priced differently: <b>maths, not opinion</b>.',
          'Hands-off: technology watches prices around the clock, because gaps vanish in milliseconds.',
          'Every opportunity is checked for costs, liquidity and execution risk first.']

# The compensation plan (MTG, 15 Dec 2026: "a small, compelling Compensation Plan section for those who are interested in building, which is
# optional"), from Parity's own plan: 3 levels on the referrals' daily income, paid daily; recruiting optional; commissions need a $1,000
# trading balance in your own account (Parity's notice, 17 Dec 2026). Parity's own arithmetic example ($100 of daily income at 9% = $9) is labelled as an example, never a promise.
LEVELS = [(1, '9%', 9, 'People you invite directly'), (2, '4%', 4, 'People your Level 1 invites'), (3, '2%', 2, 'People your Level 2 invites')]

# Proof of payment (MTG, 15 Dec 2026: "the members know that they must submit their proof of payment like that"), Parity's exact labels in **.
# Step 3, its FAQ answer and the HowTo all read these, so they always say the same thing.
PROOF_LEAD = 'Parity credits your deposit once it has checked your payment.'
PROOF_STEPS = ['Accept the deposit conditions with the wallet access button, then send your USDT or USDC.',
               'Fill in **Amount sent / to send**, and paste your **Transaction hash**.',
               'Tap **Submit payment for verification**. Done.']
PROOF_HASH = ("**Transaction hash:** your payment's receipt number. Copy it from your wallet or exchange after you send: "
              'on ERC20 and BEP20 it starts with 0x (Binance calls it TxID).')
PROOF_KEEP = 'Keep your payment receipt, and do not send a second payment while verification is pending.'
def plain(t): return t.replace('**', '')
def rich(t): return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(t, quote=False))
PROOF_TEXT = (f'{PROOF_LEAD} Under Funds in your dashboard: ' + ' '.join(f'{i}. {plain(t)}' for i, t in enumerate(PROOF_STEPS, 1))
              + f' {plain(PROOF_HASH)} {PROOF_KEEP}')

# Parity's presentation (MTG's screenshots of the 18 Dec 2026 call, slides "parity / EXPLAINED"): market volume, the prediction market explosion,
# who is behind Parity, the compensation plan. Parity's figures, named as Parity's; notional volume is face value, not deposits, revenue or profits.
VOL = [('Jan', 27), ('Feb', 22.9), ('Mar', 26.6), ('Apr', 30.1), ('May', 31.3), ('Jun', 53.2), ('Jul', 58.2), ('Aug', 52), ('Sep', 79.5)]
GROWTH = [('24.2&times;', 'Daily Trading Activity', '99.4 million to 2.41 billion contracts a day'),
          ('10.3&times;', 'Market Participation', '660,000 to 6.8 million traders'),
          ('+65.6%', 'Quarterly Volume Growth', 'Q3 2026 against Q2 2026')]
STORY = [('Mar 2026', 'Development Begins', 'JD Osorio began developing Parity.'),
         ('Aug 2026', 'Trading Its Own Capital', 'The team began trading with its own capital first.'),
         ('Oct 2026', 'Open To Members', 'Parity launched its platform for members.')]
FOUNDER = ("JD Osorio is the founder, owner and CEO of Parity Arbitrage: a mechanical engineer and technology entrepreneur who, Parity says, worked with Binance "
           "as a technology contractor. Eduardo Castillo is co-founder and CTO.")

FAQ = [
 ('What is Parity Arbitrage?',
  "An AI-powered platform built to find and act on price gaps between prediction markets, where the same event can be priced differently "
  "from one platform to the next. Parity was founded by JD Osorio (CEO) and Eduardo Castillo (CTO). Its official website is parity.club."),
 ('How does prediction market arbitrage work?',
  "Two platforms can price the same event differently. In Parity's own example, YES costs 41 cents on one platform and NO costs 55 cents on "
  "another: 96 cents together, for a pair that pays $1.00 however the event ends. That 4 cent difference, before costs, is the gap. Parity's AI "
  "is built to find gaps like it, check the trading costs, liquidity and settlement rules, and act before the gap closes. It is an example of "
  "the idea, not a promise of results."),
 ('What is a prediction market?',
  "A market where people buy and sell YES or NO on real questions about the future: elections, sports, the economy, the weather. Each side costs "
  "between 0 and $1.00, the right answer pays $1.00, and the price is the crowd's best guess: YES at 70 cents means about a 70% chance. Kalshi "
  "(regulated in the United States) and Polymarket (built on a blockchain) are the big names today, and the same question can carry different "
  "prices on different platforms. That difference is the gap Parity is built to find."),
 ('Who is the founder and CEO of Parity Arbitrage?',
  FOUNDER + " JD began developing Parity in March 2026, the team began trading with its own capital in August 2026, and Parity launched its "
  "platform for members in October 2026. Panama is the planned jurisdiction of incorporation."),
 ('How big are prediction markets?',
  "Big, and growing fast. Parity's presentation (December 2026) shows monthly trading volume rising from $27 billion in January 2026 to $79.5 "
  "billion in September, over $410 billion traded on CFTC-registered markets alone from January to October 2026, daily activity up 24.2 times "
  "(99.4 million to 2.41 billion contracts a day), traders up 10.3 times (660,000 to 6.8 million) and 65.6% more volume in Q3 than in Q2 2026. "
  "Bernstein forecasts $10 trillion a year by 2035 (a forecast, not guaranteed). Volume here is the contracts' face value, not deposits, revenue "
  "or profits. More activity can create more price differences between platforms: the gaps Parity is built to find."),
 ('How much do I need to start?',
  f"{MIN} today. That is the minimum to get started with Parity during launch, and {ELIG} is also the trading balance Parity asks you to keep in "
  f"your own account to qualify for commissions. Parity's materials say the minimum is expected to rise to {RISE} (no date yet), so starting now means starting at {MIN}. Already funded? Additional deposits start at {ADD_MIN}."),
 ('What are the minimum deposit and withdrawal amounts?',
  f"Your first deposit: {MIN}. Additional deposits, once your account is funded: from {ADD_MIN}. Withdrawals: from {WD_MIN}, in every withdrawal "
  f"category. Parity announced the {ADD_MIN} and {WD_MIN} minimums in its \"More Flexibility\" notice in December 2026, and may change its terms."),
 ('Do I earn commissions just by sharing my link?',
  f"Not on its own. To qualify for commissions generated through your personal referral link, Parity asks you to keep a minimum trading balance "
  f"of {ELIG} in your own Parity account. Registering and sharing your link does not make you eligible by itself. Registered but not funded yet, or "
  f"below {ELIG}? Go to Funds, the Deposit section of your dashboard, when you are ready. Commission eligibility is subject to the club's terms and conditions."),
 ('How do I join Parity?',
  "Parity joins by personal invitation. Tap Join Parity Now: the link opens Parity's sign-up page in a new tab, with MTG as your inviter. "
  f"Creating your account is free (no joining fee, no monthly fee). Then turn on 2FA, tap Funds in your dashboard and deposit ({MIN} to start), then submit your proof of payment."),
 ('How do deposits and withdrawals work?',
  "Deposit USDT or USDC on ERC20 or BEP20, with no deposit fee, under Funds in your dashboard. Then submit your proof of payment on the same page: "
  f"fill in Amount sent / to send and your Transaction hash, and tap Submit payment for verification. Your first deposit is {MIN} or more; once you are funded, "
  f"additional deposits start at {ADD_MIN}. The minimum withdrawal is {WD_MIN}, in every withdrawal category. Withdrawals are processed in up to 48 hours, with a 1% fee. Each deposit has a "
  "90-day hold: taking trading funds out in that window costs an extra 5% (6% in total), and after 90 days there is no early charge. "
  f"Commissions can be withdrawn any time, from {WD_MIN}."),
 ('How do I submit my proof of payment?', PROOF_TEXT),
 ('When will my deposit show, and when does it start trading?',
  "Deposits sent before 7 PM Panama time are generally posted to your dashboard the same day; after 7 PM, typically the next day. Posting can take "
  "up to 24 hours, though it is usually much sooner. Funds start trading the day after they are posted, and results, with any resulting profits "
  "available to withdraw, are reported the day after that. Example: a deposit sent at 11 PM on Monday is typically posted on Tuesday, trades on "
  "Wednesday, and its results are reported on Thursday. Trading cycles run from 12:01 AM to 11:59 PM each day, Panama time (UTC-5)."),
 ('I already have an account. Where do I log in?',
  "Tap Log In at the top of this page: it opens your Parity account at parity.club/account in a new tab."),
 ('Is Parity crypto trading?',
  "No. Crypto trading bets on a coin going up or down. Parity does not try to predict who wins: it looks for moments when two prediction "
  "market platforms price the same outcome differently, then checks trading costs, liquidity and settlement rules before it acts."),
 ('How is my account protected?',
  "Two-factor authentication (2FA) with Google Authenticator is required for withdrawals and recommended for logging in. Keep your 8 backup "
  "codes somewhere safe. MTG's step-by-step video shows every tap."),
 ('Are returns guaranteed?',
  "No. Parity says it plainly: trading and arbitrage carry risk, and returns are not guaranteed. Only use money you can comfortably set aside, "
  "and ask MTG anything before you start."),
 ('When does Parity launch?',
  "Parity is in pre-launch until about 15 February 2027, and the platform keeps improving during that time. Its first leaders summit is in "
  "Panama City from 22 to 24 January 2027."),
 ('Can I talk to someone first?',
  "Yes. Message MTG on WhatsApp and he will walk you through it, step by step."),
]
# The sales pass (MTG, 21 Dec 2026, "/ultrasales mtgtribe.com/parity"): the three questions a visitor asks before tapping Join that had no answer,
# then every answer in the order a buyer asks: what it is, the cost, is it legit, can a beginner do it, must I recruit, joining and money, then
# the how-it-works answers. Calm facts only (no critic links, no warnings: MTG, 11 Dec 2026), each one Parity's or MTG's own. The FAQPage
# structured data follows this list.
FAQ += [
 ('Is Parity Arbitrage legit?',
  "Here are the facts. Parity names the people behind it: JD Osorio, founder and CEO (his photo is on this page), and Eduardo Castillo, "
  "co-founder and CTO. Parity says the team traded its own capital first, from August 2026, before it opened the platform to members in October "
  "2026, and that no commissions are paid from member deposits. Withdrawals are protected by 2FA and, under Parity's terms, processed in up to "
  "48 hours. Panama is the planned jurisdiction of incorporation. And MTG made his own $1,000 deposit and shows it on this page, from Binance "
  "to his credited balance. Questions first? MTG is one WhatsApp message away."),
 ("I've never bought crypto. Can I still join?",
  "Yes. Parity takes USDT or USDC, digital dollars (1 USDT is worth about $1), which you can get on an exchange such as Binance. From there, "
  "MTG's real deposit video walks you through it: the network to choose, why $1,001 was sent, the transaction hash and the proof of payment. "
  "Stuck on a step? MTG is one WhatsApp message away."),
 ('Do I have to recruit anyone?',
  "No. Building a team is optional: you can take part without inviting anyone. If you choose to share Parity, the 3-level plan pays referral "
  f"bonuses daily, and commissions need a {ELIG} trading balance in your own account."),
]
FAQ_ORDER = ['What is Parity Arbitrage?', 'How much do I need to start?', 'Is Parity Arbitrage legit?', "I've never bought crypto. Can I still join?",
             'Do I have to recruit anyone?', 'How do I join Parity?', 'How do deposits and withdrawals work?',
             'How does prediction market arbitrage work?', 'What is a prediction market?', 'Is Parity crypto trading?',
             'Who is the founder and CEO of Parity Arbitrage?', 'How big are prediction markets?',
             'What are the minimum deposit and withdrawal amounts?', 'Do I earn commissions just by sharing my link?',
             'How do I submit my proof of payment?', 'When will my deposit show, and when does it start trading?',
             'How is my account protected?', 'Are returns guaranteed?', 'When does Parity launch?',
             'I already have an account. Where do I log in?', 'Can I talk to someone first?']
assert sorted(FAQ_ORDER) == sorted(q for q, _ in FAQ), 'every question in FAQ_ORDER once'
FAQ.sort(key=lambda qa: FAQ_ORDER.index(qa[0]))

# the moving background behind every Parity page (tools/parity/theme/README.md): the still first, the clip after the page has loaded (sky.js)
SKY = ('<div class="sky" aria-hidden="true"><video muted loop playsinline preload="none" disableremoteplayback '
       f'poster="{a("/parity/img/parity-background.webp")}" data-src="{a("/parity/img/parity-background.mp4")}"></video></div>')
# the crowd (MTG, 22 Dec 2026, a private preview until he says yes): the game video's celebration, silent, behind the page. Off unless PARITY_SKY=crowd.
CROWD = os.environ.get('PARITY_SKY') == 'crowd'
SKY_CSS = open(os.path.join(HERE, 'crowd.css')).read() if CROWD else ''
if CROWD:
    cw = lambda n: (f'<div class="cw {n}" style="background-image:url({a(f"/parity/img/crowd-{n}.webp")})"><video muted loop playsinline preload="none" disableremoteplayback tabindex="-1" '
                    f'data-src="{a(f"/parity/img/crowd-{n}.mp4")}"></video></div>')
    SKY = '<div class="sky crowd" aria-hidden="true">' + cw('phone') + cw('left') + cw('right') + '</div>'
def sky_js(): return minjs(open(os.path.join(HERE, 'crowd.js' if CROWD else 'sky.js')).read())
NAVY = '#040b17'                                                  # its top edge: the phone's own bar around the page


def page(readable=False):
    css = open(os.path.join(HERE, 'parity.css')).read() + SKY_CSS
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '', css)
    js = open(os.path.join(HERE, 'parity.js')).read()
    sky = open(os.path.join(HERE, 'crowd.js' if CROWD else 'sky.js')).read()
    if not readable: js, sky = minjs(js), minjs(sky)
    R = f'href="{REF}" target="_blank" rel="sponsored noopener"'                   # MTG, 15 Dec 2026: Join and Log In always open in a new tab
    L = f'href="{LOGIN}" target="_blank" rel="noopener"'
    NT = '<span class="sr"> (opens in a new tab)</span>'
    W = f'href="{esc(WA)}" target="_blank" rel="noopener"'
    mtgv = {k: {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': 'v', 's': med(v['file']), 'h': med(v['hd']), 'p': a(poster(v)),
                **({'l': lite(v['file'])} if lite(v['file']) else {})}
            for k, v in VIDEOS.items() if v['o'] == 'v'}
    vlinks = ' · '.join(f'<a href="/parity/videos/{sl}/">{lb}</a>' for sl, lb in VIDEO_LINKS)
    vmax = max(v for _, v in VOL)
    LAB = ' class="lab"'
    vol_bars = ''.join(f'<li tabindex="0" style="--h:{v / vmax * 100:.1f}%;--k:{k}"{LAB if k in (0, len(VOL) - 1) else ""}><b>${v:g}B</b><i></i><span>{m}</span></li>'
                       for k, (m, v) in enumerate(VOL))
    vol_aria = 'Monthly prediction market trading volume in 2026, in billions of dollars: ' + ', '.join(f'{m} {v:g}' for m, v in VOL) + '.'
    growth = ''.join(f'<div class="gt"><b>{x}</b><p>{t}</p><span>{d}</span></div>' for x, t, d in GROWTH)
    story = ''.join(f'<li class="past"><span class="dot" aria-hidden="true"></span><p class="when">{w}</p><p class="what">{t}</p><p class="how">{h}</p></li>' for w, t, h in STORY)
    tape = ''.join(f'<span class="tk"><b>{n}</b><em>{p}</em><i class="{d}">{"&#9650;" if d == "up" else "&#9660;"}{c}</i></span>' for n, p, d, c in TAPE)
    tiles = [('play', 'Watch The Videos', 'href="/parity/videos/"'), ('scale', 'How It Works', 'href="#how"'), ('zap', 'Not Crypto Trading', 'href="#diff"'),
             ('clock', 'Why Now', 'href="#now"'), ('steps', '3 Simple Steps', 'href="#start"'), ('file', 'The Terms', 'href="#terms"'),
             ('shield', 'Secure With 2FA', 'type="button" data-play="twofa"'), ('receipt', 'Proof Of Payment', 'type="button" data-play="proof"'),
             ('calendar', 'Timing Is Everything', 'href="#timing"'), ('net', 'Comp Plan', 'href="#plan"'), ('coins', 'Who Earns Commissions', 'href="#eligible"'),
             ('help', 'Quick Answers', 'href="#faq"')]
    # MTG, 21 Dec 2026: "The pull-down menu has a button that says 'Watch the video' I want that button to link to a clean video dashboard":
    # the first tile opens the dashboard, mtgtribe.com/parity/videos/ (watch.py). The client copies keep playing the explainer (copykit.py).
    def tile(i, icon, label, attrs):
        tag = 'button' if attrs.startswith('type=') else 'a'
        return f'<{tag} class="dt" {attrs} style="--i:{i}">{ic(icon)}<span>{label}</span></{tag}>'
    drop = ('<nav class="drop" id="drop" aria-label="Menu"><p class="dhead">Parity In 2 Minutes</p>' + ''.join(tile(i, *t) for i, t in enumerate(tiles)) +
            f'<p class="dhead">Take Action</p><a class="da wa" {W} style="--i:9">{wav(34)}<span>WhatsApp MTG</span></a>'
            f'<a class="da li" {L} style="--i:10">{ic("login")}<span>Log In To Parity{NT}</span></a>'
            f'<a class="cta dgo" {R} style="--i:11">Join Parity Now{NT} {ic("arrow", "go")}</a></nav>')
    # App navigation (MTG, 18 Dec 2026): the section strip and the side rail were removed the same day (MTG: "we overdid the navigation ...
    # the top one that pops up once you start scrolling down is too much ... on bigger screens ... it must be at the bottom"). The bottom
    # bar is the navigation on every screen size; the left and right arrow keys stay (parity.js).
    dock = (f'<nav class="dock" aria-label="Quick links"><a href="#top" data-k="top" class="on" aria-current="location">{ic("home")}<span>Home</span></a>'
            f'<a href="#how" data-k="how">{ic("scale")}<span>How</span></a>'
            f'<a class="go" {R} aria-label="Join Parity: opens Parity\'s sign-up page in a new tab"><span class="disc">{ic("userplus")}</span><span>Join</span></a>'
            f'<a href="#start" data-k="start">{ic("steps")}<span>Steps</span></a><a href="#faq" data-k="faq">{ic("help")}<span>FAQ</span></a></nav>')
    game_card = (f''' <div class="game rv" id="game">
  <p class="gk"><span class="clk" aria-hidden="true">0.0</span><b>Everybody Sees The Game. Not Everybody Sees The Market.</b></p>
  <div class="gv">{game_video()}</div>
  <p class="gl">One shot, two prices: see why Parity looks at the gap between the prices, not at the outcome of the game.</p>
  <p class="gq">Let the fans predict the outcome. Let the AI find the inefficiencies.</p>
 </div>
''' if GAME_CARD else '')
    proof_list = ('<ol class="psteps">' + ''.join(f'<li><span class="pn" aria-hidden="true">{l}</span><p>{rich(t)}</p></li>'
                                                for l, t in zip('abc', PROOF_STEPS)) + '</ol>')
    vs_no = ''.join(f'<li>{ic("x")}<span>{t}</span></li>' for t in VS_NO)
    vs_yes = ''.join(f'<li>{ic("check")}<span>{t}</span></li>' for t in VS_YES)
    tracks = ''.join(f'<div class="tmr" style="--r:{r}"><p class="tml"><b>{esc(lab)}</b><small>{esc(sub)}</small></p><ol class="tmd">'
                     + ''.join(f'<li class="{k or "off"}" style="--d:{i}"><span class="dn">{d}</span><span class="dx">{esc(x) if x else "&nbsp;"}</span></li>'
                               if k else f'<li class="off" aria-hidden="true"><span class="dn">{d}</span></li>' for i, (d, k, x) in enumerate(days))
                     + '</ol></div>' for r, (lab, sub, days) in enumerate(TIMING))
    terms = ''.join(f'<li{" class=\"nw\"" if nw else ""}>{ic(i)}<span><b>{esc(t)}{"<em>New</em>" if nw else ""}</b>{esc(x)}</span></li>' for i, t, x, *nw in TERMS)
    levels = ''.join(f'<li class="l{n}"><span class="lnum">{n}</span><span class="lt"><b>Level {n}</b><span>{esc(who)}</span></span>'
                     f'<b class="lpc" data-to="{v}" data-suf="%">{pc}</b><span class="lb" aria-hidden="true"><i style="--w:{v / 9 * 100:.1f}%"></i></span></li>'
                     for n, pc, v, who in LEVELS)
    def answer(q, ans):
        if ans == PROOF_TEXT:
            return (f'<p>{esc(PROOF_LEAD)} Under <b>Funds</b> in your dashboard:</p>{proof_list}'
                    f'<p class="pnote">{ic("hash")}<span>{rich(PROOF_HASH)}</span></p><p class="pnote">{ic("shield")}<span>{esc(PROOF_KEEP)}</span></p>'
                    f'<p><button type="button" class="inl" data-play="proof">{ic("pf")}Watch How ({VIDEOS["proof"]["d"]})</button>')
        return f'<p>{esc(ans)}'
    faq = ''.join(f'<details class="qa rv" name="faq"><summary><span>{esc(q)}</span>{ic("chev")}</summary>{answer(q, ans)}'
                  + (f' <button type="button" class="inl" data-play="twofa">{ic("pf")}Watch The 2FA Video ({VIDEOS["twofa"]["d"]})</button>' if 'every tap' in ans else '')
                  + (f' <button type="button" class="inl" data-play="predict">{ic("pf")}Watch: What Is A Prediction Market? ({VIDEOS["predict"]["d"]})</button>' if q == 'What is a prediction market?' else '')
                  + (f' <button type="button" class="inl" data-play="diff">{ic("pf")}Watch: Is Parity Crypto Trading? ({VIDEOS["diff"]["d"]})</button>' if q == 'Is Parity crypto trading?' else '')
                  + (f' <button type="button" class="inl" data-play="deposit">{ic("pf")}Watch: How To Deposit, Step By Step ({VIDEOS["deposit"]["d"]})</button>' if q in ('How do deposits and withdrawals work?', "I've never bought crypto. Can I still join?") else '')
                  + (f' <button type="button" class="inl" data-play="week">{ic("pf")}Watch: Your First Week With Parity ({VIDEOS["week"]["d"]})</button>' if q.startswith('When will my deposit show') else '')
                  + (f' <a class="inl wa" {W}>{wav(30)}WhatsApp MTG</a>' if q.startswith('Can I talk') else '')
                  + (f' <a class="inl" {L}>{ic("login")}Log In To Parity{NT}</a>' if q.startswith('I already') else '')
                  + '</p></details>' for q, ans in FAQ)
    body = f'''<a class="skip" href="#top">Skip to the page</a>
{SKY}
{SPRITE}
<div class="appbar" id="appbar">
<header class="top">
 <a class="brand" href="#top" aria-label="Parity Arbitrage, back to the top">{mark()}<span class="bn">Parity</span><span class="bt">Arbitrage</span></a>
 <div class="tr"><span class="inv">{face(40)}<span class="it">Invited By </span><b>MTG</b></span><a class="login" {L}>{ic("login")}<span>Log In</span>{NT}</a><button class="menu-b" type="button" aria-label="Menu" aria-expanded="false" aria-controls="drop">{ic("menu", "i-open")}{ic("x", "i-close")}</button></div>
</header>
</div>
{drop}
{dock}

<main id="main">
<section class="hero" id="top">
 <p class="tag"><i aria-hidden="true"></i>Pre-Launch · By Invitation</p>
 <h1><span class="sr">Parity Arbitrage: </span>Same Event. <br>Two Prices. <span class="g">Parity Finds The Gap.</span></h1>
 <p class="lead">Prediction markets can price the same event differently. Parity's AI is built to spot that gap before it closes. <b>See how in 2&nbsp;minutes.</b></p>
 <div class="vidbox">{hero_video()}</div>
 <div class="act">
  <a class="cta" {R}>Join Parity Now{NT} {ic('arrow', 'go')}</a>
  <div class="tiles">
   <p class="tile tl-min"><span class="ti">{ic('wallet')}</span><span class="tk2">Minimum To Start</span><b>{MIN}</b></p>
   <p class="tile tl-rise"><span class="ti">{ic('trend')}</span><span class="tk2">Expected To Rise</span><b>{RISE_PILL}</b></p>
   <p class="tile tl-free"><span class="ti">{ic('check')}</span><span class="tk2">Free Account</span><b>MTG Helps You</b></p>
  </div>
  <a class="alt" {W}>{wav(44)}<span>Questions? Chat With MTG</span></a>
 </div>
</section>

<div class="tape" aria-hidden="true"><span class="tlb">Sample prices</span><div class="tt"><div class="tw">{tape}{tape}</div></div></div>

<section class="sec" id="how" aria-labelledby="h-how">
 <p class="eb rv"><span>01</span>The Gap</p>
 <h2 id="h-how" class="rv">How Parity Finds The Gap</h2>
 <p class="sub rv">Think of two shops selling the same item at different prices. Parity looks for that difference across prediction markets like Polymarket and Kalshi, where each platform sets its own prices.</p>
 <div class="pm101 rv"><span class="pmg" aria-hidden="true"><b>70%</b></span><p class="pmt">New To Prediction Markets?</p>
  <p class="pms">What they are, how the price works, and why the same question can carry two prices.</p>
  <button type="button" class="mini ghost" data-play="predict">{ic('pf')}Watch This First ({VIDEOS['predict']['d']})</button></div>
 <div class="gap rv" id="gapviz">
  <div class="mk2">
   <div class="pc"><span class="pp">Platform A</span><span class="pr"><b class="pv">41&cent;</b><span class="ch yes">YES</span></span></div>
   <span class="plus" aria-hidden="true">{ic('plus')}</span>
   <div class="pc"><span class="pp">Platform B</span><span class="pr"><b class="pv">55&cent;</b><span class="ch no">NO</span></span></div>
  </div>
  <div class="bar" role="img" aria-label="41 cents plus 55 cents is 96 cents. One side pays $1.00, so 4 cents is the gap before costs.">
   <div class="trk"><i class="s1" style="--w:41%"><span>41&cent;</span></i><i class="s2" style="--w:55%"><span>55&cent;</span></i><i class="s3" style="--w:4%"></i></div>
   <div class="scale"><span>0&cent;</span><span class="pay">Pays $1.00</span></div>
  </div>
  <div class="sum"><span>Together <b>96&cent;</b></span><span>Pays <b class="tq">$1.00</b></span><span class="gp">The Gap: <b>4&cent;</b> before costs</span></div>
  <p class="note">The example from Parity's video. Gaps like this can close in milliseconds, so every one is checked before Parity acts.</p>
 </div>
{game_card}</section>

<section class="sec" id="diff" aria-labelledby="h-diff">
 <p class="eb rv"><span>02</span>The Difference</p>
 <h2 id="h-diff" class="rv">Let's Be Clear: This Is Not Crypto Trading</h2>
 <p class="sub rv">No charts to stare at, no coin to pray over, no buying the dip and hoping. Prediction market arbitrage works in a different way.</p>
 <div class="pm101 rv"><span class="pmg" aria-hidden="true"><b>3&cent;</b></span><p class="pmt">Crystal Ball Or Measuring Tape?</p>
  <p class="pms">The difference in pictures: crypto trading guesses up or down, Parity measures a price gap that is already there.</p>
  <button type="button" class="mini ghost" data-play="diff">{ic('pf')}Watch The Difference ({VIDEOS['diff']['d']})</button></div>
 <div class="vs rv">
  <div class="vc vno"><p class="vh">{ic('x')}Crypto Trading</p><ul>{vs_no}</ul></div>
  <span class="vsd" aria-hidden="true">VS</span>
  <div class="vc vyes"><span class="vbadge">The Arbitrage Way</span><p class="vh">{ic('check')}Prediction Market Arbitrage</p><ul>{vs_yes}</ul></div>
 </div>
 <blockquote class="qt rv"><p>&ldquo;We're not trying to predict the future. We're identifying inefficiencies in how markets price it.&rdquo;</p><cite>Parity Arbitrage</cite></blockquote>
</section>

<section class="sec" id="now" aria-labelledby="h-now">
 <p class="eb rv"><span>03</span>Why Now</p>
 <h2 id="h-now" class="rv">A Booming Market. An Early Start.</h2>
 <p class="sub rv">Prediction markets are one of the fastest growing markets in the world, and Parity is still in pre-launch.</p>
 <div class="pm101 wn rv"><span class="pmg pmw" aria-hidden="true"><b>3&times;</b></span><p class="pmt">Why Now, Explained</p>
  <p class="pms">The market explosion, who is behind Parity, and why the timing matters, in plain words.</p>
  <button type="button" class="mini ghost" data-play="whynow">{ic('pf')}Watch The Explainer ({VIDEOS['whynow']['d']})</button></div>
 <div class="stats rv">
  <div class="st"><b data-to="50" data-pre="$" data-suf="B+">$50B+</b><span>Traded in 2025</span></div>
  <div class="st"><b data-to="640" data-pre="$" data-suf="B+">$640B+</b><span>Traded in 2026 so far</span></div>
  <div class="st"><b>24/7</b><span>Open around the clock</span></div>
 </div>
 <p class="src rv">Industry figures from Parity's video.</p>
 <div class="boom rv" id="boom">
  <p class="bk">{ic('rocket')}The Prediction Market Explosion</p>
  <h3 class="bh">Trading Volume Is Scaling Fast</h3>
  <div class="vol" role="img" aria-label="{vol_aria}">
   <p class="vcap">Monthly trading volume, 2026 <span>($ billions)</span></p>
   <div class="vplot"><i class="vg" style="--y:25%"></i><i class="vg" style="--y:50%"></i><i class="vg" style="--y:75%"></i><ol class="vbars">{vol_bars}</ol></div>
  </div>
  <div class="grw">{growth}</div>
  <div class="b2">
   <div class="bb"><b>$410B+</b><span>Traded in 2026 to October, on CFTC&#8209;registered markets alone</span></div>
   <div class="bb fc"><b>$10T</b><span>Yearly volume forecast for 2035 (Bernstein, not guaranteed)</span></div>
  </div>
  <p class="bline">More activity can create more price differences between platforms. <b>More gaps for Parity to find.</b></p>
  <p class="tsrc">From Parity's presentation, December 2026. Volume is notional: the contracts' face value, not deposits, revenue or profits. Coverage differs by source.</p>
 </div>
 <div class="who rv" id="who">
  <p class="wk">{ic('user')}Who Is Behind Parity?</p>
  <figure class="jd">{JD_IMG}
   <figcaption><h3 class="jdn">JD Osorio</h3><p class="jdr">Founder &amp; CEO, Parity Arbitrage</p></figcaption></figure>
  <p class="wt">{esc(FOUNDER).replace('JD Osorio', '<b>JD Osorio</b>', 1).replace('Eduardo Castillo', '<b>Eduardo Castillo</b>', 1)}</p>
  <p class="ws">{ic('pin')}<span>Panama is the planned jurisdiction of incorporation. Built in Latin America, for a global market.</span></p>
 </div>
 <p class="tlh rv">The Story So Far, And What&#x27;s Next</p>
 <ol class="tl tl6 rv">
  {story}
  <li class="on"><span class="dot" aria-hidden="true"></span><p class="when">Now</p><p class="what">Pre-Launch, {MIN} To Start</p><p class="how">The platform is live while Parity refines the back office, onboarding and reporting. The minimum is expected to rise to {RISE}, so early members start at {MIN}.</p></li>
  <li><span class="dot" aria-hidden="true"></span><p class="when">22 To 24 Jan 2027</p><p class="what">Parity Panama Leaders Summit</p><p class="how">Parity's first leadership gathering, in Panama City, for qualifying members.</p></li>
  <li><span class="dot" aria-hidden="true"></span><p class="when">About 15 Feb 2027</p><p class="what">Official Launch (Expected)</p><p class="how">The end of pre-launch, as Parity has announced it.</p></li>
 </ol>
</section>

<section class="sec" id="start" aria-labelledby="h-start">
 <p class="eb rv"><span>04</span>Get Started</p>
 <h2 id="h-start" class="rv">Start In 3 Simple Steps</h2>
 <div class="pm101 rv"><span class="pmg" aria-hidden="true"><b>7</b></span><p class="pmt">Your First Week, Step By Step</p>
  <p class="pms">From your invitation to your first results: the 3 steps, when your deposit starts trading, withdrawals and the 90-day hold.</p>
  <button type="button" class="mini ghost" data-play="week">{ic('pf')}Watch Your First Week ({VIDEOS['week']['d']})</button></div>
 <ol class="steps">
  <li class="rv"><span class="n">1</span><div><p class="t">Tap Join Parity Now</p><p>Parity joins by personal invitation. MTG's link is your invitation: create your free account in a few minutes, and fund it when you're ready.</p></div>
   <a class="cta" {R}>Join Parity Now{NT} {ic('arrow', 'go')}</a></li>
  <li class="rv"><span class="n">2</span><div><p class="t">Turn On 2FA</p><p>Two-factor authentication protects your withdrawals. It takes a minute with Google Authenticator.</p>
   <button type="button" class="mini ghost" data-play="twofa">{ic('pf')}Watch How ({VIDEOS['twofa']['d']})</button></div></li>
  <li class="rv big"><span class="n">3</span><div><p class="t">Add Funds: <span class="g">{MIN} To Start</span></p><p>In your dashboard, tap <b>Funds</b>: USDT or USDC on ERC20 or BEP20, no deposit fee. {MIN} is today's minimum, and a {ELIG} trading balance is what qualifies you for commissions. It is expected to rise to <b>{RISE}</b>, so now is the time to start. Already funded? Add more from <b>{ADD_MIN}</b>.</p>
   <button type="button" class="mini ghost" data-play="deposit">{ic('pf')}Watch My Real Deposit ({VIDEOS['deposit']['d']})</button></div>
   <div class="proof" id="proof">
    <p class="pt">{ic('receipt')}<span>Then Submit Your Proof Of Payment <span class="must">Must Do</span></span></p>
    <p>{esc(PROOF_LEAD)} Under <b>Funds</b>, fill in <b>Amount sent / to send</b> and your <b>Transaction hash</b>, then tap <b>Submit payment for verification</b>.</p>
    <button type="button" class="mini ghost" data-play="proof">{ic('pf')}Watch How ({VIDEOS['proof']['d']})</button>
   </div></li>
 </ol>
 <p class="help rv">Stuck on a step? <a {W}>{wav(44)}<span>MTG is one message away</span></a></p>
 <div class="terms rv" id="terms"><h3 class="tth">The Terms, Up Front</h3><ul class="tg">{terms}</ul>
  <p class="tsrc">From Parity's program materials, December 2026. Parity may change its terms.</p></div>
</section>

<section class="sec" id="timing" aria-labelledby="h-timing">
 <p class="eb rv"><span>05</span>Parity Essentials</p>
 <h2 id="h-timing" class="rv">Timing Is Everything</h2>
 <p class="sub rv">Every trading cycle has three stages. Here is when your deposit, your trading and your results show in your dashboard.</p>
 <ol class="cyc rv" aria-label="The three stages of every trading cycle">
  <li class="post"><span class="cn">1</span>{ic('wallet')}<b>Funds Are Posted</b><small>Your deposit or your profits land in your dashboard</small></li>
  <li class="trade"><span class="cn">2</span>{ic('trend')}<b>Funds Trade</b><small>The day after they are posted</small></li>
  <li class="res"><span class="cn">3</span>{ic('chart')}<b>Results Are Reported</b><small>The day after that, with any resulting profits available to withdraw</small></li>
 </ol>
 <div class="tmx rv">
  <p class="tmh" aria-hidden="true"><span></span><span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span></p>{tracks}
 </div>
 <div class="cut rv">
  <p class="cutk">{ic('clock')}<b>The Daily Cutoff: 7 PM Panama Time</b></p>
  <p>New deposits sent <b>before 7 PM</b> are generally posted the same day; <b>after 7 PM</b>, typically the next day. Posting can take up to 24 hours, though it is usually much sooner.</p>
  <p class="yt" id="yourtime" hidden>{ic('globe')}<span>On your clock, the 7 PM cutoff is <b data-cut></b>.</span></p>
 </div>
 <p class="rule rv"><b>The principle is simple:</b> funds trade the day after they are posted. Results, and any resulting profits available to withdraw, are reported the day after that.</p>
 <p class="tsrc rv">From Parity's "Timing Is Everything" guide, December 2026. Examples. Trading cycles run from 12:01 AM to 11:59 PM each calendar day, Panama time (UTC-5), the same clock as Panama City, Bogotá, Lima, Quito and New York in standard time. Withdrawals are subject to platform terms and processing times.</p>
</section>

<section class="sec" id="plan" aria-labelledby="h-plan">
 <p class="eb rv"><span>06</span>For Builders</p>
 <h2 id="h-plan" class="rv">The Compensation Plan, Plain And Simple</h2>
 <p class="sub rv">Building a team is optional: you can take part without inviting anyone. If you do share Parity, a simple 3&#8209;level plan pays referral bonuses <b>daily</b>, calculated on your team's daily income.</p>
 <div class="pm101 rv"><span class="pmg" aria-hidden="true"><b>10</b></span><p class="pmt">See It In Numbers</p>
  <p class="pms">You, 10, 100, 1,000: how the 3 levels add up, worked out with Parity's own $100 example. For builders.</p>
  <button type="button" class="mini ghost" data-play="plan">{ic('pf')}Watch The Compensation Plan ({VIDEOS['plan']['d']})</button></div>
 <div class="comp rv" id="compviz">
  <p class="you">{ic('user')}<span>You</span></p>
  <ol class="lv">{levels}</ol>
  <div class="ex">
   <p class="exh">How To Read It</p>
   <p class="ext">Percentages are calculated on daily earnings. <span class="g">No commissions are paid from member deposits.</span></p>
   <div class="eq" role="img" aria-label="Example only: if a direct referral had $100 of daily income on a given day, a 9% Level 1 bonus would be $9 for that day."><span><b>$100</b><small>A direct referral's daily income</small></span><i aria-hidden="true">&times;</i><span><b>9%</b><small>Level 1</small></span><i aria-hidden="true">=</i><span class="res"><b>$9</b><small>Your bonus that day</small></span></div>
   <p class="exn">Example only. Daily income varies, can be lower and is not guaranteed, so bonuses vary too.</p>
  </div>
  <ul class="cq"><li>{ic('check')}Optional</li><li>{ic('check')}Paid Daily</li><li>{ic('wallet')}<a href="#eligible">Commissions Need A {ELIG} Trading Balance</a></li></ul>
 </div>
 <div class="elig rv" id="eligible">
  <p class="elk">{ic('shield')}Commission Eligibility</p>
  <h3 class="elh">Ready When You Are.</h3>
  <p class="ell">Good things are worth sharing. Just make sure you're eligible to receive the commissions.</p>
  <div class="elr"><b>{ELIG}</b><span>The minimum <strong>trading balance</strong> to keep in your own Parity account, to qualify for commissions from your personal referral link.</span></div>
  <ul class="elx">
   <li class="ok">{ic('check')}<span><b>Funded With {ELIG} Or More</b>Eligible for commissions</span></li>
   <li class="no">{ic('x')}<span><b>Registered And Sharing Only</b>Not eligible yet</span></li>
  </ul>
  <p class="eln">Registered but not funded yet, or below {ELIG}? Go to <b>Funds</b>, the Deposit section of your dashboard, when you're ready. Parity's support team is there to help you get started.</p>
  <button type="button" class="mini ghost" data-play="deposit">{ic('pf')}Watch How To Deposit ({VIDEOS['deposit']['d']})</button>
  <p class="elj">Not a member yet? Join first, then fund your account to qualify.</p>
  <a class="cta" {R}>Join Parity Now{NT} {ic('arrow', 'go')}</a>
  <p class="tsrc">From Parity's commission eligibility notice, December 2026. Commission eligibility is subject to the club's terms and conditions.</p>
 </div>
</section>

<section class="sec" id="faq" aria-labelledby="h-faq">
 <p class="eb rv"><span>07</span>Questions</p>
 <h2 id="h-faq" class="rv">Quick Answers</h2>
 <div class="faq">{faq}</div>
</section>

<section class="sec last" id="join" aria-labelledby="h-join">
 <div class="end rv">
  <span class="endmk">{mark('mk')}</span>
  <h2 id="h-join">Your Invitation Is Ready.</h2>
  <p class="pk">With MTG As Your Inviter</p>
  <ul class="perks">
   <li>{ic('check')}<span><b>Every Step On Video</b>2FA, your deposit and the proof of payment, in plain words.</span></li>
   <li>{ic('check')}<span><b>MTG's Own $1,000 Deposit</b>Filmed start to finish, from Binance to the credited balance. <button type="button" class="inl" data-play="deposit">{ic('pf')}Watch ({VIDEOS['deposit']['d']})</button></span></li>
   <li>{ic('check')}<span><b>A Real Person On WhatsApp</b>Help until you're set up, one message away.</span></li>
  </ul>
  <p>The minimum to start is {MIN} today and is expected to rise to {RISE}. Tap the button, and MTG is with you every step of the way.</p>
  <a class="cta" {R}>Join While It's {MIN}{NT} {ic('arrow', 'go')}</a>
  <p class="meta"><span class="min">{ic('wallet')}Minimum To Start: <b>{MIN}</b></span><span class="rise">{ic('trend')}<span class="rl">Expected To Rise:</span><span class="rs">Expected:</span> <b>{RISE_PILL}</b></span><span>{ic('lock')}2FA Protected</span></p>
  <a class="alt" {W}>{wav(44)}<span>Questions? Chat With MTG</span></a>
  <p class="mem">Already a member? <a {L}>{ic('login')}Log In To Parity{NT}</a></p>
 </div>
</section>
</main>

<footer class="foot"><p class="vids">{ic('play')}<a href="/parity/videos/">Parity Arbitrage Videos</a>: {vlinks}</p><p>MTG's own page as an independent Parity member, not Parity's official website (parity.club). Invited by someone else? Please use their link. Trading and arbitrage involve risk, including loss of capital, and returns are not guaranteed. <a href="{PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p><p class="mtg">MTG 👑 | Your Digital Architect</p></footer>

<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-h" id="pl-pop"><div class="pl-dev">{bar('', '')}<div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>
<script>window.MTGV={json.dumps(mtgv, separators=(',', ':'))};{SLOW_JS}</script>
<script src="{a('/assets/tribe/mtg-player.js')}" defer></script>
<script>{sky}</script>
<script>{js}</script>
<script src="{a('/assets/video-return.js')}" defer></script>
<script src="/assets/updown.js?v=1" defer></script>'''
    head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="keywords" content="{esc(', '.join(KEYWORDS))}">
<meta name="author" content="MTG">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}"><link rel="alternate" hreflang="x-default" href="{URL}">
<meta name="theme-color" content="{NAVY}">
<link rel="manifest" href="/parity/manifest.webmanifest">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Parity">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(OG_T)}">
<meta property="og:description" content="{esc(OG_D)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{SITE}{a('/parity/img/og-parity.jpg')}"><meta property="og:image:secure_url" content="{SITE}{a('/parity/img/og-parity.jpg')}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Everyone watches the game, Parity watches the gap: YES 41 cents plus NO 55 cents pays $1.00, a 4 cent gap. Join Parity Now at mtgtribe.com/parity">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(OG_T)}">
<meta name="twitter:description" content="{esc(OG_D)}">
<meta name="twitter:image" content="{SITE}{a('/parity/img/og-parity.jpg')}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/parity/img/app-apple-180.png">
<link rel="preload" href="{a('/prenet/fonts/manrope-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://media.mtgtribe.com">
<link rel="preload" as="image" fetchpriority="high" href="{a(COVER.format(640))}" imagesrcset="{a(COVER.format(640))} 640w, {a(COVER.format(768))} 768w, {a(COVER.format(960))} 960w, {a(COVER.format(1280))} 1280w" imagesizes="(max-width:660px) 92vw, 620px">
<style>{PLAYER_CSS}</style>
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))document.documentElement.classList.add('js');</script>
<style>@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({a('/prenet/fonts/manrope-latin.woff2')}) format('woff2')}}{css}</style>
</head>
<body>
'''
    # every WhatsApp link carries the face of the person behind it (MTG, 21 Dec 2026): one was missed on the first day, so the build counts
    wa_links = re.findall(r'<a\b[^>]*href="https://wa\.me/[^>]*>.*?</a>', body, flags=re.S)
    bare = [x[:120] for x in wa_links if 'class="wav"' not in x]
    assert not bare, 'a WhatsApp link without the photo (use wav()): ' + repr(bare)
    # speed (21 Dec 2026): the search data comes last. It sat in the head, 59 KB ahead of the first thing a visitor sees, so a slow connection
    # waited for it before the page could show; search engines read it anywhere in the page.
    return head + body + f'\n{SPEC}\n<script type="application/ld+json">{jsonld()}</script>\n</body>\n</html>\n'

def jsonld():
    from watch import SLUG as WATCH_SLUG                # each video's own page (watch.py)
    mtg = {'@id': SITE + '/altruva/#mtg'}
    tribe = {'@id': SITE + '/#tribe'}
    parity = {'@id': URL + '#parity'}
    img = {'@type': 'ImageObject', 'url': SITE + '/parity/img/og-parity.jpg', 'width': 1200, 'height': 630}
    jd = {'@type': 'Person', '@id': URL + '#jd-osorio', 'name': 'JD Osorio', 'jobTitle': 'Founder and CEO', 'worksFor': parity,
          'description': 'Founder, owner and CEO of Parity Arbitrage (Parity Club): a mechanical engineer and technology entrepreneur who, Parity says, worked with Binance as a technology contractor.',
          'image': {'@type': 'ImageObject', 'url': SITE + '/parity/img/parity-arbitrage-founder-ceo-jd-osorio.jpg', 'width': 512, 'height': 512, 'caption': 'JD Osorio, founder and CEO of Parity Arbitrage'},
          'knowsAbout': ['Prediction markets', 'Arbitrage', 'Mechanical engineering', 'Technology entrepreneurship']}
    def clips(k, v):   # key moments: the laptop videos (?t=47#v-explainer, ?t=34#v-game start them there); the pop-up ones have none
        ms = v['moments']
        return [{'@type': 'Clip', 'name': t, 'startOffset': s, 'endOffset': ms[i + 1][0] if i + 1 < len(ms) else v['sec'],
                 'url': f"{URL}?t={s}{v.get('anchor', '#v-explainer')}"} for i, (s, t) in enumerate(ms)]
    vids = [{'@type': 'VideoObject', '@id': URL + '#video-' + k, 'name': v['name'], 'description': v['desc'],
             'thumbnailUrl': ([SITE + v.get('cover', COVER).format(w) for w in (1280, 960, 640)] if k in ('explainer', 'game') else [SITE + poster(v)]),
             'uploadDate': v.get('up', UPLOADED), 'duration': v['iso'], 'contentUrl': 'https://media.mtgtribe.com/parity/media/' + v['file'],
             'embedUrl': URL + ('#v-explainer' if k == 'explainer' else v['anchor'] if 'anchor' in v else '#proof' if k == 'proof' else '#start'), 'inLanguage': 'en', 'isFamilyFriendly': True,
             'keywords': ', '.join(v['tags']), **({'transcript': v['transcript']} if k == 'explainer' else {}),
             'url': SITE + '/parity/videos/' + WATCH_SLUG[k] + '/', 'author': mtg if v.get('by') == 'mtg' else parity, 'publisher': tribe,
             **({'hasPart': clips(k, v)} if v['moments'] and v['o'] == 'h' else {})} for k, v in VIDEOS.items()]
    wiki = lambda t: 'https://en.wikipedia.org/wiki/' + t
    steps = [('Tap Join Parity Now', "Parity joins by personal invitation. MTG's link is your invitation: create your Parity account in a few minutes."),
             ('Turn On 2FA', 'Two-factor authentication protects your withdrawals. It takes a minute with Google Authenticator; MTG\'s step-by-step video shows every tap.'),
             (f'Add Funds: {MIN} To Start', f'In your Parity dashboard, tap Funds and deposit USDT or USDC (ERC20 or BEP20, no deposit fee). Then submit your proof of payment. {PROOF_TEXT} {MIN} is the minimum to get started today, and keeping a {ELIG} trading balance in your own account is what qualifies you for commissions from your referral link. The minimum is expected to rise to {RISE}. Once funded, additional deposits start at {ADD_MIN}.')]
    g = [
     {'@type': 'WebPage', '@id': URL + '#webpage', 'url': URL, 'name': TITLE, 'headline': 'Same Event. Two Prices. Parity Finds The Gap.',
      'description': DESC, 'keywords': ', '.join(KEYWORDS), 'inLanguage': 'en', 'isPartOf': {'@id': SITE + '/#website'},
      'breadcrumb': {'@id': URL + '#breadcrumb'}, 'primaryImageOfPage': img, 'datePublished': PUBLISHED, 'dateModified': MODIFIED, 'lastReviewed': MODIFIED,
      'author': mtg, 'publisher': tribe,
      'abstract': ("Parity Arbitrage (Parity Club, parity.club) is not crypto trading: it is an AI-powered platform built to find and act on price gaps between prediction markets "
                   "such as Polymarket and Kalshi, where the same event can be priced differently on different platforms. Parity's example: YES at 41 cents "
                   "on one platform and NO at 55 cents on another cost 96 cents together for a contract that pays $1.00, a 4 cent gap before costs. Every "
                   f"opportunity is checked for trading costs, liquidity, settlement rules and execution risk. The minimum to start is {MIN}, expected to rise to {RISE}. "
                   "Building a team is optional; the compensation plan pays referral bonuses daily on 3 levels (9%, 4% and 2% of the referrals' daily income), "
                   f"and commissions from a member's personal referral link need a minimum trading balance of {ELIG} in their own account (registering and sharing the link alone does not qualify). Terms: creating an account is free (no joining or monthly fee); deposits in USDT or USDC "
                   "on ERC20 or BEP20 with no deposit fee; additional deposits for funded members from " + ADD_MIN + "; withdrawals from " + WD_MIN + " in every withdrawal category, in up to 48 hours with a 1% fee; a 90-day hold on each deposit (an extra 5% for early "
                   "withdrawal of trading funds, 6% in total); commissions can be withdrawn any time. Timing: funds trade the day after they are posted to the dashboard, and results are reported the day after that; new deposits sent before 7 PM Panama time (UTC-5) are generally posted the same day, after the cutoff typically the next day. Parity joins "
                   "by personal invitation and is in pre-launch until about 15 February 2027. Trading and arbitrage involve risk; returns are not guaranteed."),
      'about': [parity, {'@type': 'Thing', 'name': 'Prediction market', 'sameAs': wiki('Prediction_market')},
                {'@type': 'Thing', 'name': 'Arbitrage', 'sameAs': wiki('Arbitrage')}],
      'mentions': [{'@type': 'Organization', 'name': 'Polymarket', 'url': 'https://polymarket.com', 'sameAs': wiki('Polymarket')},
                   {'@type': 'Organization', 'name': 'Kalshi', 'url': 'https://kalshi.com', 'sameAs': wiki('Kalshi')},
                   {'@type': 'SoftwareApplication', 'name': 'Google Authenticator', 'applicationCategory': 'SecurityApplication', 'sameAs': wiki('Google_Authenticator')},
                   {'@type': 'Place', 'name': 'Panama City', 'sameAs': wiki('Panama_City')}, {'@id': URL + '#jd-osorio'}],
      'speakable': {'@type': 'SpeakableSpecification', 'cssSelector': ['h1', '.lead', '#faq .qa']},
      'video': [{'@id': URL + '#video-' + k} for k in VIDEOS], 'hasPart': [{'@id': URL + '#faq'}, {'@id': URL + '#join-parity'}],
      'potentialAction': {'@type': 'JoinAction', 'target': REF, 'name': 'Join Parity Arbitrage'}, 'significantLink': [LOGIN]},
     {'@type': 'Organization', '@id': URL + '#parity', 'name': 'Parity Arbitrage', 'alternateName': ['Parity', 'Parity Club', 'parity.club'],
      'url': 'https://parity.club', 'sameAs': ['https://parityarbitrage.org'], 'slogan': 'Intelligence meets inefficiency.',
      'description': 'An AI-powered financial technology platform built to identify, analyse and execute cross-platform arbitrage opportunities in prediction markets. In pre-launch until about 15 February 2027; joining is by personal invitation.',
      'knowsAbout': ['Prediction markets', 'Arbitrage', 'Cross-platform arbitrage', 'Artificial intelligence', 'Automated trade execution'],
      'areaServed': 'Worldwide', 'foundingLocation': {'@type': 'Place', 'name': 'Latin America'},
      'founder': [jd, {'@type': 'Person', 'name': 'Eduardo Castillo', 'jobTitle': 'Co-founder and CTO', 'worksFor': parity}]},
     {'@type': 'HowTo', '@id': URL + '#join-parity', 'name': 'How to join Parity Arbitrage with MTG in 3 steps', 'inLanguage': 'en',
      'description': f'Join Parity Arbitrage (Parity Club) by invitation: create your account with MTG\'s link, turn on 2FA, then add funds ({MIN} to start) and submit your proof of payment.',
      'estimatedCost': {'@type': 'MonetaryAmount', 'currency': 'USD', 'value': 1000},
      'tool': [{'@type': 'HowToTool', 'name': 'Google Authenticator'}, {'@type': 'HowToTool', 'name': 'A smartphone'}],
      'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': n, 'text': t, 'url': URL + '#start',
                **({'video': {'@id': URL + '#video-twofa'}} if i == 1 else {'video': {'@id': URL + '#video-proof'}} if i == 2 else {})} for i, (n, t) in enumerate(steps)]},
     {'@type': 'FAQPage', '@id': URL + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in FAQ]},
     {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'MTG TRIBE', 'publisher': tribe},
     {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': SITE + '/'},
                                                                              {'@type': 'ListItem', 'position': 2, 'name': 'Parity Arbitrage', 'item': URL}]}] + vids
    g += [{'@type': 'Person', '@id': SITE + '/altruva/#mtg', 'name': 'MTG', 'alternateName': ['MusaTheGiant', 'Musa the Giant'],
           'jobTitle': 'Your Digital Architect', 'url': 'https://www.musathegiant.com', 'image': SITE + '/assets/tribe/mtg-photo-720.jpg?v=2',
           'sameAs': ['https://www.musathegiant.com', 'https://www.tiktok.com/@musathegiant', 'https://www.youtube.com/@mtgtribe', 'https://www.facebook.com/mtgtribe']},
          {'@type': 'Organization', '@id': SITE + '/#tribe', 'name': 'MTG TRIBE', 'url': SITE + '/',
           'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/icon-512.png', 'width': 512, 'height': 512}, 'founder': mtg,
           'sameAs': ['https://www.tiktok.com/@musathegiant', 'https://www.youtube.com/@mtgtribe', 'https://t.me/mtgtribe', 'https://www.facebook.com/mtgtribe']}]
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')

def sitemap_url():
    def x(s): return html.escape(s, quote=False)
    vs = ''.join(f'<video:video><video:thumbnail_loc>{SITE}{v.get("cover", COVER).format(1280) if k in ("explainer", "game") else poster(v)}</video:thumbnail_loc><video:title>{x(v["name"])}</video:title>'
                 f'<video:description>{x(v["desc"])}</video:description><video:content_loc>https://media.mtgtribe.com/parity/media/{v["file"]}</video:content_loc>'
                 f'<video:duration>{v["sec"]}</video:duration><video:publication_date>{v.get("up", UPLOADED)}</video:publication_date><video:family_friendly>yes</video:family_friendly>'
                 + ''.join(f'<video:tag>{x(t)}</video:tag>' for t in v['tags']) + '</video:video>'
                 for k, v in VIDEOS.items())
    return (f'<url><loc>{URL}</loc><lastmod>{MODIFIED}</lastmod><image:image><image:loc>{SITE}/parity/img/og-parity.jpg</image:loc>'
            f'<image:title>Same event, two prices: Parity finds the gap</image:title></image:image>'
            f'<image:image><image:loc>{SITE}/parity/img/parity-arbitrage-founder-ceo-jd-osorio.jpg</image:loc><image:title>JD Osorio, founder and CEO of Parity Arbitrage</image:title></image:image></url>')

def update_sitemap(watch_entries=()):
    p = os.path.join(REPO, 'sitemap-home.xml'); s = open(p).read()
    s = re.sub(r'<url><loc>' + re.escape(URL) + r'((?:videos|downloads)/[^<]*)?</loc>.*?</url>\n', '', s, flags=re.S)
    anchor = '<url><loc>' + SITE + '/mint/</loc>'
    i = s.index(anchor)
    s = s[:i] + sitemap_url() + '\n' + ''.join(e + '\n' for e in watch_entries) + s[i:]
    open(p, 'w').write(s)
    q = os.path.join(REPO, 'sitemap.xml'); m = open(q).read()
    cur = re.search(r'<loc>https://mtgtribe.com/sitemap-home.xml</loc><lastmod>([^<]+)', m).group(1)
    m = m.replace(f'<loc>https://mtgtribe.com/sitemap-home.xml</loc><lastmod>{cur}', f'<loc>https://mtgtribe.com/sitemap-home.xml</loc><lastmod>{max(cur, MODIFIED)}')
    open(q, 'w').write(m)

if __name__ == '__main__':
    out = page()
    bad = [c for c in ('\u2014', '\u2013') if c in out]
    if bad: sys.exit('em or en dash found in the page: ' + repr(bad))
    open(os.path.join(REPO, 'parity', 'index.html'), 'w').write(out)
    import watch                                       # the video pages, mtgtribe.com/parity/videos/ (MTG, 19 Dec 2026)
    entries = watch.write_all(sys.modules[__name__])
    import downloads                                   # the downloads page, mtgtribe.com/parity/downloads/ (MTG, 21 Dec 2026)
    entries.append(downloads.write(sys.modules[__name__], watch))
    if not LOCAL: update_sitemap(entries)
    print('parity/index.html', len(out) // 1024, 'KB' + ('' if LOCAL else '; sitemap-home.xml updated'), '(LOCAL videos)' if LOCAL else '')
    # the hosted copies for other builders (parity/_build/clients/<slug>.json -> mtgtribe.com/parity/<slug>/): rebuilt from this page every time
    if not LOCAL and os.environ.get('PARITY_COPIES') != '0':
        import copykit
        copykit.build_clients(sys.modules[__name__])
