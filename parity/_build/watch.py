"""The Parity video pages: mtgtribe.com/parity/videos/ and one page per video (MTG, 19 Dec 2026).

MTG: "make sure that you optimize the image and the videos for search engine discoverability. For instance, if someone was searching for
Parity Arbitrage CEO or Parity Arbitrage founder, I want them to be able to find my videos and to find his picture through my website ...
name all the videos accordingly ... optimize my entire Parity website ... so that it can be discovered easily."

Google shows a video in its video results only when the video is the main thing on its page, so every video on /parity has a page of its own
(the /bw way, CLAUDE.md "A video gets found on its own from a page of its own"): its search name as the heading, the video in the laptop (a
vertical one opens the pop-up phone), one short line, its key moments with time buttons (?t=47 starts it there), the full transcript, the
gold Join button, the other videos, and a VideoObject as the page's main entity. Each video is listed once in the sitemap, on its own page.
The covers and social previews are drawn by tools/parity/covers.py watch (it reads ART below). Built by build.py (write_all), never by hand.
These pages are MTG's own: the standalone copies for other builders do not get them. No em or en dashes."""
import html, json, os

SLUG = {'explainer': 'parity-arbitrage-explained', 'predict': 'what-is-a-prediction-market', 'game': 'everybody-sees-the-game',
        'diff': 'is-parity-arbitrage-crypto-trading', 'whynow': 'founder-ceo-jd-osorio', 'week': 'how-to-start-parity-arbitrage', 'plan': 'compensation-plan',
        'deposit': 'how-to-deposit-on-parity-arbitrage', 'proof': 'proof-of-payment', 'twofa': '2fa-setup'}
ORDER = ['explainer', 'predict', 'game', 'diff', 'whynow', 'week', 'plan', 'deposit', 'proof', 'twofa']
TITLE_MAX, DESC_MAX = 60, 160
HUB = 'https://mtgtribe.com/parity/videos/'

# per video: the page heading, its one line, its title tag, the cover and preview words (covers.py), the section of the main page it belongs to.
# 21 Dec 2026 (the audit): st is the title tag, 60 characters or less so a search result shows all of it (title stays for link previews and the
# search data); sd is the description tag where the visible line (lead) is longer than the 160 characters a search result shows.
PAGES = {
 'explainer': dict(h1='Parity Arbitrage Explained: How Prediction Market Arbitrage Works',
                   title='Parity Arbitrage Explained (Video): How It Works In 2 Minutes', st='Parity Arbitrage Explained: How It Works (2 Minute Video)',
                   lead="Parity's own 2:18 explainer: the same event can carry two prices on two prediction markets, and Parity's technology is built to find that gap.",
                   sec=('#how', 'How Parity Works')),
 'predict': dict(h1='What Is A Prediction Market? Prediction Markets Explained Simply',
                 title='What Is A Prediction Market? Explained Simply (Video, 3 Minutes)', st='What Is A Prediction Market? Explained Simply (Video)',
                 lead='YES and NO on real questions, a price between $0 and $1.00, the crowd\'s best guess, and why the same question can carry two prices: the gap Parity Arbitrage is built to find.',
                 sd='YES and NO on real questions, a price between $0 and $1.00, and why the same question can carry two prices: the gap Parity Arbitrage is built to find.',
                 sec=('#how', 'How Parity Works')),
 'game': dict(h1='Everybody Sees The Game, Not Everybody Sees The Market',
              title='Everybody Sees The Game: Prediction Market Arbitrage Explained (Parity Arbitrage Video)', st='Everybody Sees The Game: Prediction Market Arbitrage (Video)',
              lead="Parity Arbitrage's own story, told as one basketball shot: the opportunity is the gap between the prices, not the outcome of the game.",
              sec=('#v-game', 'Everybody Sees The Game')),
 'diff': dict(h1='Is Parity Arbitrage Crypto Trading? Prediction Market Arbitrage vs Crypto Trading',
              title='Is Parity Arbitrage Crypto Trading? The Difference In 3 Minutes (Video)', st='Is Parity Arbitrage Crypto Trading? The Difference (Video)',
              lead="No. Crypto trading guesses whether a price goes up or down. Parity measures a price gap that is already there: the crystal ball against the measuring tape, in 2:45.",
                 sd='No. Crypto trading guesses whether a price goes up or down. Parity measures a price gap that is already there: the crystal ball against the measuring tape.',
              sec=('#diff', 'The Difference')),
 'whynow': dict(h1='Who Is The Founder And CEO Of Parity Arbitrage? Meet JD Osorio',
                title='Parity Arbitrage Founder And CEO: JD Osorio (Video) | Why Now', st='Parity Arbitrage Founder And CEO: JD Osorio (Video)',
                lead="JD Osorio is the founder and CEO of Parity Arbitrage. This 2:32 video shows who is behind Parity, the story so far, and why prediction markets are booming in 2026.",
                 sd='JD Osorio is the founder and CEO of Parity Arbitrage. This 2:32 video shows who is behind Parity, the story so far, and why prediction markets are booming.',
                sec=('#who', 'Who Is Behind Parity?'), crumb='Founder And CEO JD Osorio'),
 'week': dict(h1='How To Start With Parity Arbitrage: Your First Week, Step By Step',
              title='How To Start With Parity Arbitrage: Your First Week, Step By Step (Video)', st='How To Start With Parity Arbitrage: Your First Week (Video)',
              lead="From your invitation to your first results: the 3 steps, adding more from $250, when your deposit starts trading, the 7 PM cutoff, withdrawals from $20 and the 90-day hold, in 3:00.",
                 sd='From your invitation to your first results: the 3 steps, when your deposit starts trading, the 7 PM cutoff, withdrawals from $20 and the 90-day hold.',
              sec=('#start', 'Start In 3 Simple Steps')),
 'plan': dict(h1='Parity Arbitrage Compensation Plan Explained: 9%, 4% And 2% On 3 Levels',
              title='Parity Arbitrage Compensation Plan Explained (Video): 3 Levels, Worked Out With An Example', st='Parity Arbitrage Compensation Plan Explained (Video)',
              lead="For builders: how Parity's optional 3-level plan adds up, worked out with Parity's own $100 example: you, 10, 100, 1,000. An example, not a promise.",
              sec=('#plan', 'For Builders')),
 'deposit': dict(h1='How To Deposit On Parity Arbitrage From Binance, Step By Step',
                 title='How To Deposit On Parity Arbitrage From Binance (Video): A Real $1,000 Deposit, Step By Step', st='How To Deposit On Parity Arbitrage From Binance (Video)',
                 lead="A real $1,000 deposit, every tap shown: your Parity deposit address, USDT on BEP20 from Binance, why you send $1,001, your proof of payment, what happens next, and adding more later from $250.",
                 sd='A real $1,000 deposit, every tap shown: your Parity deposit address, USDT on BEP20 from Binance, why you send $1,001, and your proof of payment.',
                 sec=('#start', 'Start In 3 Simple Steps')),
 'proof': dict(h1='How To Submit Your Proof Of Payment On Parity Arbitrage',
               title='Parity Arbitrage Deposit: How To Submit Your Proof Of Payment (Video)', st='Parity Arbitrage Proof Of Payment: How To Submit It (Video)',
               lead='Tap Funds, send your USDT or USDC, then fill in Amount sent / to send and paste your Transaction hash. Every tap, step by step.',
               sec=('#proof', 'Proof Of Payment')),
 'twofa': dict(h1='How To Turn On 2FA On Parity Arbitrage With Google Authenticator',
               title='Parity Arbitrage 2FA Setup With Google Authenticator (Video, Step By Step)', st='Parity Arbitrage 2FA Setup: Google Authenticator (Video)',
               lead="MTG's step-by-step tutorial: protect your withdrawals with two-factor authentication. Google Authenticator, the QR code and your backup codes, every tap shown.",
               sec=('#start', '3 Simple Steps')),
}

# the artwork (tools/parity/covers.py watch): cover (16:9, vertical videos only), og (1200x630 preview)
ART = {
 'explainer': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:18', og=['Parity Arbitrage', '<span class="g">Explained</span>', 'In 2 Minutes'],
                   sub='Same event, two prices. How Parity finds the gap between prediction markets.', wide='parity-arbitrage-explained-cover-1280.webp'),
 'predict': dict(eye='PARITY ARBITRAGE VIDEO &middot; 3:02', og=['What Is A', '<span class="g">Prediction</span>', '<span class="g">Market?</span>'],
                 sub='Explained simply: YES, NO, the price, and the gap Parity finds.', poster='what-is-a-prediction-market-parity-arbitrage-poster.webp',
                 title='What Is A <span class="g">Prediction Market?</span>', pts=['YES or NO on real questions', 'Each side: $0 to $1.00', 'Same question, two prices'],
                 cover='what-is-a-prediction-market-parity-arbitrage-cover', d='3:02'),
 'game': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:08', og=['Everybody Sees', 'The Game.', '<span class="g">Not The Market.</span>'],
              sub="Prediction market arbitrage in one basketball shot.", wide='parity-arbitrage-everybody-sees-the-game-cover-1280.webp'),
 'diff': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:45', og=['Is Parity', '<span class="g">Crypto Trading?</span>', 'No. Here Is Why.'],
              sub='The crystal ball guesses. The measuring tape measures a price gap that is already there.', poster='is-parity-arbitrage-crypto-trading-poster.webp',
              title='Is Parity <span class="g">Crypto Trading?</span>', pts=['Crypto trading guesses', 'Parity measures the gap', 'Maths, not opinion'],
              cover='is-parity-arbitrage-crypto-trading-cover', d='2:45'),
 'whynow': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:32', og=['Who Is The', '<span class="g">Founder &amp; CEO</span>', 'Of Parity Arbitrage?'], os=60,
                sub='Meet JD Osorio, and see why prediction markets are booming in 2026.', poster='parity-arbitrage-why-now-founder-ceo-jd-osorio-poster.webp',
                title='Meet The <span class="g">Founder &amp; CEO</span>', face=True, cover='parity-arbitrage-founder-ceo-jd-osorio-why-now-cover', d='2:32'),
 'week': dict(eye='PARITY ARBITRAGE VIDEO &middot; 3:00', og=['Your First Week', '<span class="g">With Parity</span>', 'Step By Step'],
              sub='Invitation, 2FA, funds and proof. Then posted, trades, results.', poster='how-to-start-parity-arbitrage-first-week-poster.webp',
              title='Your First Week <span class="g">With Parity</span>', pts=['Join, 2FA, funds, proof', 'Posted, trades, results', 'Withdrawals, 90 days'],
              cover='how-to-start-parity-arbitrage-first-week-cover', d='3:00'),
 'plan': dict(eye='PARITY ARBITRAGE VIDEO &middot; 4:46', og=['The Parity', '<span class="g">Compensation</span>', '<span class="g">Plan</span>'],
              sub='You, 10, 100, 1,000: the 3 levels worked out, and how to lead your 10. An example, not a promise.', poster='parity-arbitrage-compensation-plan-poster.webp',
              title='The <span class="g">Compensation Plan</span>', pts=['9%, 4% and 2%, paid daily', 'You, 10, 100, 1,000', 'How to lead your 10'],
              cover='parity-arbitrage-compensation-plan-cover', d='4:46'),
 'deposit': dict(eye='PARITY ARBITRAGE VIDEO &middot; 4:10', og=['How To', '<span class="g">Deposit</span>', 'On Parity'],
                 sub='A real $1,000 deposit from Binance, every tap shown. Then the proof of payment.', poster='how-to-deposit-on-parity-arbitrage-from-binance-poster.webp',
                 title='How To <span class="g">Deposit</span> On Parity', pts=['Your own deposit address', 'USDT on BEP20 from Binance', 'Proof of payment'],
                 cover='how-to-deposit-on-parity-arbitrage-from-binance-cover', d='4:10'),
 'proof': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:11', og=['Submit Your', '<span class="g">Proof Of</span>', '<span class="g">Payment</span>'],
               sub='Amount sent / to send and Transaction hash, every tap shown.', poster='parity-arbitrage-proof-of-payment-poster.webp',
               title='Submit Your <span class="g">Proof Of Payment</span>', pts=['Tap Funds', 'Amount sent / to send', 'Transaction hash'],
               cover='parity-arbitrage-proof-of-payment-cover', d='2:11'),
 'twofa': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:35', og=['Turn On 2FA', 'On Parity', '<span class="g">Step By Step</span>'],
               sub='Google Authenticator, the QR code, your 8 backup codes. Every tap shown.', poster='parity-arbitrage-2fa-setup-tutorial-poster.webp',
               title='Turn On <span class="g">2FA</span> Step By Step', pts=['Google Authenticator', 'Scan the QR code', 'Save 8 backup codes'],
               cover='parity-arbitrage-2fa-setup-tutorial-cover', d='2:35'),
 'hub': dict(eye='VIDEO DASHBOARD &middot; 10 VIDEOS', og=['Parity Arbitrage', '<span class="g">Video</span>', '<span class="g">Dashboard</span>'], os=66,
             sub='Understand Parity, then every step: 2FA, a real $1,000 deposit, your proof of payment.',
             fan=['what-is-a-prediction-market-parity-arbitrage-poster.webp', 'how-to-deposit-on-parity-arbitrage-from-binance-poster.webp', 'parity-arbitrage-why-now-founder-ceo-jd-osorio-poster.webp']),
}
for k, s in SLUG.items():
    ART[k].update(url='mtgtribe.com/parity/videos/' + s, og_file='og-parity-video-' + s + '.jpg')
ART['hub'].update(url='mtgtribe.com/parity/videos', og_file='og-parity-videos.jpg')
# the downloads page's social preview (downloads.py; drawn by `tools/parity/covers.py watch downloads`)
ART['downloads'] = dict(eye='DOWNLOADS &middot; 10 VIDEOS', og=['Download', 'The <span class="g">Parity</span>', '<span class="g">Videos</span>'], os=76, subtop=372,
                        sub='Every tutorial and explainer in full HD. One tap saves it to your phone.',
                        fan=['parity-arbitrage-2fa-setup-tutorial-poster.webp', 'is-parity-arbitrage-crypto-trading-poster.webp', 'how-to-start-parity-arbitrage-first-week-poster.webp'],
                        url='mtgtribe.com/parity/downloads', og_file='og-parity-downloads.jpg')

# The video dashboard, mtgtribe.com/parity/videos/ (MTG, 21 Dec 2026: "The pull-down menu has a button that says 'Watch the video' I want that
# button to link to a clean video dashboard ... list all the videos, starting with the step by step tutorial videos, then the explainer videos, or the
# other way around, depending on the order you see fit"). The menu is on the page people read before they join, so the dashboard follows the visitor's
# road: understand Parity first, then every step to get started (in the order you do them), then the plan for builders. Every video plays right on
# the dashboard (the pop-up phone; the wide explainer in its own laptop, in place); its own page keeps the key moments and the transcript. The visitor's own
# progress (watched, up next) is kept in this browser only (localStorage), never sent anywhere.
GROUPS = [
 ('learn', 'understand', 'Understand Parity', 'Start here: what Parity is, how it works, and why now.',
  ['explainer', 'predict', 'diff', 'game', 'whynow', 'week']),
 ('steps', 'step-by-step', 'Step By Step', "Every tap shown, in MTG's voice: secure your account, make your deposit, submit your proof of payment.",
  ['twofa', 'deposit', 'proof']),
 ('build', 'for-builders', 'For Builders', 'Optional: how the 3-level plan adds up, and how to lead your team.', ['plan']),
]
CARD = {
 'explainer': ('Parity Arbitrage Explained', "Parity's own explainer: one event, two prices, and the gap Parity's technology looks for.", "Parity's Own Video"),
 'predict': ('What Is A Prediction Market?', 'YES or NO on real questions, priced between $0 and $1.00: the market Parity works in, explained simply.', 'Explainer'),
 'diff': ('Is Parity Crypto Trading?', "No. Crypto trading guesses where a price goes; Parity measures a price gap that's already there.", 'Explainer'),
 'game': ('Everybody Sees The Game', "Parity's own story in one basketball shot: the opportunity is the gap between the prices, not the score.", 'Explainer'),
 'whynow': ('Why Now: Meet The Founder', 'JD Osorio, founder and CEO, the story so far, and why prediction markets are booming in 2026.', 'Explainer'),
 'week': ('Your First Week With Parity', 'From your invitation to your first results: the steps, the 7 PM cutoff, withdrawals and the 90-day hold.', 'Explainer'),
 'twofa': ('Turn On 2FA', 'Protect your withdrawals with Google Authenticator: the QR code, your six-digit code, your backup codes.', 'Tutorial'),
 'deposit': ('Deposit From Binance', 'A real $1,000 deposit, every tap shown: your own address, the right network, and why you send $1,001.', 'Tutorial'),
 'proof': ('Submit Your Proof Of Payment', 'Amount sent and your transaction hash, so Parity can verify and credit your deposit.', 'Tutorial'),
 'plan': ('The Compensation Plan', "9%, 4% and 2% on 3 levels, worked out with Parity's own $100 example. An example, not a promise.", 'For Builders'),
}
assert sorted(k for g in GROUPS for k in g[4]) == sorted(SLUG), 'every video on the dashboard, once'

def mmss(s): return f'{s // 60}:{s % 60:02d}'

WCSS = """
.appbar:before{opacity:1}
.wv{width:min(100% - 32px,var(--col));margin:0 auto;padding:22px 0 30px}
.crumb{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 0;padding:0;list-style:none;font-size:.8rem;color:var(--muted)}
.crumb li+li::before{content:"\\203A";margin-right:6px;color:var(--muted)}
.crumb a{color:var(--soft);text-decoration:none}.crumb a:hover{color:#fff}
.wv h1{margin:12px 0 0;font-size:clamp(1.55rem,5.2vw,2.45rem);line-height:1.12;letter-spacing:-.02em;text-wrap:balance}
.wv .wl{margin:12px 0 0;color:var(--soft);font-size:1.02rem;line-height:1.6;max-width:760px}
.wv .vid{margin:18px auto 0;max-width:760px}
.wv>h2{margin:30px 0 0;max-width:none;font-size:1.25rem;letter-spacing:-.01em;text-align:left}
.wv .jd .jdn{margin:0;max-width:none;font-size:1.18rem;text-align:left}
.km{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0;padding:0;list-style:none}
.km button{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:8px 14px;border:0;border-radius:999px;cursor:pointer;font:600 .88rem/1.3 inherit;color:#fff;
 text-align:left;background:rgba(124,197,212,.1);box-shadow:inset 0 0 0 1px rgba(124,197,212,.45)}
.km button b{color:var(--gold);font-variant-numeric:tabular-nums}
.km button:hover{background:rgba(124,197,212,.2)}.km button:focus-visible{outline:3px solid #fff;outline-offset:3px}
.wv .faq{margin-top:12px}
.tx{white-space:pre-line}
.wv .end{margin-top:26px}
.mv{display:grid;grid-template-columns:1fr;gap:12px;margin:12px 0 0;padding:0;list-style:none}
.mv a{display:flex;gap:12px;align-items:center;height:100%;padding:10px;border-radius:16px;text-decoration:none;color:#fff;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px var(--line)}
.mv a:hover{background:rgba(255,255,255,.07)}
.mv img{flex:none;width:96px;height:54px;border-radius:9px;object-fit:cover}
.mv b{display:block;font-size:.92rem;line-height:1.3}.mv span{display:block;margin-top:3px;font-size:.78rem;color:var(--muted)}
.wv .back{display:inline-flex;align-items:center;gap:8px;margin-top:18px;color:var(--soft);font-weight:700}
.hubl{display:grid;gap:14px;margin:18px 0 0;padding:0;list-style:none}
.hubl a{display:grid;grid-template-columns:1fr;gap:16px;align-items:center;padding:12px;border-radius:18px;text-decoration:none;color:#fff;background:rgba(255,255,255,.035);box-shadow:inset 0 0 0 1px var(--line)}
.hubl a:hover{background:rgba(255,255,255,.07)}
.hubl img{width:100%;height:auto;aspect-ratio:16/9;border-radius:12px;object-fit:cover}
.hubl h2{margin:0;max-width:none;font-size:1.08rem;line-height:1.3;text-align:left}.hubl p{margin:6px 0 0;font-size:.88rem;line-height:1.5;color:var(--soft)}
.hubl .du{display:inline-block;margin-top:8px;font:800 .72rem/1 var(--mono);letter-spacing:.1em;color:var(--gold)}
.vd-hero{margin:16px 0 0;padding:22px 18px 20px;border-radius:26px;background:radial-gradient(120% 90% at 0% 0%,rgba(233,189,102,.12),transparent 55%),
 linear-gradient(160deg,rgba(20,56,68,.78),rgba(7,24,33,.9));box-shadow:inset 0 0 0 1px var(--line),0 24px 60px rgba(0,0,0,.35)}
.vd-hero .eb{justify-content:flex-start;margin:0}
.vd-hero h1{margin:10px 0 0}
.vd-hero .wl{margin-top:10px}
.vd-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:18px 0 0;padding:0;list-style:none}
.vd-stats li{padding:12px 8px;border-radius:16px;text-align:center;background:rgba(255,255,255,.04);box-shadow:inset 0 0 0 1px var(--line)}
.vd-stats b{display:block;font-size:1.65rem;line-height:1.1;color:var(--gold);font-variant-numeric:tabular-nums}
.vd-stats span{display:block;margin-top:4px;font:700 .66rem/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.vd-prog{margin:18px 0 0;padding:14px;border-radius:18px;background:rgba(3,12,18,.45);box-shadow:inset 0 0 0 1px var(--line)}
.vd-prog[hidden]{display:none}
.vd-pt{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 12px;margin:0;font-size:.9rem;color:var(--soft)}
.vd-pt b{color:#fff;font-variant-numeric:tabular-nums}
.vd-reset{border:0;background:none;padding:6px 2px;cursor:pointer;font:600 .8rem/1 inherit;color:var(--muted);text-decoration:underline;text-underline-offset:3px}
.vd-bar{height:8px;margin:10px 0 0;border-radius:99px;overflow:hidden;background:rgba(255,255,255,.08)}
.vd-bar i{display:block;width:var(--p,0%);height:100%;border-radius:inherit;background:linear-gradient(90deg,#c9963f,var(--gold),#f6d48c);transition:width .6s ease}
.vd-prog .mini{width:100%;justify-content:center;margin-top:14px;text-align:center}
.vd-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 0}
.vd-tabs button{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:8px 16px;border:0;border-radius:999px;cursor:pointer;font:700 .9rem/1.2 inherit;color:var(--soft);
 background:rgba(255,255,255,.04);box-shadow:inset 0 0 0 1px var(--line)}
.vd-tabs button i{font-style:normal;font:700 .72rem/1 var(--mono);padding:4px 7px;border-radius:99px;background:rgba(255,255,255,.08);color:var(--muted)}
.vd-tabs button[aria-pressed="true"]{color:#1d1400;background:linear-gradient(180deg,#f6d48c,var(--gold));box-shadow:none}
.vd-tabs button[aria-pressed="true"] i{background:rgba(29,20,0,.14);color:#1d1400}
.vd-tabs button:focus-visible,.vd-reset:focus-visible,.vd-more:focus-visible{outline:3px solid #fff;outline-offset:3px}
.vd-grp{margin:28px 0 0;scroll-margin-top:84px}
.vd-grp[hidden]{display:none}
.vd-gh{display:flex;align-items:center;gap:14px}
.vd-gh .n{flex:none;display:grid;place-items:center;width:48px;height:48px;border-radius:15px;font:800 1rem/1 var(--mono);color:#1d1400;background:linear-gradient(180deg,#f6d48c,var(--gold))}
.wv .vd-gh h2{margin:0;font-size:1.32rem;line-height:1.2;text-align:left;max-width:none}
.vd-gh p{margin:4px 0 0;font-size:.92rem;line-height:1.45;color:var(--soft)}
.vd-grid{display:grid;grid-template-columns:1fr;gap:16px;margin:16px 0 0;padding:0;list-style:none}
.vd-card{position:relative;display:flex;flex-direction:column;padding:12px 12px 14px;border-radius:22px;background:rgba(255,255,255,.035);
 box-shadow:inset 0 0 0 1px var(--line);transition:box-shadow .35s ease,background .35s ease}
.vd-card .pl{margin:0}
.vd-card.next{background:rgba(233,189,102,.06);box-shadow:inset 0 0 0 2px rgba(233,189,102,.85),0 0 34px rgba(233,189,102,.14)}
.vd-flag{position:absolute;top:-10px;left:16px;z-index:5;display:none;padding:5px 11px;border-radius:99px;font:800 .66rem/1 var(--mono);letter-spacing:.14em;
 text-transform:uppercase;color:#1d1400;background:linear-gradient(180deg,#f6d48c,var(--gold));box-shadow:0 6px 16px rgba(0,0,0,.4)}
.vd-card.next .vd-flag{display:block}
.vd-tag{display:flex;align-items:center;gap:8px;margin:14px 0 0;font:700 .68rem/1.2 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--teal)}
.vd-tag .vd-no{display:grid;place-items:center;width:24px;height:24px;border-radius:50%;font-size:.72rem;letter-spacing:0;color:#fff;background:rgba(124,197,212,.16);
 box-shadow:inset 0 0 0 1px rgba(124,197,212,.5)}
.vd-tag .vd-d{margin-left:auto;color:var(--gold)}
.wv .vd-card h3{margin:8px 0 0;font-size:1.13rem;line-height:1.28;letter-spacing:-.01em}
.vd-l{flex:1;margin:6px 0 0;font-size:.9rem;line-height:1.5;color:var(--soft)}
.vd-act{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin-top:12px}
.vd-act .mini{margin-top:0}
.vd-more{display:inline-flex;align-items:center;gap:6px;min-height:44px;font-size:.86rem;font-weight:700;color:var(--soft);text-decoration:none}
.vd-more:hover{color:#fff}
.vd-more .ic{width:15px;height:15px;color:var(--teal)}
.vd-dl{margin:6px 0 0}
.vd-done{display:inline-flex;align-items:center;gap:6px;font-size:.82rem;font-weight:800;color:#c9ff4d}
.vd-done[hidden]{display:none}
.vd-done .ic{width:16px;height:16px}
.vd-card.seen .pl-scr img{filter:saturate(.75) brightness(.86)}
@media (max-width:420px){.vd-stats b{font-size:1.4rem}.vd-hero{padding:18px 14px}}
@media (min-width:760px){.vd-hero{padding:28px 30px}.vd-grid{gap:18px}.vd-card{padding:16px 16px 18px}}
"""

SEEK = """(function(){var d=document,m=d.querySelector('#v-main .vplay');if(!m)return;
function seek(at){var n=0;(function f(){var v=d.querySelector('#player video')||d.querySelector('#v-main video');if(v){var g=function(){try{v.currentTime=at}catch(e){}};
if(v.readyState>=1)g();else v.addEventListener('loadedmetadata',g,{once:true})}else if(n++<60)setTimeout(f,100)})()}
d.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-at]');if(!b)return;m.click();seek(+b.getAttribute('data-at'))});
var q=/[?&]t=(\\d+)/.exec(location.search);if(q)m.addEventListener('click',function(){seek(+q[1])},{once:true})})();"""


def write_all(B):
    """Writes parity/videos/index.html and parity/videos/<slug>/index.html; returns their sitemap <url> entries."""
    esc, ic, a = B.esc, B.ic, B.a
    css = open(os.path.join(B.HERE, 'parity.css')).read() + B.SKY_CSS + WCSS
    css = B.re.sub(r'/\*.*?\*/', '', css, flags=B.re.S); css = B.re.sub(r'\s*\n\s*', '', css)
    R = f'href="{B.REF}" target="_blank" rel="sponsored noopener"'
    L = f'href="{B.LOGIN}" target="_blank" rel="noopener"'
    NT = '<span class="sr"> (opens in a new tab)</span>'
    tribe = {'@type': 'Organization', '@id': B.SITE + '/#tribe', 'name': 'MTG TRIBE', 'url': B.SITE + '/'}
    mtg = {'@type': 'Person', '@id': B.SITE + '/altruva/#mtg', 'name': 'MTG', 'url': 'https://www.musathegiant.com'}
    parity = {'@type': 'Organization', '@id': B.URL + '#parity', 'name': 'Parity Arbitrage', 'alternateName': ['Parity', 'Parity Club'], 'url': 'https://parity.club'}
    jd = {'@type': 'Person', '@id': B.URL + '#jd-osorio', 'name': 'JD Osorio', 'jobTitle': 'Founder and CEO', 'worksFor': {'@id': B.URL + '#parity'},
          'image': {'@type': 'ImageObject', 'url': B.SITE + '/parity/img/parity-arbitrage-founder-ceo-jd-osorio.jpg', 'width': 512, 'height': 512,
                    'caption': 'JD Osorio, founder and CEO of Parity Arbitrage'}}

    def cover_img(k, sizes='(max-width:760px) 92vw, 720px', eager=True, alt=None):
        v = B.VIDEOS[k]
        pat = v['cover'] if k == 'game' else B.COVER if k == 'explainer' else '/parity/img/' + ART[k]['cover'] + '-{}.webp'
        s = [pat.format(w) for w in (640, 768, 960, 1280)]
        return (f'<img src="{a(s[0])}" srcset="{a(s[0])} 640w, {a(s[1])} 768w, {a(s[2])} 960w, {a(s[3])} 1280w" sizes="{sizes}" width="1280" height="720" '
                f'loading="{"eager" if eager else "lazy"}"{" fetchpriority=\"high\"" if eager else ""} decoding="async" alt="{esc(alt or B.VIDEOS[k]["name"])}">'), s[3]

    def head(title, desc, url, og, og_alt, preload='', ogt=None, ogd=None):
        assert len(title) <= TITLE_MAX, f'title tag {len(title)} characters: {title}'
        assert len(desc) <= DESC_MAX, f'description tag {len(desc)} characters: {desc}'
        ogt, ogd = ogt or title, ogd or desc
        return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="author" content="MTG">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="{B.NAVY}">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="{"video.other" if "/videos/" in url and url != HUB else "website"}"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(ogt)}">
<meta property="og:description" content="{esc(ogd)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{B.SITE}{a('/parity/img/' + og)}"><meta property="og:image:secure_url" content="{B.SITE}{a('/parity/img/' + og)}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(og_alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(ogt)}">
<meta name="twitter:description" content="{esc(ogd)}">
<meta name="twitter:image" content="{B.SITE}{a('/parity/img/' + og)}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/parity/img/app-apple-180.png">
<link rel="preload" href="{a('/prenet/fonts/manrope-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://media.mtgtribe.com">{preload}
<style>{B.PLAYER_CSS}</style>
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
'''

    def tail(ld):
        # speed (21 Dec 2026): the search data is the last thing in the page, after everything the visitor sees and uses
        return (f'\n{B.SPEC}\n<script type="application/ld+json">'
                + json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False).replace('</', '<' + chr(92) + '/') + '</script>')

    def lite_of(v): return {'l': B.lite(v['file'])} if B.lite(v['file']) else {}

    join = (f'<div class="end"><span class="endmk">{B.mark("mk")}</span><h2>Ready When You Are.</h2>'
            f'<p>Parity Arbitrage joins by personal invitation. The minimum to start is {B.MIN} today and is expected to rise to {B.RISE}.</p>'
            f'<a class="cta" {R}>Join Parity Now{NT} {ic("arrow", "go")}</a>'
            f'<p class="meta"><span class="min">{ic("wallet")}Minimum To Start: <b>{B.MIN}</b></span><span>{ic("lock")}2FA Protected</span></p>'
            f'<p class="mem">Already a member? <a {L}>{ic("login")}Log In To Parity{NT}</a></p></div>')
    foot = (f'</main>\n<footer class="foot"><p>MTG\'s own pages as an independent Parity member, not Parity\'s official website (parity.club). Invited by someone else? '
            f'Please use their link. Trading and arbitrage involve risk, including loss of capital, and returns are not guaranteed. '
            f'<a href="{B.PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p><p class="mtg">MTG 👑 | Your Digital Architect</p></footer>\n')
    sheet = (f'<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-h" id="pl-pop">'
             f'<div class="pl-dev">{B.bar("", "")}<div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>')

    def more(skip):
        items = []
        for k in ORDER:
            if k == skip: continue
            v = B.VIDEOS[k]; im, _ = cover_img(k, '96px', False, v['name'])
            im = im.replace('width="1280" height="720"', 'width="96" height="54"')
            items.append(f'<li><a href="/parity/videos/{SLUG[k]}/">{im}<span><b>{esc(PAGES[k]["h1"])}</b><span>{v["d"]}</span></span></a></li>')
        return '<ul class="mv">' + ''.join(items) + '</ul>'

    out, entries = {}, []
    for k in ORDER:
        v, P, A = B.VIDEOS[k], PAGES[k], ART[k]
        url = HUB + SLUG[k] + '/'
        img, c1280 = cover_img(k, alt=f'{P["h1"]}: the video cover')
        if v['o'] == 'h':
            btn = (f'<button type="button" class="vplay pulse" data-code="{k}" data-src="{B.med(v["file"])}" data-src-hd="{B.med(v["hd"])}"{B.lite_attr(v["file"])} '
                   f'aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}"><span class="pbtn">{ic("pf")}</span></button>')
        else:
            btn = (f'<button type="button" class="vplay pulse" data-play="{k}" aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}"><span class="pbtn">{ic("pf")}</span></button>')
        fig = (f'<figure class="vid mtgp" id="v-main"><div class="pl pl-h"><div class="pl-dev">{B.bar(v["bar"], v["d"])}<div class="pl-scr">{img}{btn}</div></div>'
               '<i class="pl-deck" aria-hidden="true"><i></i></i></div></figure>')
        ms = v['moments']
        km = ('<h2>Key Moments</h2><ul class="km">' + ''.join(f'<li><button type="button" data-at="{s}"><b>{mmss(s)}</b>{esc(t)}</button></li>' for s, t in ms) + '</ul>') if ms else ''
        jdcard = ''
        if k == 'whynow':
            jdcard = ('<div class="who"><p class="wk">' + ic('user') + 'The Man Behind Parity Arbitrage</p>'
                      f'<figure class="jd">{B.JD_IMG}<figcaption><h2 class="jdn">JD Osorio</h2><p class="jdr">Founder &amp; CEO, Parity Arbitrage</p></figcaption></figure>'
                      f'<p class="wt">{esc(B.FOUNDER)}</p></div>')
        tx = (f'<h2>Transcript</h2><div class="faq"><details class="qa"><summary><span>Read Every Word Of This Video</span>{ic("chev")}</summary>'
              f'<p class="tx">{esc(v["transcript"])}</p></details></div>')
        sec = f'<a class="back" href="/parity/{P["sec"][0]}">{ic("arrow")}Read more on the Parity page: {esc(P["sec"][1])}</a>'
        sec += f'<a class="back" href="/parity/downloads/#dl-{SLUG[k]}">{ic("download")}Download this video</a>'   # downloads.py (MTG, 21 Dec 2026)
        crumb = (f'<ol class="crumb"><li><a href="/">MTG TRIBE</a></li><li><a href="/parity/">Parity Arbitrage</a></li><li><a href="/parity/videos/">Videos</a></li>'
                 f'<li aria-current="page">{esc(P.get("crumb", v["t"]))}</li></ol>')
        thumbs = [B.SITE + c1280, B.SITE + '/parity/img/' + A['og_file']] + ([B.SITE + B.poster(v)] if v['o'] == 'v' else [])
        vid = {'@type': 'VideoObject', '@id': url + '#video', 'name': v['name'], 'description': v['desc'], 'thumbnailUrl': thumbs,
               'uploadDate': v.get('up', B.UPLOADED), 'duration': v['iso'], 'contentUrl': 'https://media.mtgtribe.com/parity/media/' + v['file'], 'embedUrl': url,
               'inLanguage': 'en', 'isFamilyFriendly': True, 'keywords': ', '.join(v['tags']), 'transcript': v['transcript'],
               'author': mtg if v.get('by') == 'mtg' else {'@id': B.URL + '#parity'}, 'publisher': {'@id': B.SITE + '/#tribe'}, 'about': {'@id': B.URL + '#parity'},
               'potentialAction': {'@type': 'SeekToAction', 'target': url + '?t={seek_to_second_number}', 'startOffset-input': 'required name=seek_to_second_number'}}
        if ms:
            vid['hasPart'] = [{'@type': 'Clip', 'name': t, 'startOffset': s, 'endOffset': ms[i + 1][0] if i + 1 < len(ms) else v['sec'], 'url': f'{url}?t={s}'}
                              for i, (s, t) in enumerate(ms)]
        if k == 'whynow': vid['mentions'] = [{'@id': B.URL + '#jd-osorio'}]
        ld = [{'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': P['title'], 'description': P['lead'], 'inLanguage': 'en',
               'isPartOf': {'@id': B.SITE + '/#website'}, 'breadcrumb': {'@id': url + '#breadcrumb'}, 'mainEntity': {'@id': url + '#video'},
               'primaryImageOfPage': {'@type': 'ImageObject', 'url': B.SITE + c1280, 'width': 1280, 'height': 720}, 'about': {'@id': B.URL + '#parity'},
               'author': {'@id': B.SITE + '/altruva/#mtg'}, 'publisher': {'@id': B.SITE + '/#tribe'}, 'dateModified': B.MODIFIED}, vid,
              {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
                  {'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': B.SITE + '/'},
                  {'@type': 'ListItem', 'position': 2, 'name': 'Parity Arbitrage', 'item': B.URL},
                  {'@type': 'ListItem', 'position': 3, 'name': 'Parity Arbitrage Videos', 'item': HUB},
                  {'@type': 'ListItem', 'position': 4, 'name': P.get('crumb', v['t']), 'item': url}]},
              {'@type': 'WebSite', '@id': B.SITE + '/#website', 'url': B.SITE + '/', 'name': 'MTG TRIBE'}, tribe, mtg, parity] + ([jd] if k == 'whynow' else [])
        mtgv = {k: {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': 'v', 's': B.med(v['file']), 'h': B.med(v['hd']), 'p': a(B.poster(v)), **lite_of(v)}} if v['o'] == 'v' else {}
        pre = f'\n<link rel="preload" as="image" fetchpriority="high" href="{a(c1280.replace("1280", "640"))}">'
        doc = (head(P.get('st', P['title']), P.get('sd', P['lead']), url, A['og_file'], P['h1'], pre, ogt=P['title'], ogd=P['lead']) + crumb + f'<h1>{esc(P["h1"])}</h1><p class="wl">{esc(P["lead"])}</p>' + fig
               + km + jdcard + join + tx + sec + '<h2>More Parity Arbitrage Videos</h2>' + more(k)
               + f'<a class="back" href="/parity/videos/">{ic("play")}All Parity Arbitrage videos</a>' + foot + sheet
               + f'\n<script>window.MTGV={json.dumps(mtgv, separators=(",", ":"))};{B.SLOW_JS}</script>\n<script src="{a("/assets/tribe/mtg-player.js")}" defer></script>'
               + f'\n<script>{SEEK}{B.UD_JS}{B.sky_js()}</script>\n<script src="{a("/assets/video-return.js")}" defer></script>' + tail(ld) + '\n</body>\n</html>\n')
        out[SLUG[k]] = doc
        x = lambda s: html.escape(s, quote=False)
        entries.append(f'<url><loc>{url}</loc><lastmod>{B.MODIFIED}</lastmod><image:image><image:loc>{B.SITE}{c1280}</image:loc><image:title>{x(P["h1"])}</image:title></image:image>'
                       + (f'<image:image><image:loc>{B.SITE}/parity/img/parity-arbitrage-founder-ceo-jd-osorio.jpg</image:loc><image:title>JD Osorio, founder and CEO of Parity Arbitrage</image:title></image:image>' if k == 'whynow' else '')
                       + f'<video:video><video:thumbnail_loc>{B.SITE}{c1280}</video:thumbnail_loc><video:title>{x(v["name"])}</video:title>'
                       f'<video:description>{x(v["desc"])}</video:description><video:content_loc>https://media.mtgtribe.com/parity/media/{v["file"]}</video:content_loc>'
                       + f'<video:duration>{v["sec"]}</video:duration><video:publication_date>{v.get("up", B.UPLOADED)}</video:publication_date><video:family_friendly>yes</video:family_friendly>'
                       + ''.join(f'<video:tag>{x(t)}</video:tag>' for t in v['tags']) + '</video:video></url>')

    # the video dashboard (MTG, 21 Dec 2026): every video plays right here; GROUPS says the order, CARD the words
    def vbtn(k, cls, inner, label):
        return f'<button type="button" class="{cls}" data-play="{k}" aria-label="{esc(label)}">{inner}</button>'
    dv, cards_n, secs = {}, 0, 0
    groups = []
    for gi, (gk, gid, gname, gline, keys) in enumerate(GROUPS):
        cards = []
        for k in keys:
            v = B.VIDEOS[k]; title, line, tag = CARD[k]; cards_n += 1; secs += v['sec']
            im, c1280 = cover_img(k, '(max-width:760px) 92vw, 690px', cards_n <= 2, f'{title}: the video cover')
            if v['o'] == 'v': dv[k] = {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': 'v', 's': B.med(v['file']), 'h': B.med(v['hd']), 'p': a(B.poster(v)), **lite_of(v)}
            else: dv[k] = {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': 'h', 's': B.med(v['file']), 'h': B.med(v['hd']), 'p': a(c1280), **lite_of(v)}
            if v['o'] == 'v':       # a vertical video: its cover opens the pop-up phone (MTG, 17 Nov 2026)
                play = vbtn(k, 'vplay pulse', f'<span class="pbtn">{ic("pf")}</span>', f'Play: {title} ({v["d"]})')
                watch = vbtn(k, 'mini', f'{ic("pf")}Watch ({v["d"]})', f'Watch {title} ({v["d"]})')
            else:                   # a wide video plays in its own laptop, in place; its Watch button presses that cover
                play = (f'<button type="button" class="vplay pulse" data-code="{k}" data-src="{B.med(v["file"])}" data-src-hd="{B.med(v["hd"])}"{B.lite_attr(v["file"])} '
                        f'aria-label="{esc("Play: " + title + " (" + v["d"] + ")")}"><span class="pbtn">{ic("pf")}</span></button>')
                watch = (f'<button type="button" class="mini" data-start="{k}" aria-label="{esc("Watch " + title + " (" + v["d"] + ")")}">'
                         f'{ic("pf")}Watch ({v["d"]})</button>')
            cards.append(f'<li class="vd-card" data-k="{k}"><span class="vd-flag" aria-hidden="true">Up Next</span>'
                         f'<div class="pl pl-h"><div class="pl-dev">{B.bar(v["bar"], v["d"])}<div class="pl-scr">{im}{play}</div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div>'
                         f'<p class="vd-tag"><span class="vd-no">{cards_n}</span>{esc(tag)}<span class="vd-d">{v["d"]}</span></p>'
                         f'<h3>{esc(title)}</h3><p class="vd-l">{esc(line)}</p>'
                         f'<div class="vd-act">' + watch
                         + f'<a class="vd-more" href="/parity/videos/{SLUG[k]}/">Key Moments &amp; Transcript{ic("arrow")}</a>'
                         f'<span class="vd-done" hidden>{ic("check")}Watched</span></div></li>')
        groups.append(f'<section class="vd-grp" data-g="{gk}" id="{gid}" aria-labelledby="h-{gid}"><div class="vd-gh"><span class="n" aria-hidden="true">0{gi + 1}</span>'
                      f'<div><h2 id="h-{gid}">{esc(gname)}</h2><p>{esc(gline)}</p></div></div><ol class="vd-grid">' + ''.join(cards) + '</ol></section>')
    mins = round(secs / 60)
    tabs = (f'<nav class="vd-tabs" aria-label="Show the videos"><button type="button" data-f="all" aria-pressed="true">All Videos <i>{cards_n}</i></button>'
            + ''.join(f'<button type="button" data-f="{gk}" aria-pressed="false">{esc(gname)} <i>{len(keys)}</i></button>' for gk, gid, gname, gline, keys in GROUPS) + '</nav>')
    first = GROUPS[0][4][0]
    hero = (f'<section class="vd-hero" aria-labelledby="h-dash"><p class="eb"><span>&#9654;</span>Video Dashboard</p>'
            f'<h1 id="h-dash">Parity Arbitrage Videos</h1>'
            f'<p class="wl">Everything you need, in short videos: understand Parity first, then every step to get started, shown tap by tap. Tap any video to watch it right here.</p>'
            f'<ul class="vd-stats"><li><b>{cards_n}</b><span>Videos</span></li><li><b>{mins}</b><span>Minutes In All</span></li>'
            f'<li><b>{len(GROUPS[1][4])}</b><span>Step By Step</span></li></ul>'
            f'<div class="vd-prog" id="vd-prog" hidden><p class="vd-pt"><span><b id="vd-n">0</b> of {cards_n} videos watched</span>'
            f'<button type="button" class="vd-reset" id="vd-reset" hidden>Start over</button></p><div class="vd-bar" aria-hidden="true"><i id="vd-bar"></i></div>'
            f'<button type="button" class="mini" id="vd-go" {"data-start" if B.VIDEOS[first]["o"] == "h" else "data-play"}="{first}">{ic("pf")}<span id="vd-go-t">Start Here: {esc(CARD[first][0])} ({B.VIDEOS[first]["d"]})</span></button></div>'
            f'<p class="vd-dl"><a class="vd-more" href="/parity/downloads/">{ic("download")}Download The Videos{ic("arrow")}</a></p></section>')
    dash_js = ("(function(){var d=document,K='parity-videos-watched',W={},cur=null;try{W=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){}"
               "var cards=[].slice.call(d.querySelectorAll('.vd-card')),T=" + json.dumps({k: [CARD[k][0], B.VIDEOS[k]['d'], B.VIDEOS[k]['o']] for k in SLUG}) + ";"
               "var prog=d.getElementById('vd-prog'),go=d.getElementById('vd-go'),gt=d.getElementById('vd-go-t'),rs=d.getElementById('vd-reset');"
               "function save(){try{localStorage.setItem(K,JSON.stringify(W))}catch(e){}}"
               "function paint(){var n=0,nx=null;cards.forEach(function(c){var k=c.getAttribute('data-k'),w=!!W[k];if(w)n++;c.classList.toggle('seen',w);"
               "c.querySelector('.vd-done').hidden=!w;c.classList.remove('next');if(!w&&!nx)nx=c});if(nx&&n)nx.classList.add('next');"
               "d.getElementById('vd-n').textContent=n;d.getElementById('vd-bar').style.setProperty('--p',Math.round(n/cards.length*100)+'%');rs.hidden=!n;"
               "var k=nx?nx.getAttribute('data-k'):cards[0].getAttribute('data-k');go.removeAttribute(T[k][2]==='h'?'data-play':'data-start');go.setAttribute(T[k][2]==='h'?'data-start':'data-play',k);"
               "gt.textContent=(nx?(n?'Up Next: ':'Start Here: '):'All watched. Watch again: ')+T[k][0]+' ('+T[k][1]+')'}"
               "d.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-play],[data-start],.vplay[data-code]');if(b)cur=b.getAttribute('data-play')||b.getAttribute('data-start')||b.getAttribute('data-code')},true);"
               "d.addEventListener('click',function(e){var s=e.target.closest&&e.target.closest('[data-start]');if(!s)return;var c=d.querySelector('.vd-card[data-k=\"'+s.getAttribute('data-start')+'\"] .vplay');"
               "if(c){if(s.id==='vd-go'){var r=c.getBoundingClientRect();scrollBy(0,r.top+r.height/2-innerHeight/2)}c.click()}});"
               "function mark(e){var v=e.target;if(!cur||!v||v.tagName!=='VIDEO')return;if(e.type==='ended'||(v.duration&&v.currentTime/v.duration>.9)){if(!W[cur]){W[cur]=1;save();paint()}}}"
               "d.addEventListener('timeupdate',mark,true);d.addEventListener('ended',mark,true);"
               "rs.addEventListener('click',function(){W={};save();paint()});"
               "var tabs=[].slice.call(d.querySelectorAll('.vd-tabs button'));tabs.forEach(function(t){t.addEventListener('click',function(){var f=t.getAttribute('data-f');"
               "tabs.forEach(function(x){x.setAttribute('aria-pressed',x===t?'true':'false')});[].forEach.call(d.querySelectorAll('.vd-grp'),function(g){g.hidden=f!=='all'&&g.getAttribute('data-g')!==f})})});"
               "prog.hidden=false;paint()})();")
    hl = 'Parity Arbitrage Videos: Every Tutorial And Explainer In One Place'
    hst = 'Parity Arbitrage Videos: Every Tutorial And Explainer'
    hsd = (f'All {cards_n} Parity Arbitrage videos in one place: how it works, prediction markets explained, the 2FA, deposit and proof of payment '
           'tutorials, and the plan.')
    hd = ('The Parity Arbitrage video dashboard: ' + str(cards_n) + ' short videos. Understand Parity (how it works, what a prediction market is, why it is not crypto '
          'trading, the founder and CEO, your first week), then every step in MTG\'s voice (turn on 2FA, a real $1,000 deposit from Binance, your proof of payment), '
          'and the compensation plan for builders.')
    hub_ld = [{'@type': 'CollectionPage', '@id': HUB + '#webpage', 'url': HUB, 'name': hl, 'description': hd, 'inLanguage': 'en', 'isPartOf': {'@id': B.SITE + '/#website'},
               'about': {'@id': B.URL + '#parity'}, 'breadcrumb': {'@id': HUB + '#breadcrumb'}, 'dateModified': B.MODIFIED,
               'mainEntity': {'@type': 'ItemList', 'numberOfItems': cards_n, 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': HUB + SLUG[k] + '/', 'name': PAGES[k]['h1']}
                                                                                               for i, k in enumerate(k for g in GROUPS for k in g[4])]}},
              {'@type': 'BreadcrumbList', '@id': HUB + '#breadcrumb', 'itemListElement': [
                  {'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': B.SITE + '/'},
                  {'@type': 'ListItem', 'position': 2, 'name': 'Parity Arbitrage', 'item': B.URL},
                  {'@type': 'ListItem', 'position': 3, 'name': 'Parity Arbitrage Videos', 'item': HUB}]},
              {'@type': 'WebSite', '@id': B.SITE + '/#website', 'url': B.SITE + '/', 'name': 'MTG TRIBE'}, tribe, parity]
    out[''] = (head(hst, hsd, HUB, ART['hub']['og_file'], 'The Parity Arbitrage video dashboard: every tutorial and explainer', ogt=hl, ogd=hd)
               + '<ol class="crumb"><li><a href="/">MTG TRIBE</a></li><li><a href="/parity/">Parity Arbitrage</a></li><li aria-current="page">Videos</li></ol>'
               + hero + tabs + ''.join(groups) + join
               + f'<a class="back" href="/parity/downloads/">{ic("download")}Download the videos to keep or share</a>'
               + f'<a class="back" href="/parity/">{ic("arrow")}Back to the full Parity Arbitrage page</a>' + foot + sheet
               + f'\n<script>window.MTGV={json.dumps(dv, separators=(",", ":"))};{B.SLOW_JS}</script>\n<script src="{a("/assets/tribe/mtg-player.js")}" defer></script>'
               + f'\n<script>{dash_js}{B.UD_JS}{B.sky_js()}</script>\n<script src="{a("/assets/video-return.js")}" defer></script>' + tail(hub_ld) + '\n</body>\n</html>\n')
    x = lambda s: html.escape(s, quote=False)
    entries.insert(0, f'<url><loc>{HUB}</loc><lastmod>{B.MODIFIED}</lastmod><image:image><image:loc>{B.SITE}/parity/img/{ART["hub"]["og_file"]}</image:loc>'
                      f'<image:title>Parity Arbitrage videos</image:title></image:image></url>')
    for slug, doc in out.items():
        bad = [c for c in ('\u2014', '\u2013') if c in doc]
        if bad: raise SystemExit('em or en dash on the video page ' + slug)
        d = os.path.join(B.REPO, 'parity', 'videos', slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(doc)
    return entries
