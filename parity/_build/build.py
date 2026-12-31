"""Builds mtgtribe.com/parity: MTG's Parity Arbitrage page (MTG, 15 Dec 2026).

python3 parity/_build/build.py                        writes parity/index.html and its sitemap-home.xml entry
PARITY_LOCAL=1 python3 parity/_build/build.py         the same page, playing the videos from this repo (local checks only)

The job (MTG, 15 Dec 2026): "a one page similar to mtgtribe.com/prenet ... very, very compelling because I'll be promoting it on
ClickBaitPays ... the most compelling title, description, CTA, video is above fold ... connect my ... referral link ... the minimum to
get started with Parity is $1,000 ... upfront and crystal clear ... link to my WhatsApp number ... do not insert any images ... don't
make this page too big or too long ... that orbiting thing ... and then that web thing ... in the colors of Parity."

So: the hero is one screen (headline, one line, Parity's 2:16 explainer in the laptop, the gold Join button to REF, the $1,000 minimum
right under it, WhatsApp MTG), then four short parts: how the gap works (drawn, from the video's own example), why now (pre-launch,
the dates), the 3 steps (with the 2FA tutorial in the pop-up phone), quick answers, and one last call to action. No pictures on the
page apart from the video's cover. The sky is the PRENET page's, in Parity's colours (sky.js).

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
MODIFIED = '2026-12-30'
MODIFIED_SAY = '30 December 2026'                         # the line at the foot of MTG's page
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
TIMING_COPY = TIMING
TIMING = [(TIMING[0][0], "Like a baker who keeps a little dough for tomorrow's bread: profits posted on Monday are added to what trades on Tuesday.", TIMING[0][2]), *TIMING[1:]]
RISE = 'between $5,000 and $10,000'                        # in sentences: "expected to rise to between $5,000 and $10,000"
RISE_PILL = '$5,000 To $10,000'                            # on the gold pills
LOGIN = 'https://parity.club/account'                      # MTG, 15 Dec 2026: "so that those who already have accounts can login directly"

# TWO VOICES (MTG, 30 Dec 2026: "it sounds like someone is telling Parity's story on my behalf because it says MTG says ... I want it to come directly
# from me ... like I'm sitting next to the person, explaining it face to face ... don't touch my client's one ... CTA buttons, leave them as they are").
# MTG's own pages speak as him (I, my, me), to one person, in plain words with everyday examples; the client copies keep the neutral words they had.
# say(his words, the copies' words) picks one: MINE is True, and copykit.py switches it off, with the lists in COPY_WORDS, while it builds a copy.
# Writing for him: no "MTG says", no fluff, no pressure, no income promise, facts of Parity's stay named as Parity's, buttons never change.
MINE = True
def say(mine, copies): return mine if MINE else copies
# Said in two places (the plan's intro and "Do I have to recruit anyone?"), so it is written once. His own case, without numbers or amounts:
# ask him before changing it.
TEAM_SO_FAR = os.environ.get('PARITY_OWN_CASE') or 'I can tell you that from my own seat: mine works every day, whether anyone joins with my link or not.'   # PARITY_OWN_CASE: another wording for a private preview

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
UD_JS = ("(function(){if(!('IntersectionObserver' in window))return;document.documentElement.classList.add('pb-io');"   # the play buttons move only on screen
         "var o=new IntersectionObserver(function(e){e.forEach(function(n){n.target.classList.toggle('pv',n.isIntersecting)})});"
         "[].forEach.call(document.querySelectorAll('.th,.vplay'),function(x){o.observe(x)})})();"
         "(function(){var d=document,h=d.documentElement,g=[].slice.call(d.querySelectorAll('.cta')),u=[],t=0;"
         "if(!g.length||!('IntersectionObserver' in window))return;h.classList.add('cta-io');"
         "function run(){if(!u.length)u=[].slice.call(d.querySelectorAll('.mtg-ud'));var hit=false;g.forEach(function(x){if(!x.classList.contains('vis'))return;"
         "var a=x.getBoundingClientRect();u.forEach(function(b){var l=b.offsetLeft,p=b.offsetTop,w=b.offsetWidth,q=b.offsetHeight;"
         "if(w&&l<a.right&&l+w>a.left&&p<a.bottom&&p+q>a.top)hit=true})});h.classList.toggle('ud-off',hit)}"
         "var io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('vis',e.isIntersecting)});run()});"
         "g.forEach(function(x){io.observe(x)});"
         "var z;addEventListener('scroll',function(){clearTimeout(z);z=setTimeout(run,430);if(!t){t=1;requestAnimationFrame(function(){t=0;run()})}},{passive:true});"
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
JD_SIZE = 'sizes="112px" width="112" height="112"'    # the page draws him at 168 (sections.py, watch.py)
assert JD_SIZE in JD_IMG
# the dashboard's button, in the top bar of every Parity page (MTG, 29 Dec 2026); a client copy's opens its own (copykit.py)
DASH = '<a class="menu-b" href="/parity/dashboard/" aria-label="Open the dashboard: every topic in one place" title="Dashboard"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-dash"/></svg></a>'
# moving between the Parity pages starts loading the next one the moment a link is hovered or touched (browsers that can; the others as before)
SPEC = '<script type="speculationrules">{"prefetch":[{"where":{"href_matches":"/parity/*"},"eagerness":"moderate"}]}</script>'
# every video's own page, for the footer of the main page (all of them: three were missing before 21 Dec 2026)
VIDEO_LINKS = [('parity-arbitrage-explained', 'Parity Explained'), ('what-is-a-prediction-market', 'What Is A Prediction Market?'),
               ('how-does-arbitrage-work', 'How Arbitrage Works'), ('is-parity-arbitrage-crypto-trading', 'Not Crypto Trading'), ('is-parity-arbitrage-gambling', 'Is This Gambling?'), ('everybody-sees-the-game', 'Everybody Sees The Game'),
               ('founder-ceo-jd-osorio', 'Founder &amp; CEO JD Osorio'), ('how-to-start-parity-arbitrage', 'How To Start'), ('when-does-parity-start-trading', 'When Trading Starts'),
               ('2fa-setup', '2FA Setup'), ('how-to-deposit-on-parity-arbitrage', 'How To Deposit'), ('proof-of-payment', 'Proof Of Payment'),
               ('compensation-plan', 'The Compensation Plan'), ('build-your-team-of-ten', 'Build Your Team'), ('how-to-invite-without-chasing', 'Invite Without Chasing')]

# ------------------------------------------------------------------ icons (lucide, ISC licence), plus the player's own
ICONS = {
 'plane': '<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'dash': '<rect width="7" height="9" x="3" y="3" rx="1.6"/><rect width="7" height="5" x="14" y="3" rx="1.6"/><rect width="7" height="9" x="14" y="12" rx="1.6"/><rect width="7" height="5" x="3" y="16" rx="1.6"/>',
 'menu': '<line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/>',
 'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 'play': '<polygon points="6 3 20 12 6 21 6 3"/>',
 'door': '<path d="M13 4h3a2 2 0 0 1 2 2v14"/><path d="M2 20h3"/><path d="M13 20h9"/><path d="M10 12v.01"/><path d="M13 4.562v16.157a1 1 0 0 1-1.242.97L5 20V5.562a2 2 0 0 1 1.515-1.94l4-1A2 2 0 0 1 13 4.561Z"/>',
 'home': '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 'scale': '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
 'steps': '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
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

# ------------------------------------------------------------------ the videos (Parity's own 2:16 explainer, MTG's tutorials and explainers)
# The hero's words (MTG, 26 Dec 2026: "Put number 4 live", chosen from six on the private preview). True lines only: his real deposit is on the page, on video.
# Never an earning in them. HERO is his own story, so the client copies keep HERO_COPY (copykit swaps it).
HERO = ('Anyone Can Share A Link.', 'I Put In My Own $1,000.', "My real deposit is on this page, on video. First, see what Parity's AI does. <b>It&nbsp;takes&nbsp;2&nbsp;minutes.</b>")
HERO_COPY = ('Same Event. <br>Two Prices.', 'Parity Finds The Gap.',
             "Prediction markets can price the same event differently. Parity's AI is built to spot that gap before it closes. <b>See how in 2&nbsp;minutes.</b>")


def hero_words(h): return f'<h1><span class="sr">Parity Arbitrage: </span>{h[0]} <span class="g">{h[1]}</span></h1>\n <p class="lead">{h[2]}</p>'


VIDEOS = {
 # Parity's own film without its last spoken line, "Ask your referrer for their link." (MTG, 26 Dec 2026: "remove just that part"): it ended 2:12.6 to 2:14.3 over a still
 # picture, so the sound stops at 2:12.6 and the picture holds to 2:16. Everything before it is Parity's file, untouched.
 'explainer': dict(file='parity-arbitrage-explained.mp4', hd='parity-arbitrage-explained-1080p.mp4', d='2:16', iso='PT2M16S', sec=136, o='h',
   t='Parity Arbitrage Explained', bar='Parity · How It Works',
   name='Parity Arbitrage explained: how prediction market arbitrage works (2:16)',
   desc=("Parity's official 2:16 explainer: prediction markets grew from $50 billion in 2025 to over $640 billion in 2026, each platform sets "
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
     "Parity Arbitrage."),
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
# Parity explainer 1, the remake (MTG, 24 Dec 2026: "Put videos 1 and 3 live on my Parity page"): "What Is A Prediction Market?", a jar of sweets, in the
# narrator's voice, drawn in our own 3D (kit: tools/parity-explainers/kit3d/ and what01/). It took the place of the Leo one (3:02, 9:16). 16:9, so it plays in a
# laptop: in the pop-up from its card and its FAQ answer, in place on its own page. Nothing of MTG in it: the client copies play the same cut.
VIDEOS['predict'] = dict(file='what-is-a-prediction-market-explained.mp4', hd='what-is-a-prediction-market-explained-1080p.mp4', d='1:48',
   iso='PT1M48S', sec=108, o='h', by='mtg', cover='/parity/img/what-is-a-prediction-market-explained-cover-{}.webp', up='2026-12-24T15:00:00+02:00', anchor='#how',
   t='What Is A Prediction Market?', bar='Parity · Prediction Markets 101',
   name='What is a prediction market? Prediction markets explained simply, with a jar of sweets: YES, NO, the price, Kalshi and Polymarket (1:48)',
   desc=("Prediction markets explained simply, in under 2 minutes. Ask a thousand people how many sweets are in a jar and the middle of their guesses often "
         "lands surprisingly close: a prediction market points that same idea at the future. A clear question, YES or NO, each side priced between $0 and $1.00. "
         "The right answer pays $1.00, the wrong one pays nothing, and the price is what the crowd believes: YES at 60 cents means about a 60% chance. A worked "
         "example from the first test train to opening day, why you can sell at any time, what people trade on Kalshi and Polymarket, and why two crowds can "
         "price the same question differently: the gap Parity Arbitrage looks for."),
   transcript="A jar of sweets. How many are inside? Ask one person, and you get a guess. Ask a thousand people, and the middle of all those guesses often lands surprisingly close. A prediction market takes that same idea, and points it at the future. In the next two minutes, you'll know exactly how one works. It starts with a clear question. Will the new train line open by December? There are only two answers. YES, or NO. Each answer has a price, somewhere between $0 and $1.00. When the question is settled, the right answer pays $1.00. The wrong answer pays nothing. So what does the price tell you? If YES costs 60 cents, the crowd is saying: about a 60% chance. But unlike the jar of sweets, people here back their answer with real money. And the price never sits still. In October, the first test train rolls down the track. More people buy YES. 60 cents becomes 80. Then one station falls behind. 80 slips back to 70. December comes. The doors open. The first passengers step on board. YES pays $1.00. NO pays $0. And nobody had to wait for the end: you can sell at any time, at the market's price. Today, people trade questions like this on the economy, politics, sports and digital assets, on platforms like Kalshi and Polymarket. And here's the part most people miss. Every platform has its own crowd. A different crowd can mean a different price, for the very same question. So now you know. A prediction market turns a question into a price. The price is what the crowd believes. And when two crowds disagree, there's a gap. That gap is what Parity looks for. Watch the next video on this page to see how it works. And when you're ready, tap any gold Join button to create your free account.",
   tags=['what is a prediction market', 'prediction markets explained', 'how prediction markets work', 'Kalshi', 'Polymarket',
         'wisdom of the crowd', 'prediction market arbitrage', 'Parity Arbitrage'],
   moments=[[0, 'A jar of sweets: one guess, or a thousand?'], [11, 'The same idea, pointed at the future'], [18, 'A clear question, two answers: YES or NO'], [25, 'Each answer is priced between $0 and $1.00'],
            [34, 'What the price tells you: 60 cents, about a 60% chance'], [45, 'Why the price never sits still'], [47, 'A worked example: the new train line'], [58, 'Opening day: YES pays $1.00, NO pays $0'],
            [66, 'You can sell at any time'], [71, 'What people trade: Kalshi and Polymarket'], [80, 'Two crowds, two prices, one question'], [88, 'So now you know: the gap']])
# How Does The Compensation Plan Work?, the remake (MTG, 25 Dec 2026: "Put the compensation plan video live on my Parity page"): one voice teaches ten, a
# choir of 1,110 worked out at one simple $100 day, labelled AN EXAMPLE, NOT A PROMISE (kit: tools/parity-explainers/plan07/ and kit3d/). It took the place
# of the Leo one (4:46, 9:16, with Papi). 16:9, in a laptop. Nothing of MTG in it: the client copies play the same cut.
VIDEOS['plan'] = dict(file='parity-arbitrage-compensation-plan-3-levels-explained.mp4', hd='parity-arbitrage-compensation-plan-3-levels-explained-1080p.mp4', d='2:12', iso='PT2M12S', sec=132, o='h', by='mtg',
   cover='/parity/img/parity-arbitrage-compensation-plan-3-levels-explained-cover-{}.webp', up='2026-12-25T05:00:00+02:00', anchor='#plan',
   t='How Does The Compensation Plan Work?', bar='Parity · The Compensation Plan',
   name='Parity Arbitrage compensation plan explained: 9%, 4% and 2% on 3 levels, worked out with an example (2:12)',
   desc=("One person teaches a song to 10 others, and each of those 10 teaches it to 10 more. How big is the choir? That is how Parity's optional 3-level plan adds "
         "up: 9% from the people you invite, 4% from the people they invite, 2% from the people after that, always of what the team's accounts earn that day, never of "
         "their deposits. Worked out with one simple example, a $100 day for everyone: $90 + $400 + $2,000 = $2,490 on that example day, from a team of 1,110. Then real "
         "life: some people never start, some days can be lower, so teach the first steps well. To earn from your link you need at least $1,000 trading in your own "
         "account. An example, not a promise."),
   transcript="One person, singing alone. It's nice. Now imagine that person teaches the song to ten others. And each of those ten teaches it to ten more. How big is the choir? Remember that question. The answer is exactly how Parity's plan works. First: this part is optional. You can use Parity and never invite anyone. This is for the people who enjoy bringing others along. The plan has three levels. Level one, the people you invite: 9%. Level two, the people they invite: 4%. Level three, the people after that: 2%. 9% of what? Of what your team's accounts earn that day. Never of their deposits. Now, let's put numbers on it. This is only an example, with one simple number: every person in your team has a $100 day. Level one. You teach ten people. Together, $1,000. 9% of that is $90. Level two. Each of your ten teaches ten. A hundred people. $10,000. 4% is $400. Level three. Each of those hundred teaches ten. A thousand people. $100,000. 2% is $2,000. Did you notice? The smallest percentage gave the biggest number. Because that's where most of the choir is standing. Add it up. $2,490, on that example day. And you taught ten people. Real life isn't that neat. Some people sing for a week. Some never start. Some days are quiet, and some days can be lower. So don't count voices. Teach the song well. Show people the first steps. Answer their questions. Be there when they're stuck. One more thing. To earn from your link, you need at least $1,000 trading in your own account. You can't lead the choir without singing. So now you know. Nine, four, and two percent, of daily earnings, on three levels. And the choir we started with? 1,110 voices. It began with ten. Want to build yours? Tap any gold Join button, create your account, and fund it with $1,000 or more. Then teach your first person the song.",
   tags=['Parity Arbitrage compensation plan', 'Parity compensation plan explained', 'Parity referral bonus', 'Parity 3 levels 9% 4% 2%',
         'Parity Arbitrage commissions', 'Parity Arbitrage team building', 'Parity Arbitrage', 'Parity Club'],
   moments=[(0, 'One voice, alone'), (5, 'Each teaches 10 more: how big is the choir?'), (15, 'First: this part is optional'), (23, 'Three levels: 9%, 4% and 2%'), (35, '9% of what? Daily earnings, never deposits'), (41, 'The example: everyone has a $100 day'), (49, 'Level 1: 10 people, $90'), (56, 'Level 2: 100 people, $400'), (64, 'Level 3: 1,000 people, $2,000'), (73, 'The smallest percentage, the biggest number'), (79, 'Add it up: $2,490 on that example day'), (86, "Real life isn't that neat"), (94, "Don't count voices, teach the song well"), (102, 'To earn from your link: $1,000 trading in your own account'), (110, 'So now you know: 1,110 voices, and it began with 10')])
# Why Now?, the remake (MTG, 24 Dec 2026: "Put Why Now, How Do I Start and the bakery video live"): the quiet road that became a busy highway, JD Osorio's face,
# the engineer who crosses his own bridge first, and the dates ahead, in the narrator's voice (kit: tools/parity-explainers/why04/ and kit3d/). It took the
# place of the Leo one (2:32, 9:16, with Papi). 16:9, in a laptop. Nothing of MTG in it: the client copies play the same cut. It names dates: update it after
# the summit (22 to 24 January 2027), after the launch, and when the minimum changes (CLAUDE.md, "Parity roadmap watch").
VIDEOS['whynow'] = dict(file='parity-arbitrage-why-now-founder-ceo-jd-osorio-explained.mp4', hd='parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-1080p.mp4', d='1:55', iso='PT1M55S', sec=115, o='h', by='mtg',
   cover='/parity/img/parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-cover-{}.webp', up='2026-12-24T21:30:00+02:00', anchor='#now',
   t='Why Now?', bar='Parity · Why Now',
   name='Who is the founder and CEO of Parity Arbitrage? JD Osorio, prediction market growth in 2026, and why now (1:55)',
   desc=("A quiet road with two lanes, and nine months later a busy highway: that is prediction markets in 2026. Monthly trading volume went from $27 billion in "
         "January to $79.5 billion in September (the size of the traffic, not money in anyone's pocket), and traders from 660,000 to 6.8 million. Then who is building "
         "Parity: founder and CEO JD Osorio, the story from March to October, the team trading its own money first, the pre-launch start at $1,000, expected to rise to "
         "$5,000 to $10,000, the leaders summit in January and the launch expected in mid February."),
   transcript="Picture a quiet road with two lanes. Come back nine months later, and it's a wide, busy highway. That's what happened to prediction markets in 2026. In January, $27 billion was traded. In September, $79.5 billion. In a single month. What does that number mean? Think of counting every car that crosses a bridge. It tells you how busy the bridge is. It doesn't tell you how much money is in the cars. Trading volume works the same way. And the road is busier in every direction. Traders went from 660,000, to 6.8 million. For every person who was there, ten are there now. Why does that matter to Parity? More people, on more platforms, means more prices. And more prices can mean more gaps between them. So, who is building this? His name is JD Osorio. He's the founder and CEO of Parity Arbitrage, a mechanical engineer and technology entrepreneur. There's an old picture of an engineer who walks across his own bridge, before he lets anyone else use it. Parity did the same. Development began in March. In August, the team traded its own money first. In October, the doors opened to members. And that brings us to today. Parity is still in pre-launch. The platform is running, while the team polishes the back office, the onboarding and the reporting. Today, you can start with $1,000. Parity expects that minimum to rise, to between $5,000 and $10,000. Next comes the leaders summit in Panama City, in January, for qualifying members. And the official launch is expected around the middle of February. So now you know. The market is growing. The people building Parity used it first, with their own money. And the doors are open before the official launch. If you'd like to start while the minimum is $1,000, tap any gold Join button and create your free account. Take your time, and learn first.",
   tags=['Parity Arbitrage founder', 'Parity Arbitrage CEO', 'JD Osorio', 'who is behind Parity Arbitrage', 'prediction market growth', 'prediction market volume 2026', 'Parity Arbitrage',
         'Parity Panama Leaders Summit', 'Parity minimum deposit'],
   moments=[(0, 'A quiet road becomes a busy highway'), (10, '$27 billion to $79.5 billion in a single month'), (18, 'What that number means: counting cars, not money'), (29, 'Traders: 660,000 to 6.8 million'),
            (38, 'More people, more prices, more gaps'), (46, "Who is building Parity: founder and CEO JD Osorio"), (56, 'The engineer who crosses his own bridge first'), (71, 'Today: pre-launch, and $1,000 to start'),
            (88, 'The Panama leaders summit and the launch'), (96, 'So now you know')])
# How Does Arbitrage Work? (MTG, 24 Dec 2026: "Yes, put How Does Arbitrage Work live"): the idea itself, two money changers on one street, in the narrator's voice
# (kit: tools/parity-explainers/how02/). Section 01, right after What Is A Prediction Market?, whose last line sends the viewer to it. Nothing of MTG in it.
VIDEOS['arb'] = dict(file='how-does-arbitrage-work.mp4', hd='how-does-arbitrage-work-1080p.mp4', d='2:03', iso='PT2M3S', sec=123, o='h', by='mtg',
   cover='/parity/img/how-does-arbitrage-work-cover-{}.webp', up='2026-12-24T18:00:00+02:00', anchor='#how',
   t='How Does Arbitrage Work?', bar='Parity · How Arbitrage Works',
   name='How does prediction market arbitrage work? Two prices, one street, explained step by step (2:03)',
   desc=("Two money changers on the same street, the same dollar bill, two prices: buy from one, sell to the other, and that is arbitrage. Prediction markets have the "
         "same street, only they trade answers. One example, step by step: YES at 43 cents on platform A, NO at 54 cents on platform B, 97 cents for both answers, and one "
         "of them pays $1.00: a 3 cent gap, before costs. Then why not everyone does it (speed, costs, both sides under the same rules) and what Parity's technology "
         "compares, matches and checks before it acts. An example of the idea; results are never guaranteed."),
   transcript="Two money changers, on the same street. Same dollar bill. One sells it for less than the other one pays. If you noticed first, what would you do? You'd buy from one, and sell to the other. That's arbitrage. You're not guessing where the price goes tomorrow. You're using a difference that exists right now. Prediction markets have that same street. Only, instead of dollar bills, they trade answers. Let's walk through one, slowly. The question: will the final go to extra time? On platform A, YES costs 43 cents. On platform B, NO costs 54 cents. Take one of each. 43, plus 54. You've paid 97 cents, and you hold both answers. Now, the final whistle. If it goes to extra time, YES pays $1.00. If it doesn't, NO pays $1.00. Either way, one of your two answers is right. 97 cents on one side. $1.00 on the other. The space between them, 3 cents, is the gap. That's the whole idea. So why isn't everyone doing it? Three reasons. One: speed. A gap like that can close in milliseconds. Two: costs. Every trade has fees. If the fees are bigger than the gap, there's nothing left. Three: you need both sides. Think of a pair of shoes. One shoe on its own isn't half as useful. It's no use at all. And both platforms must settle the question by the same rules. That's the work Parity's technology is built for. It compares prices across platforms. It matches the same question on both sides. It checks the costs, the liquidity, the rules and the risk. And only then, it acts. So now you know. Arbitrage isn't predicting who wins. It's seeing two prices for the same thing, and acting on the difference. Simple to understand. Hard to do by hand. Results are never guaranteed, but the idea is now yours. Keep scrolling to see how it differs from crypto trading. And when you're ready, tap any gold Join button to create your free account.",
   tags=['how does arbitrage work', 'how does prediction market arbitrage work', 'what is arbitrage', 'arbitrage explained', 'arbitrage example', 'prediction market arbitrage example',
         'prediction market arbitrage', 'Parity Arbitrage', 'how does Parity Arbitrage work'],
   moments=[(0, 'Two money changers, one street, two prices'), (11, 'What arbitrage is'), (19, 'The same street, with answers'), (26, 'One question on two platforms: 43 and 54 cents'),
            (43, 'The final whistle: one answer pays $1.00'), (53, 'The gap: 3 cents'), (61, 'Why not everyone does it: speed, costs, both sides'),
            (87, "What Parity's technology does before it acts"), (101, 'So now you know')])
# Parity explainer 3, the remake (MTG, 24 Dec 2026: "Put videos 1 and 3 live on my Parity page"): "Is This Crypto Trading?", the roller coaster rider and the
# engineer with the ruler, in the narrator's voice (kit: tools/parity-explainers/kit3d/ and diff03/). It took the place of the Leo one (2:45, 9:16, the crystal
# ball and the measuring tape). 16:9, played in a laptop like explainer 1. Nothing of MTG in it: the client copies play the same cut.
VIDEOS['diff'] = dict(file='is-parity-arbitrage-crypto-trading-explained.mp4', hd='is-parity-arbitrage-crypto-trading-explained-1080p.mp4', d='2:04', iso='PT2M4S', sec=124, o='h', by='mtg',
   cover='/parity/img/is-parity-arbitrage-crypto-trading-explained-cover-{}.webp', up='2026-12-24T15:00:00+02:00', anchor='#diff',
   t='Is This Crypto Trading?', bar='Parity · Not Crypto Trading',
   name='Is Parity Arbitrage crypto trading? Prediction market arbitrage vs crypto trading: the roller coaster rider and the engineer (2:04)',
   desc=("No, and two people in a theme park show why. The rider is trading crypto: buy a coin, strap in, and hope the next move is up. Then one headline, and "
         "the floor drops away. The engineer on the ground measures one thing: the gap between the two rails. That is prediction market arbitrage: two platforms, "
         "one question, two prices, and only the distance between them matters. Four questions for both: what you do, what decides it, who keeps watch and what "
         "drives you. The engineer's job is not free of risk: a side can fail to fill, a price can move first, so every gap is checked first (costs, liquidity, "
         "settlement rules, execution risk)."),
   transcript="Two people walk into the same theme park. One buys a ticket for the roller coaster. The other one has a ruler, and a clipboard. By the end of this video, you'll know which one is trading crypto, and which one is doing arbitrage. Meet the rider. The rider is trading crypto. Buy a coin, strap in, and hope the next move is up. It climbs, and it feels wonderful. Then one headline, and the floor drops away. The rider didn't choose that drop. The rider just holds on. And the ride never closes. Charts at lunch. Charts at midnight. When it climbs, greed says buy more. When it falls, fear says get out. Now, meet the engineer, down on the ground, next to the track. The engineer doesn't care if the train is going up, or down. The engineer measures one thing: the gap between the two rails. That's prediction market arbitrage. Two platforms, one question, two prices. The only thing that matters is the distance between them. So let's ask both of them the same four questions. What do you do all day? The rider says: I guess, up or down. The engineer says: I measure. What decides how it goes? The rider: the next headline. The engineer: the maths. Who keeps watch? The rider: me, all day long. The engineer: technology, around the clock. And what drives you? The rider: hope, and fear. The engineer: a checklist. Costs. Liquidity. Settlement rules. Execution risk. If one of them fails, I don't act. The engineer's job isn't free of risk. A side can fail to fill, a price can move first. That's why every gap is checked before Parity acts. So now you know. Crypto trading asks: where will the price go? Arbitrage asks: how far apart are these two prices, right now? Two different questions. Two different jobs. If measuring makes more sense to you than guessing, you're in the right place. Tap any gold Join button to create your free account, or keep scrolling to see why the timing matters.",
   tags=['is Parity crypto trading', 'Parity Arbitrage vs crypto trading', 'prediction market arbitrage vs crypto trading', 'prediction market arbitrage',
         'what is arbitrage', 'Parity Arbitrage', 'Parity Club', 'crypto trading'],
   moments=[[0, 'Two people, one theme park'], [13, 'Meet the rider: trading crypto'], [22, 'One headline, and the floor drops away'], [28, 'The ride never closes: greed and fear'], [38, 'Meet the engineer: measuring the gap'],
            [49, 'Prediction market arbitrage: one question, two prices'], [57, 'Four questions for both of them'], [60, 'What do you do all day?'], [67, 'What decides how it goes?'], [73, 'Who keeps watch?'],
            [79, 'What drives you? Hope and fear, or a checklist'], [93, 'Not free of risk: why every gap is checked'], [102, 'So now you know: two different questions']])
# How Do I Start?, the remake (MTG, 24 Dec 2026: "Put Why Now, How Do I Start and the bakery video live"): starting is like catching a flight (booking, passport,
# luggage, receipt, board), in the narrator's voice (kit: tools/parity-explainers/start05/ and kit3d/). It took the place of Leo's "Your First Week With Parity"
# (3:00, 9:16, with Papi); the timing part of that one has its own video now, VIDEOS['timing']. 16:9, in a laptop. Nothing of MTG in it: the copies play the same cut.
VIDEOS['week'] = dict(file='how-to-start-parity-arbitrage-explained.mp4', hd='how-to-start-parity-arbitrage-explained-1080p.mp4', d='1:58', iso='PT1M58S', sec=118, o='h', by='mtg',
   cover='/parity/img/how-to-start-parity-arbitrage-explained-cover-{}.webp', up='2026-12-24T21:30:00+02:00', anchor='#start',
   t='How Do I Start?', bar='Parity · How To Start',
   name='How to start with Parity Arbitrage, step by step: create your account, 2FA, add funds, proof of payment and withdrawals (1:58)',
   desc=("If you have ever caught a flight, you already know how to start with Parity. Your booking: a free account, by invitation, no joining fee, no monthly fee. "
         "Passport control: two-factor authentication with Google Authenticator. Your luggage: USDT or USDC on ERC20 or BEP20, no deposit fee, $1,000 to start. "
         "Your receipt: the amount you sent and the transaction hash, then Submit payment for verification, and never a second payment while it is checked. Then you "
         "board: posted, trades, results. And coming home: withdrawals from $20 in up to 48 hours with a 1% fee, a 90-day hold on trading funds with 5% extra before it "
         "ends. Results change from day to day and are never guaranteed."),
   transcript="If you've ever caught a flight, you already know how to start with Parity. Booking. Passport. Luggage. Receipt. Then you board. Let's go through it, one counter at a time. First, your booking. Parity is by invitation only, and your invitation is the link you were given. Open it, and create your account. It's free. No joining fee. No monthly fee. Next, passport control. Turn on two-factor authentication, with the Google Authenticator app. It takes about a minute, and it protects your withdrawals. Now, your luggage: your funds. In your dashboard, tap Funds. Send USDT, or USDC, two digital dollars, on ERC20, or BEP20. Choose the same network on both sides, every time. There's no deposit fee, and you start with $1,000. When you hand over a suitcase, you get a slip with a number. Keep it. Here, that number is called the transaction hash. Fill in the amount you sent, paste the hash, and tap Submit payment for verification. That's how Parity knows the suitcase is yours. And while it's being checked, wait. Don't send a second payment. Then you board. Your deposit is posted to your dashboard. The next day, it trades. The day after that, you see the results. Now, a flight has one arrival time. Results don't work like that. They change from day to day, and they're never guaranteed. What about coming home? You can withdraw from $20. It takes up to 48 hours, with a 1% fee. Your trading funds have a 90-day hold. Take them out earlier, and it costs 5% extra. After 90 days, that extra charge is gone. So now you know. Create your account. Lock it. Add your funds. Send your proof. Four counters, and you're on board. Your booking is waiting. Tap any gold Join button, and create your free account today. Every step has its own video, right here on this page.",
   tags=['how to start Parity Arbitrage', 'how to join Parity Arbitrage', 'Parity Arbitrage deposit', 'Parity Arbitrage minimum deposit', 'Parity Arbitrage proof of payment',
         'Parity Arbitrage withdrawal', 'Parity Arbitrage 90 day hold', 'Parity Arbitrage sign up', 'Parity Arbitrage', 'Parity Club'],
   moments=[(0, 'If you can catch a flight, you can start'), (11, 'Your booking: a free account, by invitation'), (22, 'Passport control: two-factor authentication'), (32, 'Your luggage: add funds'),
            (44, 'The same network on both sides'), (50, 'Your receipt: the transaction hash'), (65, 'While it is being checked, wait'), (69, 'Then you board: posted, trades, results'),
            (76, 'Results change from day to day'), (84, 'Coming home: withdrawals and the 90-day hold'), (99, 'So now you know: four counters')])
# When Does My Money Start Working? (MTG, 24 Dec 2026, the same message: "the bakery video"): the three days and the 7 PM Panama cutoff as a bakery, in the
# narrator's voice (kit: tools/parity-explainers/timing06/ and kit3d/). A new video, nothing replaced: the card at the top of section 05, Timing Is Everything.
VIDEOS['timing'] = dict(file='when-does-parity-arbitrage-start-trading.mp4', hd='when-does-parity-arbitrage-start-trading-1080p.mp4', d='1:39', iso='PT1M39S', sec=99, o='h', by='mtg',
   cover='/parity/img/when-does-parity-arbitrage-start-trading-cover-{}.webp', up='2026-12-24T21:30:00+02:00', anchor='#timing',
   t='When Does My Money Start Working?', bar='Parity · Timing',
   name='When does my Parity Arbitrage deposit start trading? Posted, trades, results, and the 7 PM Panama cutoff explained (1:39)',
   desc=("You sent your deposit and your dashboard is still empty? It is just not morning yet at the bakery. A baker works in three days, and so does Parity: posted (your "
         "deposit appears in your dashboard), trades (the next day), results (the day after that). An example week from Monday to Wednesday, the daily cutoff at 7 PM "
         "Panama time and what happens after it (everything moves one day), the same moment in Nigeria, South Africa and India, and compounding with a sourdough "
         "starter: a posted profit is added to what trades next. Results go up and down, and no day is guaranteed."),
   transcript="You've sent your deposit. You open your dashboard. Nothing. Is something wrong? Probably not. It's just not morning yet at the bakery. A good baker works in three days. Today, the dough is prepared. Tomorrow, it's baked. The day after, it's on the shelf. Parity works in three days too: posted, trades, results. Posted: your deposit appears in your dashboard. Trades: the next day, those funds go to work. Results: the day after that, you see how it went. Let's try it. You send your deposit on Monday afternoon. It's posted on Monday. It trades on Tuesday. And on Wednesday, the results are in. But every bakery has a closing time. At Parity, it's 7 in the evening, Panama time. Send your deposit after 7 on Monday, and it's normally posted on Tuesday. It trades on Wednesday, and you see the results on Thursday. Nothing is lost. Everything simply moves one day. Not in Panama? The timing section on this page shows you what 7 o'clock is on your own clock. Now, the part people love. A baker who makes sourdough keeps a little of today's dough, to start tomorrow's bread. When a profit is posted to your account, the same thing happens. It's added to what trades next, automatically. That's called compounding. And just like bread, not every day turns out the same. Results go up and down, and no day is guaranteed. So now you know. Posted, trades, results. One day after the other. And if you want today to count, send it before 7. Haven't started yet? Tap any gold Join button, and create your free account. Already a member? Go to Funds, and check your clock first.",
   tags=['when does Parity start trading', 'Parity Arbitrage deposit not showing', 'how long does a Parity deposit take', 'Parity 7 PM Panama cutoff', 'Parity Arbitrage compounding',
         'Parity Arbitrage deposit', 'Parity Arbitrage results', 'Parity Arbitrage', 'Parity Club'],
   moments=[(0, 'Deposit sent, dashboard empty?'), (8, 'A good baker works in three days'), (20, 'Posted, trades, results'), (29, 'An example: sent on Monday afternoon'), (39, 'Closing time: 7 PM, Panama time'),
            (45, 'Sent after 7? Everything moves one day'), (56, 'Not in Panama? Check your own clock'), (61, 'Compounding: a little of today\'s dough'), (75, 'Not every day is the same'), (81, 'So now you know')])
# Is This Gambling? (MTG, 25 Dec 2026: "crystal clearly differentiate between what parity arbitrage is doing and gambling ... a very very strong argument";
# he saw the film first, then "Put it live"): the roulette table and one coin, in the narrator's voice (kit: tools/parity-explainers/luck08/ and kit3d/).
# A new video, nothing replaced: the second card in section 02, right under Is This Crypto Trading? 16:9, in a laptop. The copies play the same cut.
VIDEOS['luck'] = dict(file='is-parity-arbitrage-gambling.mp4', hd='is-parity-arbitrage-gambling-1080p.mp4', d='2:28', iso='PT2M28S', sec=148, o='h', by='mtg',
   cover='/parity/img/is-parity-arbitrage-gambling-cover-{}.webp', up='2026-12-25T18:00:00+02:00', anchor='#diff',
   t='Is This Gambling?', bar='Parity · Is This Gambling?',
   name='Is Parity Arbitrage gambling? Arbitrage vs gambling explained with a roulette wheel and one coin (2:28)',
   desc=("Put $1 on all 37 numbers of a roulette wheel and you still lose $1 on every spin: $37 in, $36 back. A gamble means you pick a side, luck decides, and in a "
         "casino the odds favour the house. Then one coin: the gambler buys heads and hopes, while someone else buys heads for 45 cents and tails for 51 cents, 96 cents "
         "for both, and one of them pays $1.00. Arbitrage only starts when the numbers add up first (example prices, before costs). It is not free of risk: a side can fail to "
         "fill, a price can move first, two platforms can settle differently, so the costs, the rules and the risk are checked first. And one question to use "
         "anywhere: do I need to be right about what happens next?"),
   transcript="Put $1 on every number of a roulette wheel. All 37 of them. You can't miss. So, how much do you win? Nothing. You paid $37. The winning number gives you back $36. You covered everything, and you still lost a dollar. Every single spin. Remember that dollar. It's the difference between gambling, and arbitrage. So what makes something a gamble? Three things. You pick a side. Luck decides the rest. And in a casino, the odds are set so that, over time, the house wins. Let's make it simple, with one coin. The gambler buys one ticket: heads. Fingers crossed. If it's heads, it's a party. If it's tails, the money is gone. The gambler needs to be right. Now, meet someone else. Same coin. Same toss. But she isn't looking at the coin. She's looking at the prices. At the blue window, heads costs 45 cents. At the gold window, tails costs 51. And the right ticket pays $1.00. So she buys both. 45, plus 51. 96 cents. Up goes the coin. Heads? She gets $1.00. Tails? She gets $1.00. She never needed to know. Now put the two side by side. At the roulette table, you cover everything: $37 in, $36 back. With two different prices, you cover both sides: 96 cents in, 100 back. The casino's numbers are against you before the wheel even spins. Arbitrage only starts when the numbers add up first. That's what Parity's technology is built for. It doesn't ask who will win. It looks for the same question, at two different prices. Then it checks the costs, the rules and the risk, before it acts. Is it free of risk? No. Nothing that involves money is. One side can fail to fill. A price can move first. Two platforms can settle differently. But you can test every stone before you step on it. You can't test luck. So here's a question you can use anywhere. Do I need to be right about what happens next? If the answer is yes, it's a bet. Buy only one side, and hope? That's a bet too. Arbitrage takes both sides, or it takes nothing. So now you know. A gambler needs a winner. Arbitrage needs a gap. One crosses their fingers. The other one checks the numbers. If you'd rather check the numbers, you're in the right place. Tap any gold Join button to create your free account, or keep scrolling to learn more first.",
   tags=['is Parity gambling', 'is arbitrage gambling', 'arbitrage vs gambling', 'is prediction market arbitrage gambling', 'prediction market arbitrage',
         'Parity Arbitrage', 'Parity Club'],
   moments=[(0, '$1 on every number of the wheel'), (8, '$37 in, $36 back: that lost dollar'), (22, 'What makes something a gamble?'), (32, 'One coin: the gambler buys heads'), (45, 'Someone else looks at the prices'),
            (61, 'She buys both: 96 cents'), (74, 'Side by side: the roulette table and two prices'), (93, "What Parity's technology looks for"), (104, 'Is it free of risk? No'), (118, 'One question you can use anywhere'), (131, 'So now you know')])
# Build Your Team Of Ten (MTG, 29 Dec 2026: "Put it live on my website, simply don't put it on my client's template. Put it above the "Quick Answers"
# section such that it has it's own prominent section"): his coaching for team builders, in his own voice (kit: tools/parity-explainers/lead09/). Its section
# is #lead (sections.py). The client copies play their own cut of it (COPY below): "I want my clients to also have the same video ... but without my branding".
VIDEOS['lead'] = dict(file='how-to-build-a-parity-arbitrage-team.mp4', hd='how-to-build-a-parity-arbitrage-team-1080p.mp4', d='4:56', iso='PT4M56S', sec=296, o='h', by='mtg',
   cover='/parity/img/how-to-build-a-parity-arbitrage-team-cover-{}.webp', up='2026-12-29T12:00:00+02:00', anchor='#v-lead',
   t='Build Your Team Of 10', bar='Parity · Build Your Team Of 10',
   name='How to build a strong Parity Arbitrage team: 7 simple steps to find your 10 leaders, with MTG (4:56)',
   desc=("If one person ever joined through your link, you are already a leader. MTG's seven steps to build a strong team: know your why, stay up to date, lead by example, "
         "show many and find your 10, duplicate yourself, build with partners, and lift them up. With pictures anyone can follow: a child learning to ride a bicycle, a "
         "franchise kitchen, and one small seed that becomes a forest. The steps work in any business you build. Building a team is optional, and nobody is promised money."),
   transcript="Hi, my name is MTG, Your Digital Architect. First of all, thank you for taking the time to watch this video. Let me ask you something. Has anyone ever joined anything through your link? Even one person? Then you are already a leader. You don't need to be famous. You don't need to be a celebrity, or an influencer. One person trusted you, and followed you. That's an organization. So take yourself seriously, from day one. And think about it. You opened your account, you funded it, you sent your proof of payment, and it started trading. So you already know enough to show the next person. Here's how to build, in seven steps. Step one: know your why. What brought you here? Is it the debt you want to settle? The school fees? That house? That car? Is it lobola, for the person you want to marry? Write it down, and turn it into a goal. And if you miss it, don't kick yourself. Learn, and go again. Step two: stay up to date. Follow the company's official social media pages. Join the official Telegram channel, and the official groups. That's where you get the announcements, the Zoom links, and the marketing material. Then show up on the live sessions, and learn the basics. You don't have to be technical, and you're not the support team. When you don't know something, just say: 'I don't know, let's find out together.' Step three: lead by example. Your team won't do what you tell them. They'll do what they see you do. If you skip the live calls, so will they. If you don't share the links, neither will they. So keep everything simple enough to copy. And do a little every day, because a little every day beats a lot, once in a while. Step four: show many, and find your ten. Speaking to ten people doesn't give you ten leaders. Your ten may come from twenty people, from fifty, or from a hundred, and you never know who they are. So don't chase, and don't beg. Be a magnet: share what you're learning, because people follow people who teach them something. Show them what you did. Be honest about the costs and the risks, and never promise anyone money. Then let them decide. Step five: duplicate yourself. It's a big word for something simple. Think of a child learning to ride a bicycle. If you push that bicycle every day, now you have a job. But teach that child to pedal, and off they go. It's the same with your team. If you do everything for them, every withdrawal, every new sign up, they will always come back to you. So first, you do it, and they watch. Then they do it, and you watch. Then they teach someone else. Remember, you came here for an income stream, not for another full-time job. Step six: build with partners. We don't have uplines and downlines. We have business partners, building together. You're not their boss, and you're not their parent. So don't push, and don't control. They know their own why, and they took their own risk. Treat them as adults, because respect goes both ways. Think of a franchise. They train you, and they give you the recipes. But once your doors open, it's your kitchen. You're in business for yourself, but not by yourself. Step seven: lift them up. Answer their questions. Share the videos. Celebrate their first small win. Praise them in front of everyone, and correct them in private. And look for your builders, even if they're more than ten. When they come halfway, meet them there, and go even further. Then go to the live events together, because some things you can only feel in the room. And when someone in your team does better than you, be happy. I get excited when that happens, because now I can learn from them too. Joining first doesn't make me smarter. It only means I joined first. Zig Ziglar said it best: you can have everything in life you want, if you will just help enough other people get what they want. And these seven steps work in any business you ever build, not only this one. Look at this one little seed. Plant it, water it, and give it time. One day, it gives you ten more seeds. Plant those ten, and teach others to plant theirs. That's how one small seed becomes a whole forest. So, let's recap. Know your why. Stay up to date. Lead by example. Show many, and find your ten. Teach them, so they can teach others. Treat them as partners. And lift them up. Here's your homework for tonight. Write down ten names. Then call the first one, and show them what you did. Everything you need to show them is right here on this page, step by step. And if you're not a member yet, tap any gold Join button, and start today. We learn best when we teach others. It pays to pay attention, and take action. This is education, not financial advice, so always do your own research. Thank you for watching to the end. And thank yourself for taking massive action. You are the best, and I'll see you in the next one.",
   tags=['how to build a team in network marketing', 'how to build a Parity Arbitrage team', 'team building tips', 'leadership for beginners', 'duplication in network marketing',
         'how to find leaders for your team', 'Parity Arbitrage', 'Parity Club'],
   moments=[(0, 'Hi, my name is MTG'), (9, 'One person joined? You are a leader'), (38, 'Step 1: Know your why'), (57, 'Step 2: Stay up to date'), (81, 'Step 3: Lead by example'),
            (99, 'Step 4: Show many, find your 10'), (126, 'Step 5: Duplicate yourself, like a bicycle'), (157, 'Step 6: Build with partners'), (176, 'Think of a franchise'),
            (186, 'Step 7: Lift them up'), (231, 'One small seed becomes a forest'), (245, 'The seven steps again'), (259, 'Your homework: write down 10 names')])
# How To Invite Without Chasing (MTG, 29 Dec 2026: "Put both live", the video and the Team Room): his second coaching video, in his own voice (kit:
# tools/parity-explainers/invite10/). A card in #lead, its own page, the dashboard, the downloads, the app, the Team Room; the copies play their own cut.
VIDEOS['invite'] = dict(file='how-to-invite-people-without-chasing.mp4', hd='how-to-invite-people-without-chasing-1080p.mp4', d='4:54', iso='PT4M54S', sec=294, o='h', by='mtg',
   cover='/parity/img/how-to-invite-people-without-chasing-cover-{}.webp', up='2026-12-29T20:00:00+02:00', anchor='#lead',
   t='Invite Without Chasing', bar='Parity · Invite Without Chasing',
   name='How to invite people to your business without chasing them: the exact words to send, in 6 simple steps, with MTG (4:54)',
   desc=("Invite people to your business the way you invite them to your birthday. MTG gives you the exact words, in six simple steps: start with the person, not the link; wait for "
         "the yes; follow up once; ask what they liked best; tell the truth, every time; and say thank you for a no. Plus the first thing to do when somebody says yes. Building a "
         "team is optional, and nobody is promised money."),
   transcript="Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video. Have you ever seen someone you know coming down the street, and you crossed to the other side? Because you just knew they were going to sell you something. Well, let's make sure that person is never you. In this video, I'll give you the exact words to use. The first message. The follow up. And what to say when somebody says no. But first, let's change one thing. You're not selling, and you're not begging. You're inviting. Think about your birthday. When you invite people to your party, do you chase them down the road? No. You tell them what's happening, and you leave it with them. If they come, you're happy. If they can't come, you still love them. Invite people to your business in exactly the same way. Here's how, in six steps. Step one: start with the person, not the link. When a link arrives before a hello, people don't open it. So greet them. Ask how they are, and really listen. Then send this. Hi Sam, how have you been? I've joined something called Parity, and I thought of you. Can I send you a short video that explains it? That's all. No link, and no long story. Just one question, that they can answer in one second. And if there's a true reason you thought of them, say it. Sam, you're so good with people. One honest compliment, only if you mean it. Step two: wait for the yes. It's like knocking on someone's door. You knock, and you wait. You don't climb in through the window. And when they say yes, send one video. Not seven videos, and three voice notes. Just one. And say this. Thank you, Sam. This video explains it better than I can. Watch it, and tell me what you like best. When do you think you'll have time? Did you hear that last question? Sam chooses the time. So now you know exactly when to follow up. Step three: follow up once, like a friend. People are busy. They have work, and children, and supper on the stove. So no reply doesn't mean no. If Sam gave you a time, keep to it. If not, give it two days. Then say this. Hi Sam, did you get a chance to watch the video? No rush. I'd love to hear what you liked best. Then leave it there. One reminder is a follow up. Ten reminders is a chase. Step four: ask what they liked best. Most people ask: so, what do you think? And their friend becomes a judge, looking for what's wrong. So ask this instead. What did you like best? Now they're telling you what matters to them. So stop talking, and listen. Then ask: from one to ten, how interested are you? If they say six, don't ask why it's not a ten. Ask: what would you like to know, to make it a seven? And send only that. Step five: tell the truth, every time. If they ask what it costs, say: it starts with $1,000. And like anything you put money into, there are risks, so read everything first. If they ask how much they will make, say: I can't promise you that, but I can show you how it works. If they ask whether you earn something too, say: yes, I can, and here's the plan. And when you don't know, say: good question, let me find out. People may forget what you said, but they'll remember that you were honest. Step six: say thank you for a no. Because you will hear it, and that's fine. Just say: no problem at all, Sam. Thank you for taking the time to look. Then ask about the children, and mean it. The friendship comes first. A no today is only a no for today. So leave your door open, and your light on. And when somebody says yes? Don't disappear. First, ask them: why did you say yes? And write it down, because one day they'll need to hear it again. Then open the page together, and go through it with them, step by step. And before you say goodbye, agree on when you'll talk again. So, how many people should you invite? Two a day. That's all. Two real conversations a day is fourteen in one week. And you never had to chase anybody. Let's recap. Start with the person. Wait for the yes. Follow up once. Ask what they liked best. Tell the truth. And say thank you for a no. Now it's your turn. Choose one name from your list of ten, and send the first message today. All these messages are written out for you in the Team Room, ready to copy. Just change the words, so that they sound like you. We learn best when we teach others. It pays to pay attention, and take action. This is education, not financial advice, so always do your own research. Thank you for watching to the end. And thank yourself for taking massive action. You are the best, and I'll see you in the next one.",
   tags=['how to invite people to your business', 'how to invite people without being pushy', 'what to say when inviting people to network marketing', 'network marketing invitation message',
         'how to follow up with prospects', 'what did you like best', 'Parity Arbitrage', 'Parity Club'],
   moments=[(0, 'Hi, my name is MTG'), (32, "You're not selling. You're inviting"), (49, 'Step 1: The person, not the link'), (60, 'The first message, word for word'), (84, 'Step 2: Wait for the yes'), (115, 'Step 3: Follow up once'), (143, 'Step 4: What did you like best?'), (160, 'From 1 to 10, how interested?'), (171, 'Step 5: Tell the truth'), (202, 'Step 6: Say thank you for a no'), (222, 'When somebody says yes'), (239, 'Two people a day'), (249, 'The six steps again'), (259, 'Your turn: one name, today')])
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
CLEAN = {'explainer', 'predict', 'arb', 'whynow', 'diff', 'luck', 'week', 'timing', 'plan'}
# On MTG's page only (29 Dec 2026): copykit.base() takes these out before it builds a copy, and their section goes with them (sections.py draws it only
# when the video is there). The video pages, the dashboard, the downloads and the app are MTG's own too, so they keep them.
OWN = set()        # empty since the client cut of the coaching video (the same day)
COPY = {
 'twofa': dict(file='parity-arbitrage-2fa-setup-client.mp4', hd='parity-arbitrage-2fa-setup-client-1080p.mp4', d='2:28', iso='PT2M28S', sec=148,
               poster='/parity/img/parity-arbitrage-2fa-setup-client-poster.webp'),
 'proof': dict(file='parity-arbitrage-proof-of-payment-client.mp4', hd='parity-arbitrage-proof-of-payment-client-1080p.mp4', d='2:04', iso='PT2M4S', sec=124,
               poster='/parity/img/parity-arbitrage-proof-of-payment-client-poster.webp'),
 'deposit': dict(file='parity-arbitrage-deposit-tutorial-client.mp4', hd='parity-arbitrage-deposit-tutorial-client-1080p.mp4', d='4:03', iso='PT4M3S', sec=243,
                 poster='/parity/img/parity-arbitrage-deposit-tutorial-client-poster.webp'),
 'lead': dict(file='how-to-build-a-parity-arbitrage-team-client.mp4', hd='how-to-build-a-parity-arbitrage-team-client-1080p.mp4', d='4:52', iso='PT4M52S', sec=292),
 'invite': dict(file='how-to-invite-people-without-chasing-client.mp4', hd='how-to-invite-people-without-chasing-client-1080p.mp4', d='4:52', iso='PT4M52S', sec=292),
 'game': dict(file='parity-everybody-sees-the-game-9x16-720p.mp4', hd='parity-everybody-sees-the-game-9x16.mp4', d='1:57', iso='PT1M57S', sec=117),
}
COVER = '/parity/img/parity-arbitrage-explained-cover-{}.webp'
POSTER = '/parity/img/parity-arbitrage-2fa-setup-poster.webp'
poster = lambda v: v.get('poster', POSTER)
# the picture the pop-up shows while a video loads: a vertical video's poster, a wide one's cover (it opens in the pop-up's laptop)
popic = lambda v: poster(v) if v['o'] == 'v' else v.get('cover', COVER).format(960)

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

def lead_video():
    """MTG's coaching video in the big laptop of its own section: it is wide, so it plays right there, like the explainer at the top"""
    v = VIDEOS['lead']
    s640, s768, s960, s1280 = (v['cover'].format(w) for w in (640, 768, 960, 1280))
    img = (f'<img src="{a(s640)}" srcset="{a(s640)} 640w, {a(s768)} 768w, {a(s960)} 960w, {a(s1280)} 1280w" sizes="(max-width:700px) 86vw, 620px" width="1280" height="720" '
           'loading="lazy" decoding="async" alt="Build Your Team Of 10: seven people, each with a small plant, in front of the forest that grew from one seed">')
    btn = (f'<button type="button" class="vplay pulse" data-code="lead" data-src="{med(v["file"])}" data-src-hd="{med(v["hd"])}"{lite_attr(v["file"])} '
           f'aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}"><span class="pbtn">{ic("pf")}</span></button>')
    return (f'<figure class="vid mtgp" id="v-lead"><div class="pl pl-h"><div class="pl-dev">{bar(v["bar"], v["d"])}<div class="pl-scr">{img}{btn}</div></div>'
            '<i class="pl-deck" aria-hidden="true"><i></i></i></div></figure>')

# ------------------------------------------------------------------ words
TITLE = 'Parity Arbitrage Explained By A Member Who Put In $1,000'
DESC = ("I joined Parity Club with my own $1,000 and filmed it. Here's what Parity Arbitrage is, how it works, the terms and every step, in plain words.")
TITLE_COPY = 'Parity Arbitrage: Join Parity Club With MTG ($1,000 To Start)'          # the copies': copykit puts their name in it
DESC_COPY = ('What is Parity Arbitrage (Parity Club)? AI built to spot price gaps between prediction markets like Polymarket and Kalshi. '
        'Not crypto trading. $1,000 to start.')
assert max(len(DESC), len(DESC_COPY)) <= 160 and len(TITLE) <= 60, (len(DESC), len(TITLE))                         # search shows about 160 characters (21 Dec 2026 audit)
# Search and AI search (MTG, 15 Dec 2026: "make sure it's optimised for search engines discovery plus AI search results ... Don't change
# anything on the front end"): the phrases people type about Parity. Head tags and structured data only; the page itself stays as approved.
KEYWORDS = ['Parity Arbitrage', 'when does Parity Arbitrage start trading', 'how to start with Parity Arbitrage', 'Parity Club', 'parity.club', 'what is Parity Arbitrage', 'how does Parity Arbitrage work', 'how does arbitrage work', 'how does prediction market arbitrage work', 'how to join Parity Arbitrage',
            'Parity Arbitrage sign up', 'Parity Arbitrage invitation link', 'Parity Arbitrage minimum deposit', 'Parity Arbitrage $1,000',
            'Parity Arbitrage withdrawal', 'Parity Arbitrage fees', 'Parity Arbitrage USDT deposit', 'Parity deposit verification', 'Parity transaction hash', 'Parity proof of payment', 'Parity Arbitrage 90 day hold',
            'prediction market arbitrage vs crypto trading', 'is Parity gambling', 'arbitrage vs gambling', 'Parity Arbitrage $10,000', 'Parity Arbitrage compensation plan', 'Parity commission eligibility', 'Parity deposit posting time', 'Parity trading cycle', 'Parity 7 PM cutoff', 'Parity Panama time', 'when do Parity results post', 'Parity automatic compounding', 'Parity minimum trading balance', 'Parity referral commission requirements', 'Parity comp plan', 'Parity referral bonus', 'Parity Arbitrage 2FA', 'Parity Arbitrage login', 'what is a prediction market', 'prediction markets explained', 'parity.club account', 'Parity Arbitrage $5,000', 'Parity Panama Leaders Summit', 'prediction market arbitrage', 'Polymarket Kalshi arbitrage',
            'AI arbitrage platform', 'cross-platform arbitrage', 'JD Osorio', 'Eduardo Castillo', 'who is behind Parity Arbitrage', 'Parity Arbitrage founder', 'Parity Arbitrage CEO', 'Parity Arbitrage founder and CEO', 'Parity Arbitrage owner', 'who owns Parity Arbitrage', 'JD Osorio Parity Arbitrage', 'Parity Club founder', 'Parity Arbitrage CTO',
            'prediction market growth 2026', 'prediction market volume', 'is Parity Arbitrage legit', 'Parity Arbitrage review', 'Parity Arbitrage legit or not',
            'do I have to recruit Parity', 'how to buy USDT for Parity', 'what is Polymarket', 'what is Kalshi', 'Polymarket vs Kalshi', 'is Parity a crypto coin', 'Parity Arbitrage explained', 'Parity Arbitrage member review', 'how to build a Parity Arbitrage team', 'how to invite people to Parity Arbitrage', 'MTG']
# the link preview's words (MTG, 22 Dec 2026: the "Watches The Gap" version; tools/parity/covers.py OG draws its picture)
OG_T = 'Everyone Watches The Game. Parity Watches The Gap.'
OG_D = "I joined with my own $1,000 and filmed it. What Parity Arbitrage is, how it works and every step, in plain words. By invitation."
OG_D_COPY = 'AI that spots price gaps between prediction markets. Not crypto trading. $1,000 to start, by invitation. See how it works in 2 minutes.'

# The sample prices on the tape come from the ticker in Parity's own video (labelled as samples on the page)
TAPE = [('S&amp;P 500 &gt; 7,400', '47&cent;', 'up', '0.8'), ('NBA FINALS · GAME 7', '71&cent;', 'up', '3.1'), ('CPI &ge; 3.0% · JAN', '38&cent;', 'dn', '1.4'),
        ('UK ELECTION TURNOUT', '55&cent;', 'up', '0.1'), ('OIL &gt; $80 · Q1', '29&cent;', 'dn', '2.3'), ('EPL WINNER', '34&cent;', 'up', '2.0'),
        ('GOLD &gt; $3K', '66&cent;', 'up', '1.2'), ('RATE HIKE · DEC', '5&cent;', 'dn', '0.1')]

# The terms, up front (MTG, 15 Dec 2026: "make my page more compelling, more clearer ... optimised for conversions and rankings", from Parity's
# program materials in his screenshots). Never the program's daily payout range (1.2% to 2.3%): a return figure, like the ROI.
# (icon, term, its value, the detail); a fifth value 'new' puts the small gold New badge on a tile (the two terms Parity changed on 21 Dec 2026).
TERMS = [('gift', 'Joining Fee', 'Free', 'No monthly fee either. Creating your account costs nothing.'),
         ('wallet', 'Deposit In', 'USDT Or USDC', 'On ERC20 or BEP20, with no deposit fee.'),
         ('trend', 'First Deposit', MIN, f'The minimum, for now. It is expected to rise to {RISE}.'),
         ('plus', 'Adding More', f'From {ADD_MIN}', 'Once your account is funded.', 'new'),
         ('clock', 'Withdrawals', f'From {WD_MIN}', 'In every withdrawal category. Processed in up to 48 hours, with a 1% fee.', 'new'),
         ('hourglass', 'Hold Period', '90 Days', 'From each deposit. Taking trading funds out early costs an extra 5% (6% in total); after 90 days, no early charge.'),
         ('coins', 'Commissions', 'Any Time', f'No 90-day rule. The {WD_MIN} minimum withdrawal applies.')]
TERMS_COPY = TERMS
TERMS = [('gift', 'Joining Fee', 'Free', "Creating your account costs nothing, and there's no monthly fee."),
         ('wallet', 'Deposit In', 'USDT Or USDC', 'Two digital dollars. Send them on ERC20 or BEP20 (two networks, like two roads to the same town), with no deposit fee.'),
         ('trend', 'First Deposit', MIN, f"That's the minimum for now, and it's what I started with. It's expected to rise to {RISE}."),
         ('plus', 'Adding More', f'From {ADD_MIN}', 'Once your account is funded.', 'new'),
         ('clock', 'Withdrawals', f'From {WD_MIN}', 'In every withdrawal category. Processed in up to 48 hours, with a 1% fee.', 'new'),
         ('hourglass', 'Hold Period', '90 Days', 'Counted from each deposit. You can take trading funds out earlier, but it costs an extra 5% (6% in total). After 90 days, that extra charge is gone.'),
         ('coins', 'Commissions', 'Any Time', f'If you share Parity and earn them, there is no 90-day wait. The {WD_MIN} minimum withdrawal applies.')]
# crypto trading against prediction market arbitrage, the topics of Quick Answers and the doors: sections.py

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
STORY = [('Mar 2026', 'Development Begins', 'JD Osorio starts building Parity.'),
         ('Aug 2026', 'Own Capital First', 'The team trades its own money first.'),
         ('Oct 2026', 'Open To Members', 'The platform launches for members.')]
FOUNDER = ("JD Osorio is the founder, owner and CEO of Parity Arbitrage: a mechanical engineer and technology entrepreneur who, Parity says, worked with Binance "
           "as a technology contractor. Eduardo Castillo is co-founder and CTO.")

FAQ_COPY = [                                                # the copies' answers; MTG's own are FAQ, further down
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
 ('Is Parity gambling?',
  "No. A gambler picks one side and needs luck to be right, and in a casino the odds favour the house: put $1 on all 37 numbers of a roulette "
  "wheel and you get $36 back for your $37. Prediction market arbitrage takes both sides of the same question, and only when the two prices add up to "
  "less than the payout, so it does not need to know who wins. It is not free of risk: a side can fail to fill, a price can move first, and two "
  "platforms can settle differently. That is why the costs, the rules and the risk are checked first."),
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
FAQ_COPY += [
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
             'How does prediction market arbitrage work?', 'What is a prediction market?', 'Is Parity crypto trading?', 'Is Parity gambling?',
             'Who is the founder and CEO of Parity Arbitrage?', 'How big are prediction markets?',
             'What are the minimum deposit and withdrawal amounts?', 'Do I earn commissions just by sharing my link?',
             'How do I submit my proof of payment?', 'When will my deposit show, and when does it start trading?',
             'How is my account protected?', 'Are returns guaranteed?', 'When does Parity launch?',
             'I already have an account. Where do I log in?', 'Can I talk to someone first?']
assert sorted(FAQ_ORDER) == sorted(q for q, _ in FAQ_COPY), 'every question in FAQ_ORDER once'
FAQ_COPY.sort(key=lambda qa: FAQ_ORDER.index(qa[0]))

# ------------------------------------------------------------------ the answers in MTG's own words (30 Dec 2026), in the order a buyer asks. His page only: the copies
# answer with FAQ_COPY. Every fact is the same in both: change a fact in both. The FAQPage search data follows the list the page shows.
# The first sentence of each is the whole answer, so that a search or an AI assistant can quote it on its own.
_c = dict(FAQ_COPY)
FAQ = [
 ('What is Parity Arbitrage?',
  "Parity Arbitrage, also called Parity or Parity Club, is an AI-powered platform built to find and act on price gaps between prediction markets, where the "
  "same question can have two different prices on two platforms. In plain words: it looks for the same thing at two prices, and acts on the difference. It "
  "was founded by JD Osorio (CEO) and Eduardo Castillo (CTO), and its official website is parity.club. I'm a member, so this page is my own explanation of it."),
 ('How much do I need to start?',
  f"{MIN} today, and that's what I started with. {ELIG} is also the trading balance Parity asks you to keep in your own account if you want to earn "
  f"commissions. Parity's materials say the minimum is expected to rise to {RISE}, with no date yet. Once your account is funded, you can add more from {ADD_MIN}."),
 ('Is Parity Arbitrage legit?',
  "It's the right question to ask, so here is what I can show you. Parity names the people behind it: JD Osorio, founder and CEO (his photo is on this page), "
  "and Eduardo Castillo, co-founder and CTO. Parity says the team traded its own money first, from August 2026, before it opened the platform to members in "
  "October 2026, and that no commissions are paid from member deposits. Withdrawals are protected by 2FA and, under Parity's terms, processed in up to 48 "
  "hours. Parity plans to register the company in Panama. And I put in my own $1,000 and filmed it, from Binance to my credited balance: that video is "
  "on this page. Still have questions? I'm one WhatsApp message away."),
 ("I've never bought crypto. Can I still join?",
  "Yes. Parity takes USDT or USDC. Think of them as digital dollars: 1 USDT is worth about $1. You can get them on an exchange such as Binance. From there, "
  "my own deposit video takes you by the hand: which network to choose, why I sent $1,001, where to find the transaction hash, and how to submit the proof "
  "of payment. Stuck on a step? I'm one WhatsApp message away."),
 ('Do I have to recruit anyone?',
  f"No. Inviting people is optional, and your own account doesn't need a team. {TEAM_SO_FAR} If you do choose to share Parity, the 3-level plan pays "
  f"referral bonuses daily, and you need a {ELIG} trading balance in your own account to earn them."),
 ('How do I join Parity?',
  "You can only join Parity by personal invitation, and my link is yours. Tap Join Parity Now: Parity's sign-up page opens in a new tab, with me as your "
  f"inviter. Creating your account is free (no joining fee, no monthly fee). Then turn on 2FA, tap Funds in your dashboard, make your deposit ({MIN} to "
  "start), and submit your proof of payment."),
 ('How do deposits and withdrawals work?',
  "You deposit in USDT or USDC, on ERC20 or BEP20, under Funds in your dashboard, and there is no deposit fee. Then you submit your proof of payment on the "
  f"same page: fill in Amount sent / to send and your Transaction hash, and tap Submit payment for verification. Your first deposit is {MIN} or more; after "
  f"that you can add from {ADD_MIN}. Withdrawals start at {WD_MIN}, in every withdrawal category, take up to 48 hours, and cost 1%. Each deposit has a 90-day "
  "hold: if you take trading funds out earlier, it costs an extra 5% (6% in total), and after 90 days that extra charge is gone. "
  f"Commissions can be withdrawn any time, from {WD_MIN}."),
 ('How does prediction market arbitrage work?',
  "You buy both answers to the same question, on two platforms, when together they cost less than the $1.00 the right answer pays. In Parity's own example, "
  "YES costs 41 cents on one platform and NO costs 55 cents on another: 96 cents together. However the event ends, one of the two is right and pays $1.00. "
  "The 4 cents in between, before costs, are the gap. Before it acts, Parity's AI is built to check the trading costs, the liquidity (can both sides "
  "really be bought at that price?) and the settlement rules (will both platforms decide the answer in the same way?). It's an example of the idea, not a "
  "promise of results."),
 ('What is a prediction market?',
  "It's a place where people buy and sell YES or NO on real questions about the future: elections, sports, the economy, the weather. Each side costs between "
  "$0 and $1.00, and the right answer pays $1.00. The price is the crowd's best guess: YES at 70 cents means the crowd sees about a 70% chance. And because "
  "every platform has its own crowd, the same question can have a different price somewhere else. That difference is the gap Parity is built to find."),
 ('What are Polymarket and Kalshi?',
  "They are two of the biggest prediction markets today. Kalshi is regulated in the United States, and Polymarket is built on a blockchain. On both, people "
  "buy YES or NO on the same kind of questions, but each platform sets its own prices, like two shops on the same street. "
  "Comparing those prices, around the clock, is the job Parity's technology is built for."),
 ('Is Parity crypto trading?',
  "No, and it isn't a new coin either. Crypto trading bets on a coin going up or down. Parity doesn't try to predict anything: it looks for moments when two "
  "prediction market platforms price the same outcome differently, then checks the costs and the rules on both sides before it acts. "
  "You fund your account with digital dollars (USDT or USDC), and I think that's why people mix the two up."),
 ('Is Parity gambling?', _c['Is Parity gambling?']),
 ('Who is the founder and CEO of Parity Arbitrage?', _c['Who is the founder and CEO of Parity Arbitrage?'].replace(
  'Panama is the planned jurisdiction of incorporation.', 'Parity plans to register the company in Panama.')),
 ('How big are prediction markets?', _c['How big are prediction markets?']),
 ('What are the minimum deposit and withdrawal amounts?', _c['What are the minimum deposit and withdrawal amounts?']),
 ('Do I earn commissions just by sharing my link?',
  f"Not on its own. To earn from your personal referral link, Parity asks you to keep a trading balance of at least {ELIG} in your own account. Registering "
  f"and sharing your link isn't enough by itself. If you've registered but haven't funded yet, or you're below {ELIG}, go to Funds, the Deposit section of "
  "your dashboard, when you're ready. Commission eligibility is subject to the club's terms and conditions."),
 ('Do you earn something if I join?',
  "Yes, I can, and I'd like you to hear it from me. If you join with my link and your account earns, Parity's plan pays me a referral bonus, worked out on "
  "your account's daily income, never on your deposit. The whole plan is on this page. And it's one more reason to take your time: I'd "
  "rather have you understand Parity first, and join only if it makes sense to you."),
 ('How do I submit my proof of payment?', PROOF_TEXT),
 ('When will my deposit show, and when does it start trading?',
  "Send your deposit before 7 PM Panama time and it's generally posted to your dashboard the same day; after 7 PM, typically the next day. Posting can take "
  "up to 24 hours, though it's usually much sooner. Your funds start trading the day after they are posted, and the results, with any resulting profits "
  "available to withdraw, are reported the day after that. Example: a deposit sent at 11 PM on Monday is typically posted on Tuesday, trades on Wednesday, "
  "and its results are reported on Thursday. Trading cycles run from 12:01 AM to 11:59 PM each day, Panama time (UTC-5)."),
 ('How is my account protected?',
  "With two-factor authentication (2FA), using the Google Authenticator app. It's required for withdrawals and recommended for logging in. Think of it as a "
  "second lock on your door: even if someone learns your password, they still need the code from your phone. Keep your 8 backup codes somewhere safe. My "
  "step-by-step video shows every tap."),
 ('Are returns guaranteed?',
  "No. Parity says it plainly, and so do I: trading and arbitrage carry risk, results change from day to day, and returns are not guaranteed. Only use money "
  "you can comfortably set aside, and ask me anything before you start."),
 ('When does Parity launch?', _c['When does Parity launch?']),
 ('I already have an account. Where do I log in?', _c['I already have an account. Where do I log in?']),
 ('Can I talk to someone first?',
  "Yes, please do. Send me a message on WhatsApp, and I'll walk you through it, step by step."),
]
assert set(_c) <= {q for q, _ in FAQ}, 'a question of the copies is missing on his page: ' + repr(set(_c) - {q for q, _ in FAQ})

# what a copy is built with instead of MTG's own words (copykit.copies_videos puts these in for the time of the build)
COPY_WORDS = {'TITLE': TITLE_COPY, 'DESC': DESC_COPY, 'OG_D': OG_D_COPY, 'TIMING': TIMING_COPY, 'TERMS': TERMS_COPY, 'FAQ': FAQ_COPY}

def page(readable=False):
    css = open(os.path.join(HERE, 'parity.css')).read() + open(os.path.join(HERE, 'sections.css')).read() + (open(os.path.join(HERE, 'mine.css')).read() if MINE else '')
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '', css)
    js = open(os.path.join(HERE, 'parity.js')).read()
    if MINE: assert "['top', 'how'" in js; js = js.replace("['top', 'how'", "['top', 'hello', 'how'")          # his welcome, for the arrow keys
    sky = open(os.path.join(HERE, 'sky.js')).read()
    if not readable: js, sky = minjs(js), minjs(sky)
    R = f'href="{REF}" target="_blank" rel="sponsored noopener"'                   # MTG, 15 Dec 2026: Join and Log In always open in a new tab
    L = f'href="{LOGIN}" target="_blank" rel="noopener"'
    NT = '<span class="sr"> (opens in a new tab)</span>'
    W = f'href="{esc(WA)}" target="_blank" rel="noopener"'
    mtgv = {k: {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': v['o'], 's': med(v['file']), 'h': med(v['hd']), 'p': a(popic(v)),
                **({'l': lite(v['file'])} if lite(v['file']) else {})}
            for k, v in VIDEOS.items() if k != 'explainer'}
    vlinks = ''.join(f'<a href="/parity/videos/{sl}/">{lb}</a>' for sl, lb in VIDEO_LINKS)
    vmax = max(v for _, v in VOL)
    LAB = ' class="lab"'
    vol_bars = ''.join(f'<li tabindex="0" style="--h:{v / vmax * 100:.1f}%;--k:{k}"{LAB if k in (0, len(VOL) - 1) else ""}><b>${v:g}B</b><i></i><span>{m}</span></li>'
                       for k, (m, v) in enumerate(VOL))
    vol_aria = 'Monthly prediction market trading volume in 2026, in billions of dollars: ' + ', '.join(f'{m} {v:g}' for m, v in VOL) + '.'
    story = ''.join(f'<li>{ic("check")}<p class="when">{w}</p><b>{t}</b><small>{h}</small></li>' for w, t, h in STORY)
    tape = ''.join(f'<span class="tk"><b>{n}</b><em>{p}</em><i class="{d}">{"&#9650;" if d == "up" else "&#9660;"}{c}</i></span>' for n, p, d, c in TAPE)
    # The dashboard (MTG, 29 Dec 2026: "change the hamburger icon at the top right ... an icon of a dashboard, such that when clicked it takes the visitor
    # into the professionally designed dashboard that lists all the topics on the left"): it took the place of the pull-down menu; board.py draws it.
    # App navigation (MTG, 18 Dec 2026): the section strip and the side rail were removed the same day (MTG: "we overdid the navigation ...
    # the top one that pops up once you start scrolling down is too much ... on bigger screens ... it must be at the bottom"). The bottom
    # bar is the navigation on every screen size; the left and right arrow keys stay (parity.js).
    dock = (f'<nav class="dock" aria-label="Quick links"><a href="#top" data-k="top" class="on" aria-current="location">{ic("home")}<span>Home</span></a>'
            f'<a href="#how" data-k="how">{ic("scale")}<span>How</span></a>'
            f'<a class="go" {R} aria-label="Join Parity: opens Parity\'s sign-up page in a new tab"><span class="disc">{ic("userplus")}</span><span>Join</span></a>'
            f'<a href="#start" data-k="start">{ic("steps")}<span>Steps</span></a><a href="#faq" data-k="faq">{ic("help")}<span>FAQ</span></a></nav>')
    game_card = (f''' <div class="game rv" id="game">
  <h3 class="gk"><span class="clk" aria-hidden="true">0.0</span>Everybody Sees The Game. Not Everybody Sees The Market.</h3>
  <div class="gv">{game_video()}</div>
  <p class="gl">{say("I love this one. One basketball shot, two prices: while everyone watches the ball, Parity watches the gap. (The grown-up word for a gap like that is an inefficiency.)", "One shot, two prices: see why Parity looks at the gap between the prices, not at the outcome of the game.")}</p>
  <p class="gq">Let the fans predict the outcome. Let the AI find the inefficiencies.</p>
 </div>
''' if GAME_CARD else '')
    proof_list = ('<ol class="psteps">' + ''.join(f'<li><span class="pn" aria-hidden="true">{l}</span><p>{rich(t)}</p></li>'
                                                for l, t in zip('abc', PROOF_STEPS)) + '</ol>')
    def answer(q, ans):
        if ans == PROOF_TEXT:
            return (f'<p>{esc(PROOF_LEAD)} Under <b>Funds</b> in your dashboard:</p>{proof_list}'
                    f'<p class="pnote">{ic("hash")}<span>{rich(PROOF_HASH)}</span></p><p class="pnote">{ic("shield")}<span>{esc(PROOF_KEEP)}</span></p>'
                    f'<p><button type="button" class="inl" data-play="proof">{ic("pf")}Watch How ({VIDEOS["proof"]["d"]})</button>')
        return f'<p>{esc(ans)}'
    faq = {q: (f'<details class="qa" name="faq"><summary><span>{esc(q)}</span>{ic("chev")}</summary>{answer(q, ans)}'
                  + (f' <button type="button" class="inl" data-play="twofa">{ic("pf")}Watch The 2FA Video ({VIDEOS["twofa"]["d"]})</button>' if 'every tap' in ans else '')
                  + (f' <button type="button" class="inl" data-play="predict">{ic("pf")}Watch: What Is A Prediction Market? ({VIDEOS["predict"]["d"]})</button>' if q == 'What is a prediction market?' else '')
                  + (f' <button type="button" class="inl" data-play="arb">{ic("pf")}Watch: How Does Arbitrage Work? ({VIDEOS["arb"]["d"]})</button>' if q == 'How does prediction market arbitrage work?' else '')
                  + (f' <button type="button" class="inl" data-play="diff">{ic("pf")}Watch: Is This Crypto Trading? ({VIDEOS["diff"]["d"]})</button>' if q == 'Is Parity crypto trading?' else '')
                  + (f' <button type="button" class="inl" data-play="luck">{ic("pf")}Watch: Is This Gambling? ({VIDEOS["luck"]["d"]})</button>' if q == 'Is Parity gambling?' else '')
                  + (f' <button type="button" class="inl" data-play="deposit">{ic("pf")}Watch: How To Deposit, Step By Step ({VIDEOS["deposit"]["d"]})</button>' if q in ('How do deposits and withdrawals work?', "I've never bought crypto. Can I still join?") else '')
                  + (f' <button type="button" class="inl" data-play="timing">{ic("pf")}Watch: When Does My Money Start Working? ({VIDEOS["timing"]["d"]})</button>' if q.startswith('When will my deposit show') else '')
                  + (f' <button type="button" class="inl" data-play="week">{ic("pf")}Watch: How Do I Start? ({VIDEOS["week"]["d"]})</button>' if q == 'How do I join Parity?' else '')
                  + (f' <button type="button" class="inl" data-play="whynow">{ic("pf")}Watch: Why Now? ({VIDEOS["whynow"]["d"]})</button>' if q == 'When does Parity launch?' else '')
                  + (f' <button type="button" class="inl" data-play="plan">{ic("pf")}Watch: How Does The Compensation Plan Work? ({VIDEOS["plan"]["d"]})</button>' if q == 'Do I earn commissions just by sharing my link?' else '')
                  + (f' <a class="inl wa" {W}>{wav(30)}{say("WhatsApp Me", "WhatsApp MTG")}</a>' if q.startswith('Can I talk') else '')
                  + (f' <a class="inl" {L}>{ic("login")}Log In To Parity{NT}</a>' if q.startswith('I already') else '')
                  + '</p></details>') for q, ans in FAQ}
    import sections as SEC                             # the page from the doors to the invitation (the facelift, 23 Dec 2026)
    X = dict(R=R, L=L, NT=NT, W=W, faq=faq, game_card=game_card, vol_bars=vol_bars, vol_aria=vol_aria, story=story)
    page.X = X                                         # the app (app.py) builds its screens from the same parts
    body = f'''<a class="skip" href="#top">Skip to the page</a>
<div class="sky" aria-hidden="true"><canvas></canvas></div>
{SPRITE}
<div class="appbar" id="appbar">
<header class="top">
 <a class="brand" href="#top" aria-label="Parity Arbitrage, back to the top">{mark()}<span class="bn">Parity</span><span class="bt">Arbitrage</span></a>
 <div class="tr"><span class="inv">{face(40)}<span class="it">Invited By </span><b>MTG</b></span><a class="login" {L}>{ic("login")}<span>Log In</span>{NT}</a>{DASH}</div>
</header>
</div>
{dock}

<main id="main">
<section class="hero" id="top">
 <p class="tag"><i aria-hidden="true"></i>Pre-Launch · By Invitation</p>
 {hero_words(HERO)}
 <div class="vidbox">{hero_video()}</div>
 <div class="act">
  <a class="cta" {R}>Join Parity Now{NT} {ic('arrow', 'go')}</a>
  <div class="tiles">
   <p class="tile tl-min"><span class="ti">{ic('wallet')}</span><span class="tk2">Minimum To Start</span><b>{MIN}</b></p>
   <p class="tile tl-rise"><span class="ti">{ic('trend')}</span><span class="tk2">Expected To Rise</span><b>{RISE_PILL}</b></p>
   <p class="tile tl-free"><span class="ti">{ic('check')}</span><span class="tk2">Free Account</span><b>{say("I'll Help You", 'MTG Helps You')}</b></p>
  </div>
  <a class="alt" {W}>{wav(44)}<span>{say("Questions? Let's Chat", "Questions? Chat With MTG")}</span></a>
 </div>
</section>

<div class="tape" aria-hidden="true"><span class="tlb">Sample prices</span><div class="tt"><div class="tw">{tape}{tape}</div></div></div>

{SEC.build(sys.modules[__name__], X)}
</main>

<footer class="foot"><nav class="vids" aria-label="Parity Arbitrage videos"><p>Parity Arbitrage Videos</p>{vlinks}<a class="all" href="/parity/videos/">All Videos</a><a class="all" href="/parity/downloads/">Downloads</a><a class="all" href="/parity/app/">The App</a></nav><p>{say('This is my own page as an independent', "MTG's own page as an independent")} Parity member, not Parity's official website (parity.club). Invited by someone else? Please use their link. Trading and arbitrage involve risk, including loss of capital, and returns are not guaranteed. <a href="{PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p>{say(f'<p class="upd">Last updated: {MODIFIED_SAY}</p>', '')}<p class="mtg">MTG 👑 | Your Digital Architect</p></footer>

<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-h" id="pl-pop"><div class="pl-dev">{bar('', '')}<div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>
<script>window.MTGV={json.dumps(mtgv, separators=(',', ':'))};{SLOW_JS}</script>
<script src="{a('/assets/tribe/mtg-player.js')}" defer></script>
<script>{sky}</script>
<script>{js}</script>
<script src="{a('/assets/video-return.js')}" defer></script>
<script src="{a('/assets/updown.js')}" defer></script>'''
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
<meta name="theme-color" content="#071821">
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
             'thumbnailUrl': ([SITE + v.get('cover', COVER).format(w) for w in (1280, 960, 640)] if k == 'explainer' or 'cover' in v else [SITE + poster(v)]),
             'uploadDate': v.get('up', UPLOADED), 'duration': v['iso'], 'contentUrl': 'https://media.mtgtribe.com/parity/media/' + v['file'],
             'embedUrl': URL + ('#v-explainer' if k == 'explainer' else v['anchor'] if 'anchor' in v else '#proof' if k == 'proof' else '#start'), 'inLanguage': 'en', 'isFamilyFriendly': True,
             'keywords': ', '.join(v['tags']), **({'transcript': v['transcript']} if k == 'explainer' else {}),
             'url': SITE + '/parity/videos/' + WATCH_SLUG[k] + '/', 'author': mtg if v.get('by') == 'mtg' else parity, 'publisher': tribe,
             **({'hasPart': clips(k, v)} if v['moments'] and k == 'explainer' else {})} for k, v in VIDEOS.items()]
    wiki = lambda t: 'https://en.wikipedia.org/wiki/' + t
    steps = [('Tap Join Parity Now', "You can only join Parity by personal invitation, and MTG's link is your invitation: create your free Parity account in a few minutes, and fund it when you're ready."),
             ('Turn On 2FA', 'Two-factor authentication protects your withdrawals. It takes a minute with Google Authenticator; MTG\'s step-by-step video shows every tap.'),
             (f'Add Funds: {MIN} To Start', f'In your Parity dashboard, tap Funds and deposit USDT or USDC (ERC20 or BEP20, no deposit fee). Then submit your proof of payment. {PROOF_TEXT} {MIN} is the minimum to get started today, and keeping a {ELIG} trading balance in your own account is what qualifies you for commissions from your referral link. The minimum is expected to rise to {RISE}. Once funded, additional deposits start at {ADD_MIN}.')]
    g = [
     {'@type': 'WebPage', '@id': URL + '#webpage', 'url': URL, 'name': TITLE, 'headline': HERO[0] + ' ' + HERO[1],
      'description': DESC, 'keywords': ', '.join(KEYWORDS), 'inLanguage': 'en', 'isPartOf': {'@id': SITE + '/#website'},
      'breadcrumb': {'@id': URL + '#breadcrumb'}, 'primaryImageOfPage': img, 'datePublished': PUBLISHED, 'dateModified': MODIFIED, 'lastReviewed': MODIFIED,
      'author': mtg, 'publisher': tribe,
      'abstract': ("MTG, an independent Parity member who funded his own account with $1,000 and filmed the deposit, explains Parity Arbitrage in plain words. Parity Arbitrage (Parity Club, parity.club) is not crypto trading: it is an AI-powered platform built to find and act on price gaps between prediction markets "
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
    if MINE:                                             # the page's five words, for the search and AI assistants that quote definitions
        from sections import WORDS
        g += [{'@type': 'DefinedTermSet', '@id': URL + '#words', 'name': 'Prediction market arbitrage in plain English', 'url': URL + '#how',
               'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': w, 'description': t} for _, w, t in WORDS]}]
    g += [{'@type': 'Person', '@id': SITE + '/altruva/#mtg', 'name': 'MTG', 'description': 'An independent Parity Arbitrage member who funded his own account with $1,000 and filmed the deposit.', 'alternateName': ['MusaTheGiant', 'Musa the Giant'],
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
    anchor = '<url><loc>' + SITE + '/dashboard/</loc>'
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
    import app                                         # the website app, mtgtribe.com/parity/app/ (MTG, 24 Dec 2026)
    app.write(sys.modules[__name__], watch)
    import board                                       # the dashboard, mtgtribe.com/parity/dashboard/ (MTG, 29 Dec 2026)
    board.write(sys.modules[__name__], watch)
    import team                                        # the Team Room for members, mtgtribe.com/parity/team-room/ (MTG, 29 Dec 2026)
    if team.READY: team.write(sys.modules[__name__], watch)
    if not LOCAL: update_sitemap(entries)
    print('parity/index.html', len(out) // 1024, 'KB' + ('' if LOCAL else '; sitemap-home.xml updated'), '(LOCAL videos)' if LOCAL else '')
    # the hosted copies for other builders (parity/_build/clients/<slug>.json -> mtgtribe.com/parity/<slug>/): rebuilt from this page every time
    if not LOCAL and os.environ.get('PARITY_COPIES') != '0':
        import copykit
        copykit.build_clients(sys.modules[__name__])
