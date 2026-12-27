"""What the lady's voice says on each page of the Neural Bet guide (MTG, 27 Dec 2026: "create a nice smooth voice ... narrate what is happening here ... I don't want any text to be left out").
Every line is (what is spoken, what the subtitle shows, the pause after it in seconds). The words are the page's own words from neuralbet/_build/topics.py: when a fact changes there, change
it here and record again. A subtitle line is one breath: two short lines on a phone. Lines up to a pause of LONG or more are spoken in one go, so they flow like speech.
Never write a spoken word in capitals: the first recording said "Y, E, S" for YES (MTG: "it must read all the words properly"). Every spoken word is in SAY, so nothing is ever guessed or spelled out."""
LONG = .7
# how each word is said, in the sounds the voice was trained on (Kokoro's own dictionary, misaki us_gold, checked word by word). record.py stops at a word that is not here
SAY = dict(w.split('=') for w in """amount=əmˈWnt an=ɐn and=ænd answer=ˈænsəɹ are=ɑɹ as=æz be=bi bet=bˈɛt bet's=bˈɛts between=bətwˈin bitcoin=bˈɪtkˌYn both=bˈOθ buys=bˈIz can=kæn cents=sˈɛnts company=kˈʌmpəni covers=kˈʌvəɹz
digital=dˈɪʤəTᵊl dollar=dˈɑləɹ dollars=dˈɑləɹz don't=dˈOnt eight=ˈAt every=ˈɛvəɹi example=ɪɡzˈæmpəl exchanges=ɪksʧˈAnʤᵻz exchanges'=ɪksʧˈAnʤᵻz explains=ɪksplˈAnz falls=fˈɔlz fees=fˈiz fifteen=fˌɪftˈin first=fˈɜɹst
for=fɔɹ forty=fˈɔɹTi from=fɹʌm gain=ɡˈAn gap=ɡˈæp give=ɡˈɪv guide=ɡˈId half=hˈæf here's=hˈɪɹz higher=hˈIəɹ how=hˌW hundred=hˈʌndɹəd if=ɪf in=ɪn independent=ˌɪndəpˈɛndənt inside=ɪnsˈId is=ɪz it=ɪt it's=ɪts its=ɪts
kalshi=kˈælʃi leave=lˈiv left=lˈɛft lend=lˈɛnd less=lˈɛs let's=lˈɛts loan=lˈOn minutes=mˈɪnəts money=mˈʌni neural=nˈʊɹᵊl next=nˈɛkst nine=nˈIn ninety=nˈInTi no=nˈO not=nˌɑt now=nˈW of=ʌv on=ˌɔn one=wˈʌn own=ˈOn paid=pˈAd
pays=pˈAz plus=plˈʌs polymarket=pˈɑlimˌɑɹkət prices=pɹˈIsᵻz question=kwˈɛsʧᵊn rises=ɹˈIzᵻz robot=ɹˈObˌɑt same=sˈAm second=sˈɛkənd see=sˈi service=sˈɜɹvəs seven=sˈɛvən share=ʃˈɛɹ so=sˌO start=stˈɑɹt team=tˈim
telegram=tˈɛləɡɹˌæm than=ðən there=ðɛɹ this=ðɪs three=θɹˈi ticket=tˈɪkət together=təɡˈɛðəɹ trade=tɹˈAd two=tˈu website=wˈɛbsˌIt what=wˌʌt when=wˌɛn will=wɪl with=wɪð works=wˈɜɹks yes=jˈɛs you=ju yours=jˈɔɹz zero=zˈɪɹO""".split())
LINES = {
 'what': [
    ('What is Neural Bet?', 'What is Neural Bet?', .45),
    ('It\'s a service inside Telegram.', 'It’s a service inside Telegram.', .55),
    ('As its team explains it, a robot buys “yes”, and “no”, on one question,', 'As its team explains it, a robot buys YES and NO on one question,', .12),
    ('for less than one dollar together.', 'for less than $1.00 together.', .6),
    ('You lend the money, and half of every gain is yours.', 'You lend the money, and half of every gain is yours.', .8),
    ('Here\'s an example. Will Bitcoin be higher in fifteen minutes?', 'Here’s an example: Will Bitcoin be higher in 15 minutes?', .75),
    ('First: “yes”, on Polymarket.', 'First: YES on Polymarket.', .35),
    ('A “yes” ticket, for forty-eight cents.', 'A YES ticket for 48¢.', .35),
    ('It pays one dollar if Bitcoin rises,', 'It pays $1.00 if Bitcoin rises,', .3),
    ('and zero if it falls.', 'and $0 if it falls.', .75),
    ('Second: “no”, on Kalshi.', 'Second: NO on Kalshi.', .35),
    ('A “no” ticket, for forty-nine cents, on the same question.', 'A NO ticket for 49¢, on the same question.', .4),
    ('It pays one dollar if Bitcoin falls.', 'It pays $1.00 if Bitcoin falls.', .8),
    ('Now, the gap.', 'Now, the gap.', .4),
    ('Forty-eight cents, plus forty-nine cents, is ninety-seven cents.', '48¢ + 49¢ = 97¢.', .5),
    ('When both exchanges give the same answer, one of the two pays one dollar.', 'When both exchanges give the same answer, one of the two pays $1.00.', .55),
    ('The three cents in between covers the exchanges\' fees first,', 'The 3¢ in between covers the exchanges’ fees first,', .25),
    ('and what is left is the gain.', 'and what is left is the gain.', .8),
    ('You lend, you share.', 'You lend, you share.', .4),
    ('You don\'t trade.', 'You don’t trade.', .35),
    ('You lend digital dollars to its company, from one hundred dollars,', 'You lend digital dollars to its company, from $100,', .2),
    ('and half of every gain is yours.', 'and half of every gain is yours.', .7),
    ('It is a loan, so start with an amount you can leave there.', 'It is a loan, so start with an amount you can leave there.', .8),
    ('This is an independent guide, not Neural Bet\'s website.', 'This is an independent guide, not Neural Bet’s website.', .4),
    ('The prices are the example from its own guide.', 'The prices are the example from its own guide.', .7),
    ('Next, let\'s see how it works.', 'Next, let’s see how it works.', 1.2)],
}

# how a number on the screen is said: it tells the subtitles how long each word lasts
SAID = {'48¢': 'forty-eight cents', '49¢': 'forty-nine cents', '97¢': 'ninety-seven cents', '3¢': 'three cents', '$1.00': 'one dollar', '$0': 'zero', '$100': 'one hundred dollars', '15': 'fifteen', '+': 'plus', '=': 'is'}
# spoken after the narration, when a visitor taps one of the picture's own buttons
EXTRA = {'what': {
    'y': [('If Bitcoin rises, “yes” pays one dollar, and “no” pays zero.', 'If Bitcoin rises, YES pays $1.00, and NO pays $0.', .35), ('Together, you paid ninety-seven cents.', 'Together, you paid 97¢.', .5)],
    'n': [('If Bitcoin falls, “no” pays one dollar, and “yes” pays zero.', 'If Bitcoin falls, NO pays $1.00, and YES pays $0.', .35), ('Together, you paid ninety-seven cents.', 'Together, you paid 97¢.', .5)]}}
