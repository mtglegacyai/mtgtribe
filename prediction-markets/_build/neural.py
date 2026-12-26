"""What Is Neural Bet? (MTG, 26 Dec 2026: 'Add the "What Is Neural Bet?" facts page'). Everything here comes from Neural Bet's own guide, terms (v7), risk
disclosure and website, in our own words, each with its place. Rules: no referral link, no logo or pictures of theirs, no founder named, no accusation, no
income talk; what is unproven is called unproven. `NB` holds the numbers: when Neural Bet changes its documents, change them here and the date."""
NB = dict(up=285, days=289, fall='0.28%', min='$3,000', terms='version 7, 23 December 2026')
GUIDE, SITE = 'https://guide.neural-bet.com/en', 'https://www.neural-bet.com/'
DOC = 'https://www.neural-bet.com/legal/documents/'
SRC = {'ng': (GUIDE, 'Neural Bet\u2019s guide'), 'nw': (SITE, 'Neural Bet\u2019s website: published results'), 'nl': ('https://www.neural-bet.com/legal/en/', 'Neural Bet\u2019s legal page: terms of service (version 7) and risk disclosure')}

ROAD = [('You fill your wallet', 'You send USDC or USDT (digital dollars, worth about $1 each) to a Neural Wallet inside Telegram. At this point only you hold the key.'),
        ('You lend it', 'The money moves through a lending protocol called ULENDY. With Automatic Deposit on, this happens without asking you again.'),
        ('The company borrows it', 'Neural Yield LLC, the company that runs Neural Bet, uses it to buy YES and NO tickets on Polymarket and Kalshi.'),
        ('You ask for it back', 'A withdrawal is a request. The terms of your loan say when it is paid.')]
TERMS = [('Smallest start', NB['min'], 'guide, chapter 8'), ('The loan', 'Unsecured. If the company doesn\u2019t repay, nothing is set aside to pay you back.', 'terms, article 4'), ('What you can lose', 'All of the money you lend. If the loan\u2019s terms allow it, a loss the company declares also lowers your balance.', 'terms, article 4'),
         ('Licence', 'Neither company behind it is a licensed financial institution.', 'terms, article 1'), ('Safety net', 'No deposit guarantee and no investor compensation scheme.', 'risk disclosure, point 9'),
         ('Automatic Deposit', 'On from the start. Switching it off doesn\u2019t end loans already made.', 'terms, article 10'), ('Taking money out', 'From $5, with no exit fee. The loan\u2019s own terms set the timing.', 'terms, articles 7 and 11'),
         ('Paying by card', 'A 3% fee, an AI course is included, and no withdrawal for 30 days.', 'terms, article 11'), ('Who can use it', 'Adults of 18 and over who are not under US sanctions. You check your own country\u2019s law.', 'terms, article 3'),
         ('What changed', 'Personal loans replaced one shared pool, and Neural Yield LLC took over as the operator.', 'terms, article 16')]
ANSW = [('c', 'Not yet', 'The app lists each trade line by line. We found no public address for the wallet that does the trading, so we couldn\u2019t match them.'),
        ('c', 'None found', 'We found no audit in its guide, its terms or on its website.'),
        ('b', 'No', 'Its own terms say neither company is a licensed financial institution.'),
        ('b', 'Not once it is lent', 'In your wallet, yes. After you lend it, the company has it and owes it to you.'),
        ('c', 'Not tested', 'It says withdrawals start at $5 with no exit fee. We haven\u2019t tried one. A card payment locks withdrawals for 30 days.'),
        ('a', 'Yes, 4 of 289', 'It publishes them. So few make question 1 matter even more.'),
        ('c', 'Not shown', 'It says all gains come from trading, and introducers are paid from the company\u2019s share. We found nothing outside its own app that confirms it.'),
        ('a', 'Yes', 'The terms and the risk disclosure both say you can lose everything you lend.')]
MSG = '''Hi, I\u2019m looking into Neural Bet. Before I lend any money, could you please send me these?

\u2714\ufe0f The public Polymarket wallet address your engine trades from, so I can match its trades to your daily results

\u2714\ufe0f An independent audit of your Kalshi account, and of what you owe lenders against what you hold

\u2714\ufe0f The Market Terms of the loan to Neural Yield LLC, and the ULENDY contract address

Thank you.'''
HAVE = ['Open your Neural Wallet and look at Automatic Deposit. Switch it off if you don\u2019t want new money lent.', 'Back up your wallet key on paper, and share it with nobody, support included.', 'Read the Market Terms of your loan: when you can ask for the money, and when it is paid.', 'Ask for a withdrawal and check that it lands in a wallet you control.', 'Keep a record of every deposit: the date, the amount and the transaction hash.']
FAQ = ('Is Neural Bet legit?', 'We can\u2019t confirm it. Its documents name the company and are open about the risks. What is missing is proof from outside: the wallet it trades from, an audit and a licence. Your money goes in as an unsecured loan, so ask for that proof first.', 'nb')
FAQ0 = ('What is Neural Bet?', 'An automated service, used through Telegram, that says it buys YES on one prediction market and NO on another when the pair costs less than $1.00. You don\u2019t trade: you lend digital dollars to its company, Neural Yield LLC, and half of any gain is yours.', 'nb')

def body(S, CHECK, btn, alt, U, sources, fee, usd, asof, tick, W):
    # its own example: YES at 48 on Polymarket, NO at 49 on Kalshi, 300 pairs, bought at once
    kf, pf, N = fee(.07, .49) * 300, fee(.05, .48) * 300, 300
    paid = 291 + kf + pf; r = lambda l, a, b, c='': f'<tr{c}><td>{l}</td><td>{a}</td><td>{b}</td></tr>'
    assert usd(kf) == '$5.25' and usd(300 - 291 - kf) == '$3.75' and usd(300 - paid) == '$0.01', (kf, pf, paid)
    tiles = ''.join(f'<i{" class=x" if k >= NB["up"] else ""}></i>' for k in range(NB['days']))
    n = lambda c: sum(a[0] == c for a in ANSW)
    return f'''<p class="lead">Neural Bet is an automated service, used through Telegram. It says it buys YES on one prediction market and NO on another when the pair costs less than $1.00. You don\u2019t trade. You <b>lend</b> digital dollars to its company, Neural Yield LLC, and half of any gain is yours.</p>
<p>Is it legit? <a href="#legit">We can\u2019t confirm it yet</a>, and this page shows you why, from Neural Bet\u2019s own documents.</p>
<p class="own">This is an independent page. MTG has an affiliate account with Neural Bet. There is no referral link here.</p>
<section class="sec" id="money"><h2>Where Does Your Money Go?</h2><p>Automatic Deposit is the gate between your wallet and the company. Try it.</p>
<div class="stage nbs" id="nbs">{S.nb()}</div>
<fieldset class="pick" style="margin-top:16px"><legend>Automatic Deposit</legend><button type="button" class="opt" data-auto="on" aria-pressed="true">On, as it starts</button><button type="button" class="opt" data-auto="off" aria-pressed="false">Off</button></fieldset>
<div class="say" aria-live="polite" data-autosay>The gate is open. Money that reaches your wallet is lent to the company without asking you again.</div>
<ol class="road">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in ROAD)}</ol></section>
<section class="sec" id="split"><h2>Who Gets The Gain?</h2><p>Neural Bet\u2019s own example is a $10 gain after fees:</p>
<div class="pan" style="margin-top:14px"><div class="sp-bar" role="img" aria-label="Of a 10 dollar gain, 5 dollars goes to the person who lent the money, 3 dollars 50 to introducers and 1 dollar 50 to the company."><i style="width:50%" class="p1">$5.00</i><i style="width:35%" class="p2">$3.50</i><i style="width:15%" class="p3">$1.50</i></div>
<ul class="sp-k"><li><i class="sw p1"></i><span>You, the lender</span><b>50%</b></li><li><i class="sw p2"></i><span>People who bring in others</span><b>35%</b></li><li><i class="sw p3"></i><span>The company</span><b>15%</b></li></ul></div>
<p style="margin-top:16px">No gain, no charge. Introducers are paid only while they have money deposited themselves. This is how gains are shared: a loss can reach everything you lent.</p></section>
<section class="sec" id="example"><h2>Does Its Example Count Every Fee?</h2><p>Its guide buys 300 pairs: YES at 48\u00a2 on Polymarket and NO at 49\u00a2 on Kalshi. It shows one fee of $5.25, which matches Kalshi\u2019s. Polymarket charges one too when you buy at once.</p>
<table class="tb nbx"><thead><tr><th scope="col">300 pairs</th><th scope="col">Its guide</th><th scope="col">Both fees</th></tr></thead><tbody>{r('Tickets', '$291.00', '$291.00')}{r('Kalshi\u2019s fee', '$5.25', usd(kf))}{r('Polymarket\u2019s fee', 'Not shown', usd(pf))}{r('You pay', '$296.25', usd(paid))}{r('The winning side pays', '$300.00', '$300.00')}{r('Left before the split', '$3.75', usd(300 - paid), ' class="tot"')}</tbody></table>
<p style="margin-top:16px">With both fees in, one cent is left, before the split. Neural Bet says its engine counts the fees before every order and doesn\u2019t buy when nothing is left.</p>
<p style="margin:16px 0 0">{alt(U['sim'] + '#y=48&n=49&q=300&s=1', 'Try This Example In The Simulator')}</p></section>
<section class="sec" id="results"><h2>What Do Its Results Show?</h2><p>Its website said this on {asof}: {NB['up']} of {NB['days']} days ended up, and the deepest fall was {NB['fall']}.</p>
<div class="pan" style="margin-top:14px"><div class="days" role="img" aria-label="{NB['days']} squares, one for each day. {NB['up']} ended up and {NB['days'] - NB['up']} ended down.">{tiles}</div><div class="key dk"><span><i class="sw l"></i>Ended up: {NB['up']} days</span><span><i class="sw n"></i>Ended down: {NB['days'] - NB['up']} days</span></div></div>
<p style="margin-top:16px">These are its own figures, grouped here and not in date order. <a href="{U['risk']}">Stop 5</a> shows four ordinary ways a round can lose, so results this smooth need proof from outside. Polymarket\u2019s trades are public. One wallet address would let anyone match them.</p></section>
<section class="sec" id="terms"><h2>What Do Its Terms Say?</h2><p>In our words, from {NB['terms']}, and the documents beside it.</p><dl class="tms">{''.join(f'<div><dt>{a}</dt><dd>{b}<small>{c}</small></dd></div>' for a, b, c in TERMS)}</dl></section>
<section class="sec" id="eight"><h2>The 8 Questions, Answered</h2><p>The same 8 we ask of <a href="{U['check']}">any platform</a>. Two have a clear yes.</p>
<div class="meter" style="margin-top:18px" role="img" aria-label="{n('a')} answered yes, {n('b')} answered no, {n('c')} still open.">{'<i class="a"></i>' * n('a')}{'<i class="b"></i>' * n('b')}{'<i class="c"></i>' * n('c')}</div><div class="key dk" style="margin:0"><span><i class="sw" style="--c:var(--gold)"></i>Yes: {n('a')}</span><span><i class="sw n"></i>No: {n('b')}</span><span><i class="sw" style="--c:#7c8b81"></i>Still open: {n('c')}</span></div>
<ol class="a8">{''.join(f'<li><h3>{i+1}. {q[0]}</h3><b class="st {c}">{s}</b><p>{t}</p></li>' for i, (q, (c, s, t)) in enumerate(zip(CHECK, ANSW)))}</ol></section>
<section class="sec" id="legit"><h2>Is Neural Bet Legit?</h2><p><b>We can\u2019t confirm it.</b> Its documents name the company and are open about the risks. What is missing is proof from outside: the wallet it trades from, an audit and a licence.</p><p>A web search on {asof} showed no regulator\u2019s warning about it. That is not approval, and we couldn\u2019t search the regulators\u2019 own lists, so check yours. Until the proof is there, this guide has no sign-up link to it.</p>
<h3 style="margin-top:26px">Three things that would settle it</h3><p>Send this to its official support, @neuralbetsupport on Telegram:</p><div class="msg" id="nbmsg">{MSG}</div><button type="button" class="alt" data-copy="nbmsg"><span>Copy The Message</span></button></section>
<section class="sec" id="have"><h2>Already Have Money There?</h2><ol class="hv">{''.join(f'<li>{x}</li>' for x in HAVE)}</ol></section>
{sources(('ng', 'nl', 'nw', 'pf', 'k22'), 'Neural Bet can change its terms at any time, so read its own page before you decide.')}
<section class="next"><p>Looking at a different bot or platform?</p>{btn(U['check'], 'Ask It The 8 Questions')}<div>{alt(U['guide'], 'All 6 Stops')}<button type="button" class="alt" data-share><span>Share This Guide</span></button></div></section>'''
