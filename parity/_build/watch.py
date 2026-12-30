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
import sys as _sys

SLUG = {'explainer': 'parity-arbitrage-explained', 'predict': 'what-is-a-prediction-market', 'arb': 'how-does-arbitrage-work', 'game': 'everybody-sees-the-game',
        'diff': 'is-parity-arbitrage-crypto-trading', 'luck': 'is-parity-arbitrage-gambling', 'whynow': 'founder-ceo-jd-osorio', 'week': 'how-to-start-parity-arbitrage', 'timing': 'when-does-parity-start-trading', 'plan': 'compensation-plan', 'lead': 'build-your-team-of-ten', 'invite': 'how-to-invite-without-chasing',
        'deposit': 'how-to-deposit-on-parity-arbitrage', 'proof': 'proof-of-payment', 'twofa': '2fa-setup'}
ORDER = ['explainer', 'predict', 'arb', 'game', 'diff', 'luck', 'whynow', 'week', 'timing', 'plan', 'lead', 'invite', 'deposit', 'proof', 'twofa']
TITLE_MAX, DESC_MAX = 60, 160
HUB = 'https://mtgtribe.com/parity/videos/'

# per video: the page heading, its one line, its title tag, the cover and preview words (covers.py), the section of the main page it belongs to.
# 21 Dec 2026 (the audit): st is the title tag, 60 characters or less so a search result shows all of it (title stays for link previews and the
# search data); sd is the description tag where the visible line (lead) is longer than the 160 characters a search result shows.
PAGES = {
 'explainer': dict(h1='Parity Arbitrage Explained: How Prediction Market Arbitrage Works',
                   title='Parity Arbitrage Explained (Video): How It Works In 2 Minutes', st='Parity Arbitrage Explained: How It Works (2 Minute Video)',
                   lead="If you only watch one video, start with this one. It's Parity's own, and it's 2:16 long: the same event can carry two prices on two prediction markets, and Parity's technology is built to find that gap.",
                 sd="Parity's own 2:16 explainer: the same event can carry two prices on two prediction markets, and Parity's technology is built to find that gap.",
                   sec=('#how', 'How Parity Works')),
 'predict': dict(h1='What Is A Prediction Market? Prediction Markets Explained Simply',
                 title='What Is A Prediction Market? Explained Simply (Video, 2 Minutes)', st='What Is A Prediction Market? Explained Simply (Video)',
                 lead="Never heard of a prediction market? This is where I'd start with you. A jar of sweets explains it: YES and NO on real questions, a price between $0 and $1.00, what that price tells you, and why the same question can carry two prices.",
                 sd='A jar of sweets explains it: YES and NO on real questions, a price between $0 and $1.00, and why the same question can carry two prices. In 1:48.',
                 sec=('#how', 'How Parity Works')),
 'arb': dict(h1='How Does Arbitrage Work? Prediction Market Arbitrage, Step By Step',
             title='How Does Arbitrage Work? Prediction Market Arbitrage Explained (Video, 2 Minutes)', st='How Does Arbitrage Work? Explained In 2 Minutes (Video)',
             lead="Once you see this one, the rest of Parity makes sense. Two money changers on one street: the same thing, two prices. Then one question on two platforms, 43 cents and 54 cents, and the 3 cent gap between 97 cents and $1.00.",
             sd='Two money changers on one street explain it. Then one question on two platforms: 43 cents plus 54 cents, and the 3 cent gap to $1.00. In 2:03.',
             sec=('#how', 'How Parity Works')),
 'game': dict(h1='Everybody Sees The Game, Not Everybody Sees The Market',
              title='Everybody Sees The Game: Prediction Market Arbitrage Explained (Parity Arbitrage Video)', st='Everybody Sees The Game: Prediction Market Arbitrage (Video)',
              lead="I love this one. It's Parity's own story, told as one basketball shot: while everyone watches the ball, Parity watches the gap between the prices, not the outcome of the game.",
                 sd="Parity Arbitrage's own story, told as one basketball shot: the opportunity is the gap between the prices, not the outcome of the game.",
              sec=('#v-game', 'Everybody Sees The Game')),
 'diff': dict(h1='Is Parity Arbitrage Crypto Trading? Prediction Market Arbitrage vs Crypto Trading',
              title='Is Parity Arbitrage Crypto Trading? The Difference In 2 Minutes (Video)', st='Is Parity Arbitrage Crypto Trading? The Difference (Video)',
              lead="No, and I'm glad you asked. Crypto trading guesses whether a price goes up or down. Parity measures a price gap that's already there. A roller coaster rider and an engineer show you the difference, in 2:04.",
                 sd='No. Crypto trading guesses whether a price goes up or down. Parity measures a price gap that is already there: the rider and the engineer.',
              sec=('#diff', 'The Difference')),
 'luck': dict(h1='Is Parity Arbitrage Gambling? Arbitrage vs Gambling, Side By Side',
              title='Is Parity Arbitrage Gambling? Arbitrage vs Gambling In 2 Minutes (Video)', st='Is Parity Arbitrage Gambling? The Difference (Video)',
              lead="It's a fair question, so let's answer it properly. A gambler needs a winner. Arbitrage needs a gap. A roulette wheel and one coin show you the difference, the risks included, in 2:28.",
              sd='A gambler needs a winner. Arbitrage needs a gap. A roulette wheel and one coin show the difference, the risks included, in a 2:28 video.',
              sec=('#diff', 'The Difference')),
 'lead': dict(h1='How To Build A Strong Parity Team: Find Your 10 In 7 Steps',
              title='How To Build A Strong Parity Arbitrage Team: 7 Simple Steps With MTG (Video, 5 Minutes)', st='How To Build A Parity Arbitrage Team: 7 Steps (Video)',
              lead="Has even one person joined through your link? Then you're already a leader. I'll take you through seven steps to find your 10, teach them, and lift them up, in 4:56.",
                 sd="One person joined through your link? You're already a leader. Seven steps to find your 10, teach them, and lift them up, in a 4:56 video.",
              sec=('#lead', 'Build Your Team')),
 'invite': dict(h1='How To Invite People Without Chasing Them: The Exact Words',
                title='How To Invite People To Your Business Without Chasing: The Exact Words, In 6 Steps (Video)', st='How To Invite People Without Chasing: 6 Steps (Video)',
                lead="Invite people the way you'd invite them to your birthday. I'll give you the exact words, from the first message to a kind no, in six steps and 4:54.",
                 sd="Invite people the way you'd invite them to your birthday: the exact words, from the first message to a kind no, in six steps and 4:54.",
                sec=('#lead', 'Build Your Team')),
 'whynow': dict(h1='Who Is The Founder And CEO Of Parity Arbitrage? Meet JD Osorio',
                title='Parity Arbitrage Founder And CEO: JD Osorio (Video) | Why Now', st='Parity Arbitrage Founder And CEO: JD Osorio (Video)',
                lead="JD Osorio is the founder and CEO of Parity Arbitrage. You should know who's building something before you join it, so this 1:55 video shows you who is behind Parity, how prediction markets grew in 2026, the story so far, and what comes next.",
                sd='JD Osorio is the founder and CEO of Parity Arbitrage. In 1:55: how prediction markets grew in 2026, who is behind Parity, and what comes next.',
                sec=('#who', 'Who Is Behind Parity?'), crumb='Founder And CEO JD Osorio'),
 'week': dict(h1='How To Start With Parity Arbitrage: Step By Step, Like Catching A Flight',
              title='How To Start With Parity Arbitrage, Step By Step (Video, 2 Minutes)', st='How To Start With Parity Arbitrage, Step By Step (Video)',
              lead="If you've ever caught a flight, you can do this: your free account, two-factor authentication, your funds, your proof of payment, and how withdrawals and the 90-day hold work, in 1:58. And if you get stuck, I'm on WhatsApp.",
              sd='If you can catch a flight, you can do this: your free account, 2FA, your funds, your proof of payment, withdrawals and the 90-day hold. In 1:58.',
              sec=('#start', 'Start In 3 Simple Steps')),
 'timing': dict(h1='When Does My Parity Deposit Start Trading? Posted, Trades, Results',
                title='When Does My Parity Arbitrage Deposit Start Trading? The 3 Days Explained (Video)', st='When Does My Parity Deposit Start Trading? (Video)',
                lead="Think of a bakery. Your deposit is posted today, trades tomorrow, and shows results the day after, just like dough, oven and bread. Plus the 7 PM Panama cutoff, and how compounding works, in 1:39.",
                sd='A bakery explains it: posted today, trades tomorrow, results the day after. Plus the 7 PM Panama time cutoff and how compounding works. In 1:39.',
                sec=('#timing', 'Timing Is Everything')),
 'plan': dict(h1='Parity Arbitrage Compensation Plan Explained: 9%, 4% And 2% On 3 Levels',
              title='Parity Arbitrage Compensation Plan Explained (Video): 3 Levels, Worked Out With An Example', st='Parity Arbitrage Compensation Plan Explained (Video)',
              lead="You don't have to invite anyone. But if you'd like to understand the plan, a choir makes it easy: one voice teaches 10, and each of them teaches 10 more. That's how Parity's optional 3-level plan adds up, worked out with a $100 example in 2:12. An example, not a promise.",
              sd="One voice teaches 10, and each teaches 10 more: how Parity's optional 3-level plan adds up, with a $100 example. An example, not a promise.",
              sec=('#plan', 'For Builders')),
 'deposit': dict(h1='How To Deposit On Parity Arbitrage From Binance, Step By Step',
                 title='How To Deposit On Parity Arbitrage From Binance (Video): A Real $1,000 Deposit, Step By Step', st='How To Deposit On Parity Arbitrage From Binance (Video)',
                 lead="I filmed my own $1,000 deposit, so that you can follow it tap by tap: your Parity deposit address, USDT on BEP20 from Binance, why I sent $1,001, the proof of payment, what happens next, and adding more later from $250.",
                 sd='A real $1,000 deposit, every tap shown: your Parity deposit address, USDT on BEP20 from Binance, why you send $1,001, and your proof of payment.',
                 sec=('#start', 'Start In 3 Simple Steps')),
 'proof': dict(h1='How To Submit Your Proof Of Payment On Parity Arbitrage',
               title='Parity Arbitrage Deposit: How To Submit Your Proof Of Payment (Video)', st='Parity Arbitrage Proof Of Payment: How To Submit It (Video)',
               lead="You've sent your deposit. Now show Parity which one is yours: tap Funds, fill in Amount sent / to send, and paste your Transaction hash, like the slip for your suitcase at the airport. I'll show you every tap.",
                 sd='Tap Funds, send your USDT or USDC, then fill in Amount sent / to send and paste your Transaction hash. Every tap, step by step.',
               sec=('#proof', 'Proof Of Payment')),
 'twofa': dict(h1='How To Turn On 2FA On Parity Arbitrage With Google Authenticator',
               title='Parity Arbitrage 2FA Setup With Google Authenticator (Video, Step By Step)', st='Parity Arbitrage 2FA Setup: Google Authenticator (Video)',
               lead="Let's put a second lock on your door. I'll show you every tap: Google Authenticator, the QR code, and where to keep your 8 backup codes.",
                 sd='Protect your Parity withdrawals with two-factor authentication: Google Authenticator, the QR code and your 8 backup codes, every tap shown.',
               sec=('#start', '3 Simple Steps')),
}

# the artwork (tools/parity/covers.py watch): cover (16:9, vertical videos only), og (1200x630 preview)
ART = {
 'explainer': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:16', og=['Parity Arbitrage', '<span class="g">Explained</span>', 'In 2 Minutes'],
                   sub='Same event, two prices. How Parity finds the gap between prediction markets.', wide='parity-arbitrage-explained-cover-1280.webp'),
 'predict': dict(eye='PARITY ARBITRAGE VIDEO &middot; 1:48', og=['What Is A', '<span class="g">Prediction</span>', '<span class="g">Market?</span>'],
                 sub='One jar of sweets explains it: YES, NO, the price, and the gap Parity looks for.', wide='what-is-a-prediction-market-explained-cover-1280.webp',
                 poster='what-is-a-prediction-market-explained-phone.webp'),          # a phone-shaped picture from the film, for the dashboard's door and the fans
 'arb': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:03', og=['How Does', '<span class="g">Arbitrage</span>', 'Work?'],
             sub='One street, two prices. Then one question on two platforms, and the 3 cent gap between them.', wide='how-does-arbitrage-work-cover-1280.webp'),
 'game': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:08', og=['Everybody Sees', 'The Game.', '<span class="g">Not The Market.</span>'],
              sub="Prediction market arbitrage in one basketball shot.", wide='parity-arbitrage-everybody-sees-the-game-cover-1280.webp'),
 'diff': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:04', og=['Is Parity', '<span class="g">Crypto Trading?</span>', 'No. Here Is Why.'],
              sub='The rider guesses the next move. The engineer measures a price gap that is already there.', wide='is-parity-arbitrage-crypto-trading-explained-cover-1280.webp'),
 'luck': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:28', og=['Is Parity', '<span class="g">Gambling?</span>', 'See The Difference'],
              sub='One crosses their fingers. One checks the numbers.', wide='is-parity-arbitrage-gambling-cover-1280.webp'),
 'lead': dict(eye='PARITY ARBITRAGE VIDEO &middot; 4:56', og=['Stop Chasing', 'People. <span class="g">Find</span>', '<span class="g">Your 10.</span>'],
              sub='Seven simple steps to build a strong team, with MTG.', wide='how-to-build-a-parity-arbitrage-team-cover-1280.webp'),
 'invite': dict(eye='PARITY ARBITRAGE VIDEO &middot; 4:54', og=['Invite People.', '<span class="g">Never Chase</span>', '<span class="g">Them.</span>'],
                sub='The exact words to send, in six simple steps, with MTG.', wide='how-to-invite-people-without-chasing-cover-1280.webp'),
 'whynow': dict(eye='PARITY ARBITRAGE VIDEO &middot; 1:55', og=['Who Is The', '<span class="g">Founder &amp; CEO</span>', 'Of Parity Arbitrage?'], os=60,
                sub='Meet JD Osorio, and see how prediction markets grew in 2026.', wide='parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-cover-1280.webp',
                poster='parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-phone.webp', face=True),
 'week': dict(eye='PARITY ARBITRAGE VIDEO &middot; 1:58', og=['How Do I Start', '<span class="g">With Parity?</span>', 'Step By Step'],
              sub='If you can catch a flight, you can do this: account, 2FA, funds and proof.', wide='how-to-start-parity-arbitrage-explained-cover-1280.webp',
              poster='how-to-start-parity-arbitrage-explained-phone.webp'),
 'timing': dict(eye='PARITY ARBITRAGE VIDEO &middot; 1:39', og=['When Does', '<span class="g">My Deposit</span>', 'Start Trading?'],
                sub='Posted, trades, results: three days, like a good bakery. And the 7 PM Panama cutoff.', wide='when-does-parity-arbitrage-start-trading-cover-1280.webp'),
 'plan': dict(eye='PARITY ARBITRAGE VIDEO &middot; 2:12', og=['The Parity', '<span class="g">Compensation</span>', '<span class="g">Plan</span>'],
              sub='One voice teaches 10. How big is the choir? The 3 levels in one example, not a promise.', wide='parity-arbitrage-compensation-plan-3-levels-explained-cover-1280.webp',
              poster='parity-arbitrage-compensation-plan-3-levels-explained-phone.webp'),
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
 'hub': dict(eye='VIDEO DASHBOARD &middot; 15 VIDEOS', og=['Parity Arbitrage', '<span class="g">Video</span>', '<span class="g">Dashboard</span>'], os=66,
             sub='Understand Parity, then every step: 2FA, a real $1,000 deposit, your proof of payment.',
             fan=['what-is-a-prediction-market-explained-phone.webp', 'how-to-deposit-on-parity-arbitrage-from-binance-poster.webp', 'parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-phone.webp']),
}
# the dashboard's small pictures (python3 tools/parity/covers.py small): 400 wide covers for the rows, 171 wide phone screens for the two doors
THUMBS = {k: f'dash-{s}-400.webp' for k, s in SLUG.items()}
FANS = {k: f'dash-{s}-171.webp' for k, s in SLUG.items()}
for k, s in SLUG.items():
    ART[k].update(url='mtgtribe.com/parity/videos/' + s, og_file='og-parity-video-' + s + '.jpg')
ART['hub'].update(url='mtgtribe.com/parity/videos', og_file='og-parity-videos.jpg')
# the downloads page's social preview (downloads.py; drawn by `tools/parity/covers.py watch downloads`)
ART['downloads'] = dict(eye='DOWNLOADS &middot; 15 VIDEOS', og=['Download', 'The <span class="g">Parity</span>', '<span class="g">Videos</span>'], os=76, subtop=372,
                        sub='Every tutorial and explainer in full HD. One tap saves it to your phone.',
                        fan=['parity-arbitrage-2fa-setup-tutorial-poster.webp', 'what-is-a-prediction-market-explained-phone.webp', 'how-to-start-parity-arbitrage-explained-phone.webp'],
                        url='mtgtribe.com/parity/downloads', og_file='og-parity-downloads.jpg')

# the Team Room's social preview (team.py; `tools/parity/covers.py watch team`): the club house of the video "How To Invite Without Chasing"
ART['team'] = dict(eye='FOR PARITY MEMBERS', og=['The', '<span class="g">Team Room</span>'], os=92, subtop=322,
                   sub='Your first 7 days, the exact words to send, and your 10 names. All in one place.', wide='parity-team-room-art.webp', nopl=True,
                   url='mtgtribe.com/parity/team-room', og_file='og-parity-team-room.jpg')

def dl_mb(B, f):
    from downloads import mb
    return mb(os.path.getsize(os.path.join(B.REPO, 'parity', 'media', f)))

# The titles of the videos on the dashboard (dash.py: its sections, order and one line per video) and on the downloads page (downloads.py).
CARD = {
 'explainer': ('Parity Arbitrage Explained', "Parity's own explainer: one event, two prices, and the gap Parity's technology looks for.", "Parity's Own Video"),
 'predict': ('What Is A Prediction Market?', 'YES or NO on real questions, priced between $0 and $1.00: the market Parity works in, explained simply.', 'Explainer'),
 'arb': ('How Does Arbitrage Work?', 'The same thing, two prices: one street, one question on two platforms, and the 3 cent gap between them.', 'Explainer'),
 'diff': ('Is This Crypto Trading?', "No. Crypto trading guesses where a price goes; Parity measures a price gap that's already there.", 'Explainer'),
 'luck': ('Is This Gambling?', 'A gambler needs a winner, arbitrage needs a gap: a roulette wheel and one coin show the difference.', 'Explainer'),
 'game': ('Everybody Sees The Game', "Parity's own story in one basketball shot: the opportunity is the gap between the prices, not the score.", 'Explainer'),
 'lead': ('Build Your Team Of 10', "One person joined through your link? You're already a leader. MTG's seven steps to find your 10.", 'For Builders'),
 'invite': ('How To Invite Without Chasing', 'The exact words to send, from the first message to a kind no, in six simple steps.', 'For Builders'),
 'whynow': ('Why Now? Meet The Founder', 'The road that grew, JD Osorio, founder and CEO, and what comes next.', 'Explainer'),
 'week': ('How Do I Start?', 'If you can catch a flight, you can do this: your account, 2FA, your funds and your proof of payment.', 'Explainer'),
 'timing': ('When Does My Money Start Working?', 'Posted, trades, results: three days like a good bakery, and the 7 PM Panama time cutoff.', 'Explainer'),
 'twofa': ('Turn On 2FA', 'Protect your withdrawals with Google Authenticator: the QR code, your six-digit code, your backup codes.', 'Tutorial'),
 'deposit': ('Deposit From Binance', 'A real $1,000 deposit, every tap shown: your own address, the right network, and why you send $1,001.', 'Tutorial'),
 'proof': ('Submit Your Proof Of Payment', 'Amount sent and your transaction hash, so Parity can verify and credit your deposit.', 'Tutorial'),
 'plan': ('How Does The Compensation Plan Work?', "One voice teaches 10: 9%, 4% and 2% on 3 levels, worked out with a $100 example. An example, not a promise.", 'For Builders'),
}
assert sorted(CARD) == sorted(SLUG), 'every video has its title'

def mmss(s): return f'{s // 60}:{s % 60:02d}'

WCSS = """
.appbar:before{opacity:1}
.wv{width:min(100% - 32px,var(--col));margin:0 auto;padding:22px 0 30px}
.wv .wl{color:var(--soft);font-size:1.02rem;line-height:1.6}
.wv .back{display:inline-flex;align-items:center;gap:8px;margin-top:18px;color:var(--soft);font-weight:700}
.wv .end{margin-top:26px}
"""
# a video's own page (the facelift, MTG, 23 Dec 2026): the dashboard's look (dash.CSS comes first), its number, the key moments as a timeline you tap
VCSS = """
.wp{--c:var(--teal)}.wp.tu{--c:var(--gold)}
.wv.wp{padding-top:14px}
.trail{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0}
.trail a{display:inline-flex;align-items:center;gap:8px;min-height:44px;color:var(--soft);font-weight:700;font-size:.92rem;text-decoration:none}.trail a:hover{color:#fff}
.trail a .ic{width:17px;height:17px;transform:rotate(180deg)}
.trail .num{padding:7px 14px;border-radius:99px;font-weight:800;font-size:.84rem;line-height:1.1;color:var(--c);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 55%,transparent)}
.wh{padding:16px 0 0;text-align:center}
.wv .wh h1{margin:0;font-size:clamp(1.85rem,8vw,3.1rem);line-height:1.05;letter-spacing:-.035em;text-wrap:balance}
.wh h1 span{display:block;margin-top:10px;font-size:.52em;line-height:1.22;letter-spacing:-.015em;color:var(--c)}
.wh .wl{margin:14px auto 0;max-width:34em;text-wrap:pretty}
.wp .vid{margin:22px auto 0;max-width:none}
.acts{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 26px;margin:18px 0 0}
.acts a{display:inline-flex;align-items:center;gap:9px;min-height:44px;font-weight:700;font-size:.95rem;color:#fff;text-decoration:none}.acts a:hover{text-decoration:underline;text-underline-offset:5px}
.acts .ic{width:18px;height:18px;color:var(--c)}
.wp .vs{--c:inherit;margin-top:30px;padding-bottom:24px}
.wp .vsh h2{font-size:clamp(1.8rem,7.6vw,2.7rem)}
.kl{position:relative;margin:18px 0 0;padding:0;list-style:none}
.kl button{position:relative;display:grid;grid-template-columns:3.1rem 13px minmax(0,1fr);gap:0 13px;align-items:center;width:100%;min-height:52px;margin:0;padding:9px 8px 9px 4px;border:0;border-radius:14px;background:none;color:#fff;font:inherit;text-align:left;cursor:pointer;
 -webkit-tap-highlight-color:transparent;transition:background-color .2s}
.kl button:hover{background:color-mix(in srgb,var(--c) 13%,transparent)}.kl button:focus-visible{outline:3px solid #fff;outline-offset:-2px}
.kl b{font-weight:800;font-size:1rem;text-align:right;color:var(--c);font-variant-numeric:tabular-nums}
.kl i{position:relative;z-index:1;display:block;width:13px;height:13px;border-radius:50%;background:#0a222d;box-shadow:inset 0 0 0 3px var(--c);transition:transform .2s var(--ease)}
.kl button:hover i{transform:scale(1.35)}
.kl li{position:relative}.kl li:before{content:"";position:absolute;left:calc(4px + 3.1rem + 13px + 5.5px);top:0;bottom:0;width:2px;background:color-mix(in srgb,var(--c) 38%,transparent)}
.kl.a li:first-child:before{top:50%}.kl.z li:last-child:before{bottom:50%}
.kl button>span{font-weight:600;font-size:1.01rem;line-height:1.32}
.km2>.kl{margin:0}.km2 summary,.txd summary{display:flex;align-items:center;justify-content:center;gap:10px;min-height:52px;margin:12px 0 0;border-radius:99px;cursor:pointer;list-style:none;font-weight:800;box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 55%,transparent);-webkit-tap-highlight-color:transparent}
.km2 summary::-webkit-details-marker,.txd summary::-webkit-details-marker{display:none}
.km2 summary:focus-visible,.txd summary:focus-visible{outline:3px solid #fff;outline-offset:3px}
.km2 summary .ic,.txd summary .ic{width:19px;height:19px;color:var(--c);transition:transform .3s var(--ease)}.txd[open] summary .ic{transform:rotate(180deg)}
.km2[open] summary{display:none}
.txd{margin-top:16px}.txd p{margin:16px 4px 0;font-size:1.03rem;line-height:1.7;color:var(--soft)}
.upn{margin:30px 0 0}
.upn>p{margin:0 0 12px;text-align:center;font-weight:800;font-size:1.25rem;letter-spacing:-.015em}
.upn a{display:grid;grid-template-columns:minmax(110px,42%) minmax(0,1fr);gap:0 18px;align-items:center;padding:14px 16px 18px 14px;border-radius:24px;color:#fff;text-decoration:none;background:color-mix(in srgb,var(--c) 12%,#0a222d);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 60%,transparent),0 26px 44px -26px rgba(0,0,0,.95)}
.upn a:hover{background:color-mix(in srgb,var(--c) 20%,#0a222d)}.upn a:focus-visible{outline:3px solid #fff;outline-offset:3px}
.upn b{display:block;margin:3px 0;font-size:1.18rem;line-height:1.2;letter-spacing:-.015em;text-wrap:balance}.upn .k{font-weight:800;font-size:.84rem;color:var(--c)}.upn .l{font-size:.9rem;line-height:1.4;color:var(--soft)}@media (max-width:359px){.upn a{grid-template-columns:92px minmax(0,1fr);gap:0 10px;padding:12px 10px 16px 12px}}.upn b{overflow-wrap:break-word}
.vr h3 a{color:inherit;text-decoration:none}.vr h3 a:after{content:"";position:absolute;inset:0;z-index:1;border-radius:14px}.vr h3 a:focus-visible{outline:none}.vr h3 a:focus-visible:after{outline:3px solid #fff;outline-offset:-3px}
.sg{margin:26px 0 0;text-align:center;font-weight:800;font-size:1.12rem;color:var(--c)}
.wp .vs .vl{margin-top:12px}.wp .xp{--c:var(--teal)}.wp .tu{--c:var(--gold)}.wp .xp .no{color:#fff;background:#0b2430;box-shadow:inset 0 0 0 2px var(--c)}.wp .xp .vr:before{display:none}
.wp .who{max-width:none;margin:34px 0 0;padding:0;border-radius:0;background:none;box-shadow:none;text-align:center}
.wp .jd{display:grid;justify-items:center;gap:16px;margin:0}.wp .jdp{width:168px;height:168px;padding:4px;box-shadow:0 0 0 7px rgba(233,189,102,.12),0 24px 44px -14px rgba(0,0,0,.9),0 0 60px -6px rgba(233,189,102,.4)}
.wp .jd .jdn{margin:0;max-width:none;font-size:clamp(1.9rem,8vw,2.6rem);line-height:1.05;letter-spacing:-.035em}.wp .jdr{margin:7px 0 0;font:800 1rem/1.3 var(--font);letter-spacing:0;text-transform:none}
.wk{margin:0 0 6px;font-weight:700;font-size:.95rem;color:var(--soft)}
.wp .wt{margin:14px auto 0;max-width:34em;font-size:1rem;line-height:1.6;text-wrap:pretty}
.wp .env{margin-top:38px}.wp .env .card{padding-bottom:86px}
@media (min-width:600px){.upn a{grid-template-columns:250px minmax(0,1fr);gap:0 26px;padding:20px 24px 24px 20px}.upn b{font-size:1.5rem}.upn .l{font-size:1.02rem}.kl button>span{font-size:1.1rem}.wh{padding-top:24px}}
"""

SEEK = """(function(){var d=document,m=d.querySelector('#v-main .vplay');if(!m)return;
function seek(at){var n=0;(function f(){var v=d.querySelector('#player video')||d.querySelector('#v-main video');if(v){var g=function(){try{v.currentTime=at}catch(e){}};
if(v.readyState>=1)g();else v.addEventListener('loadedmetadata',g,{once:true})}else if(n++<60)setTimeout(f,100)})()}
d.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-at]');if(!b)return;m.click();seek(+b.getAttribute('data-at'))});
var q=/[?&]t=(\\d+)/.exec(location.search);if(q)m.addEventListener('click',function(){seek(+q[1])},{once:true})})();"""


def write_all(B):
    """Writes parity/videos/index.html and parity/videos/<slug>/index.html; returns their sitemap <url> entries."""
    esc, ic, a = B.esc, B.ic, B.a
    css = open(os.path.join(B.HERE, 'parity.css')).read() + WCSS
    css = B.re.sub(r'/\*.*?\*/', '', css, flags=B.re.S); css = B.re.sub(r'\s*\n\s*', '', css)
    import dash
    env = open(os.path.join(B.HERE, 'sections.css')).read().split('/* @env', 1)[1].split('*/', 1)[1].split('/* @end */', 1)[0]   # the invitation's envelope
    vcss = '<style>' + dash.squeeze(B, dash.CSS + VCSS + env) + '</style>\n</head>'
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
        pat = v['cover'] if 'cover' in v else B.COVER if k == 'explainer' else '/parity/img/' + ART[k]['cover'] + '-{}.webp'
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
<meta name="theme-color" content="#071821">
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
<a class="skip" href="#main">Skip to the page</a>
{B.SPRITE}
<div class="appbar"><header class="top">
 <a class="brand" href="/parity/" aria-label="Parity Arbitrage, MTG's Parity page">{B.mark()}<span class="bn">Parity</span><span class="bt">Arbitrage</span></a>
 <div class="tr"><a class="login" {L}>{ic("login")}<span>Log In</span>{NT}</a>{B.DASH}</div>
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
    foot = (f'</main>\n<footer class="foot"><p>This is my own page as an independent Parity member, not Parity\'s official website (parity.club). Invited by someone else? '
            f'Please use their link. Trading and arbitrage involve risk, including loss of capital, and returns are not guaranteed. '
            f'<a href="{B.PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p><p class="mtg">MTG 👑 | Your Digital Architect</p></footer>\n')
    sheet = (f'<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-h" id="pl-pop">'
             f'<div class="pl-dev">{B.bar("", "")}<div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>')

    vorder = [k for sc in dash.SECTIONS for k in sc['keys']]            # the dashboard's order and numbers
    sect = {k: sc for sc in dash.SECTIONS for k in sc['keys']}
    number = lambda k: sect[k]['keys'].index(k) + 1

    def thumb(k): return (f'<span class="th" aria-hidden="true"><img src="{a("/parity/img/" + THUMBS[k])}" width="400" height="225" loading="lazy" decoding="async" alt=""><i>{ic("pf")}</i></span>')

    def more(skip):
        """every other video, as the dashboard's rows, section by section; the whole row opens that video's page"""
        h = ''
        for sc in dash.SECTIONS:
            rows = ''.join(f'<li class="vr"><span class="no" aria-hidden="true">{number(k)}</span>{thumb(k)}<div class="vr-t"><h3><a href="/parity/videos/{SLUG[k]}/">{esc(CARD[k][0])}</a></h3>'
                           f'<div class="vm"><span class="du">{ic("pf")}{B.VIDEOS[k]["d"]}</span></div></div></li>' for k in sc['keys'] if k != skip)
            h += f'<div class="{sc["c"]}"><p class="sg">{sc["name"]}</p><ul class="vl">{rows}</ul></div>'
        return h

    invite = (f'<div class="env"><span class="flap" aria-hidden="true"></span><div class="card"><p class="cb">{B.mark("mk")}<span>Parity Arbitrage</span></p><h2>Your Invitation Is Ready.</h2>'
              f'<p class="by1">{B.face(64, True)}<span>From MTG, To You</span></p></div><div class="pocket"><p class="pmin">Minimum To Start<b>{B.MIN}</b></p><p>You can only join Parity by personal invitation, and my link is yours. The minimum is expected to rise to {B.RISE}.</p>'
              f'<a class="cta" {R}>Join Parity Now{NT} {ic("arrow", "go")}</a><p class="mem">Already a member? <a {L}>{ic("login")}Log In To Parity{NT}</a></p></div></div>')
    sky = B.minjs(open(os.path.join(B.HERE, "sky.js")).read())
    global H                                          # the page's parts, for the dashboard's bar and downloads.py
    H = dict(cover_img=cover_img, lite_of=lite_of, head=head, tail=tail, foot=foot, sheet=sheet, join=join, R=R, L=L, NT=NT, tribe=tribe, parity=parity)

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
        ms = v['moments']; sc = sect[k]
        row = lambda m: f'<li><button type="button" data-at="{m[0]}"><b>{mmss(m[0])}</b><i aria-hidden="true"></i><span>{esc(m[1])}</span></button></li>'
        cut = 7 if len(ms) > 9 else len(ms)                    # a long video shows its first moments and opens the rest on a tap
        km = ''
        if ms:
            km = (f'<section class="vs" id="moments" aria-labelledby="h-km"><div class="vsh"><h2 id="h-km">Key Moments</h2><p class="sl">Tap a time and the video starts right there.</p></div>'
                  f'<ol class="kl a{"" if len(ms) > cut else " z"}">' + ''.join(map(row, ms[:cut])) + '</ol>'
                  + (f'<details class="km2"><summary>Show {len(ms) - cut} More Moments{ic("chev")}</summary><ol class="kl z">' + ''.join(map(row, ms[cut:])) + '</ol></details>' if len(ms) > cut else '') + '</section>')
        jdcard = ''
        if k == 'whynow':
            jdcard = (f'<div class="who"><figure class="jd">{B.JD_IMG.replace(B.JD_SIZE, B.JD_SIZE.replace("112", "168"))}<figcaption><p class="wk">The Man Behind Parity Arbitrage</p><h2 class="jdn">JD Osorio</h2>'
                      f'<p class="jdr">Founder &amp; CEO, Parity Arbitrage</p></figcaption></figure><p class="wt">{esc(B.FOUNDER).replace("co-founder", "co&#8209;founder")}</p></div>')
        sent = B.re.split(r'(?<=[.!?])\s+(?=[A-Z"\'$0-9])', v['transcript'])
        paras = [' '.join(sent[n:n + 5]) for n in range(0, len(sent), 5)]                    # short paragraphs: the words are the video's own
        tx = (f'<section class="vs" id="transcript" aria-labelledby="h-tx"><div class="vsh"><h2 id="h-tx">Transcript</h2><p class="sl">Prefer to read? Here is every word of this video.</p></div>'
              f'<details class="txd"><summary>Read The Transcript{ic("chev")}</summary>' + ''.join(f'<p>{esc(t)}</p>' for t in paras) + '</details></section>')
        nx = vorder[(vorder.index(k) + 1) % len(vorder)]
        upn = (f'<nav class="upn {sect[nx]["c"]}" aria-label="Up next"><p>Up Next</p><a href="/parity/videos/{SLUG[nx]}/">{thumb(nx)}<span><span class="k">{sect[nx]["unit"]} {number(nx)} of {len(sect[nx]["keys"])}, {B.VIDEOS[nx]["d"]}</span>'
               f'<b>{esc(CARD[nx][0])}</b><span class="l">{esc(dash.short(B, nx))}</span></span></a></nav>')
        m = B.re.match(r'(.+?\?|.+?(?=:)):?\s+(.+)$', P['h1'])
        h1 = f'{esc(m.group(1))}{"" if m.group(1).endswith("?") else "<span class=\"sr\">:</span>"} <span>{esc(m.group(2))}</span>' if m else esc(P['h1'])
        top = (f'<div class="trail"><a href="/parity/videos/#{sc["id"]}">{ic("arrow")}All Videos</a><span class="num">{sc["unit"]} {number(k)} of {len(sc["keys"])}</span></div>'
               f'<header class="wh"><h1>{h1}</h1><p class="wl">{esc(P["lead"])}</p></header>')
        acts = ('<p class="acts">' + (f'<a href="#moments">{ic("clock")}Key Moments</a>' if ms else f'<a href="#transcript">{ic("file")}Transcript</a>')
                + (f'<a href="/parity/team-room/#messages">{ic("users")}Copy The Messages</a>' if k == 'invite' else '')          # the Team Room (29 Dec 2026)
                + f'<a href="/parity/downloads/#dl-{SLUG[k]}">{ic("download")}Download</a></p>')
        sec = f'<p class="acts"><a href="/parity/{P["sec"][0]}">{ic("home")}Read more on the Parity page: {esc(P["sec"][1])}</a></p>'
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
        doc = (head(P.get('st', P['title']), P.get('sd', P['lead']), url, A['og_file'], P['h1'], pre, ogt=P['title'], ogd=P['lead'])
               .replace('</head>', vcss, 1).replace('<main id="main" class="wv">', f'<div class="sky" aria-hidden="true"><canvas></canvas></div>\n<main id="main" class="wv vb wp {sc["c"]}">', 1)
               + top + fig + acts + km + jdcard + upn + invite + tx + sec
               + '<section class="vs" aria-labelledby="h-more"><div class="vsh"><h2 id="h-more">More Parity Videos</h2></div>' + more(k) + '</section>'
               + foot + dash.dock(B, H, '/parity/videos/', sc['id']) + sheet
               + f'\n<script>window.MTGV={json.dumps(mtgv, separators=(",", ":"))};{B.SLOW_JS}</script>\n<script src="{a("/assets/tribe/mtg-player.js")}" defer></script>'
               + f'\n<script>(function(){{var d=document,w=window,h=d.documentElement,A=[].slice;{dash.NAV}spot()}})();{SEEK}{B.UD_JS}</script>\n<script>{sky}</script>\n<script src="{a("/assets/video-return.js")}" defer></script>' + tail(ld) + '\n</body>\n</html>\n')
        out[SLUG[k]] = doc
        x = lambda s: html.escape(s, quote=False)
        entries.append(f'<url><loc>{url}</loc><lastmod>{B.MODIFIED}</lastmod><image:image><image:loc>{B.SITE}{c1280}</image:loc><image:title>{x(P["h1"])}</image:title></image:image>'
                       + (f'<image:image><image:loc>{B.SITE}/parity/img/parity-arbitrage-founder-ceo-jd-osorio.jpg</image:loc><image:title>JD Osorio, founder and CEO of Parity Arbitrage</image:title></image:image>' if k == 'whynow' else '')
                       + f'<video:video><video:thumbnail_loc>{B.SITE}{c1280}</video:thumbnail_loc><video:title>{x(v["name"])}</video:title>'
                       f'<video:description>{x(v["desc"])}</video:description><video:content_loc>https://media.mtgtribe.com/parity/media/{v["file"]}</video:content_loc>'
                       + f'<video:duration>{v["sec"]}</video:duration><video:publication_date>{v.get("up", B.UPLOADED)}</video:publication_date><video:family_friendly>yes</video:family_friendly>'
                       + ''.join(f'<video:tag>{x(t)}</video:tag>' for t in v['tags']) + '</video:video></url>')

    # the video dashboard: its design, words and script are in dash.py (MTG, 23 Dec 2026)
    body, dock, dv, dash_js, dorder = dash.build(B, _sys.modules[__name__], H)
    cards_n = len(dorder)
    dcss = '<style>' + dash.squeeze(B, dash.BASE + dash.CSS) + '</style>\n</head>'
    hl = 'Parity Arbitrage Videos: Every Tutorial And Explainer In One Place'
    hst = 'Parity Arbitrage Videos: Every Tutorial And Explainer'
    hsd = (f'All {cards_n} Parity Arbitrage videos in one place: how it works, prediction markets explained, the 2FA, deposit and proof of payment '
           'tutorials, and the plan.')
    hd = ('The Parity Arbitrage video dashboard: ' + str(cards_n) + ' short videos. Understand Parity (how it works, what a prediction market is, why it is not crypto '
          'trading, the founder and CEO, how to start, when your deposit starts trading), then every step in my own voice (turn on 2FA, my real $1,000 deposit from Binance, your proof of payment), '
          'and the compensation plan for builders.')
    hub_ld = [{'@type': 'CollectionPage', '@id': HUB + '#webpage', 'url': HUB, 'name': hl, 'description': hd, 'inLanguage': 'en', 'isPartOf': {'@id': B.SITE + '/#website'},
               'about': {'@id': B.URL + '#parity'}, 'breadcrumb': {'@id': HUB + '#breadcrumb'}, 'dateModified': B.MODIFIED,
               'mainEntity': {'@type': 'ItemList', 'numberOfItems': cards_n, 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': HUB + SLUG[k] + '/', 'name': PAGES[k]['h1']}
                                                                                               for i, k in enumerate(dorder)]}},
              {'@type': 'BreadcrumbList', '@id': HUB + '#breadcrumb', 'itemListElement': [
                  {'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': B.SITE + '/'},
                  {'@type': 'ListItem', 'position': 2, 'name': 'Parity Arbitrage', 'item': B.URL},
                  {'@type': 'ListItem', 'position': 3, 'name': 'Parity Arbitrage Videos', 'item': HUB}]},
              {'@type': 'WebSite', '@id': B.SITE + '/#website', 'url': B.SITE + '/', 'name': 'MTG TRIBE'}, tribe, parity]
    # the video pages' head, with the app's bottom bar and the living sky of the main page
    out[''] = (head(hst, hsd, HUB, ART['hub']['og_file'], 'The Parity Arbitrage video dashboard: every tutorial and explainer', ogt=hl, ogd=hd)
               .replace('</head>', dcss, 1).replace('<main id="main" class="wv">', '<div class="sky" aria-hidden="true"><canvas></canvas></div>\n<main id="main" class="wv vb mtgp">', 1)
               + body + foot + dock + sheet
               + f'\n<script>window.MTGV={json.dumps(dv, separators=(",", ":"))};{B.SLOW_JS}</script>\n<script src="{a("/assets/tribe/mtg-player.js")}" defer></script>'
               + f'\n<script>{dash_js}{B.UD_JS}</script>\n<script>{sky}</script>\n<script src="{a("/assets/video-return.js")}" defer></script>' + tail(hub_ld) + '\n</body>\n</html>\n')
    x = lambda s: html.escape(s, quote=False)
    entries.insert(0, f'<url><loc>{HUB}</loc><lastmod>{B.MODIFIED}</lastmod><image:image><image:loc>{B.SITE}/parity/img/{ART["hub"]["og_file"]}</image:loc>'
                      f'<image:title>Parity Arbitrage videos</image:title></image:image></url>')
    for slug, doc in out.items():
        bad = [c for c in ('\u2014', '\u2013') if c in doc]
        if bad: raise SystemExit('em or en dash on the video page ' + slug)
        d = os.path.join(B.REPO, 'parity', 'videos', slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(doc)
    return entries
