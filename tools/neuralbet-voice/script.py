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
telegram=tˈɛləɡɹˌæm than=ðən there=ðɛɹ this=ðɪs three=θɹˈi ticket=tˈɪkət together=təɡˈɛðəɹ trade=tɹˈAd two=tˈu website=wˈɛbsˌIt what=wˌʌt when=wˌɛn will=wɪl with=wɪð works=wˈɜɹks yes=jˈɛs you=ju yours=jˈɔɹz zero=zˈɪɹO
pay=pˈA that's=ðˈæts page=pˈAʤ you'll=jul thank=θˈæŋk watching=wˈɑʧɪŋ meet=mˈit people=pˈipᵊl behind=bəhˈInd comes=kˈʌmz back=bˈæk step=stˈɛp whole=hˈOl
adds=ˈædz appears=əpˈɪɹz describes=dəskɹˈIbz differs=dˈɪfəɹz hours=ˈWəɹz orders=ˈɔɹdəɹz others=ˈʌðəɹz rules=ɹˈulz runs=ɹˈʌnz sides=sˈIdz starts=stˈɑɹts steps=stˈɛps waits=wˈAts again=əɡˈɛn all=ˈɔl alone=əlˈOn app=ˈæp at=æt back=bˈæk because=bəkˈʌz below=bəlˈO bought=bˈɔt built=bˈɪlt buy=bˈI by=bI check=ʧˈɛk compute=kəmpjˈut could=kʊd day=dˈA deadline=dˈɛdlˌIn does=dˈʌz eighty=ˈATi engine=ˈɛnʤən fifty=fˈɪfti five=fˈIv four=fˈɔɹ go=ɡˌO gone=ɡˈɔn has=hæz isn't=ˈɪzᵊnt just=ʤˈʌst line=lˈIn list=lˈɪst loop=lˈup loss=lˈɔs match=mˈæʧ method=mˈɛθəd must=mˈʌst once=wˈʌns ourselves=Wɹsˈɛlvz out=ˈWt pair=pˈɛɹ percent=pəɹsˈɛnt quarter=kwˈɔɹTəɹ reach=ɹˈiʧ reads=ɹˈidz report=ɹəpˈɔɹt say=sˈA says=sˈɛz six=sˈɪks skipped=skˈɪpt small=smˈɔl sold=sˈOld sometimes=sˈʌmtˌImz that=ðæt them=ðˌɛm too=tˈu up=ˌʌp used=jˈuzd watch=wˈɑʧ we=wi who=hˌu work=wˈɜɹk your=jʊɹ
advisory=ədvˈIzəɹi apps=ˈæps asks=ˈæsks backgrounds=bˈækɡɹˌWndz bitpanda=bˈɪtpˌændə borrows=bˈɑɹOz build=bˈɪld caporgno=kəpˈɔɹnjO co=kˈO companies=kˈʌmpəniz crypto=kɹˈɪptˌO either=ˈiðəɹ everyday=ˈɛvɹidˌA expert=ˈɛkspˌɜɹt founders=fˈWndəɹz fund=fˈʌnd kiln=kˈɪln knows=nˈOz lavarague=lˌævəɹˈɑɡ lists=lˈɪsts lucas=lˈukəs manager=mˈænɪʤəɹ markets=mˈɑɹkəts million=mˈɪljᵊn mobula=mˈɑbjələ other=ˈʌðəɹ oversees=ˌOvəɹsˈiz photos=fˈOtOz pierre=piˈɛɹ prediction=pɹidˈɪkʃən presented=pɹəzˈɛntᵻd presents=pɹəzˈɛnts product=pɹˈɑdˌʌkt publishes=pˈʌblɪʃᵻz puts=pˈʊts real=ɹˈiᵊl sheridan=ʃˈɛɹədᵊn side=sˈId software=sˈɔftwˌɛɹ solutions=səlˈuʃənz stand=stˈænd states=stˈAts the=ðə then=ðˈɛn trading=tɹˈAdɪŋ trust=tɹˈʌst united=junˈITəd use=jˈuz wallet=wˈɑlət wyoming=wIˈOmɪŋ years=jˈɪɹz yield=jˈild
account=əkˈWnt address=ədɹˈɛs alike=əlˈIk along=əlˈɔŋ amounts=əmˈWnts arrives=əɹˈIvz auto=ˈɔTO chat=ʧˈæt code=kˈOd copy=kˈɑpi dashboard=dˈæʃbˌɔɹd data=dˈATə deposit=dəpˈɑzət download=dˈWnlˌOd each=ˈiʧ exchange=ɪksʧˈAnʤ fills=fˈɪlz follow=fˈɑlO forecast=fˈɔɹkˌæst gains=ɡˈAnz green=ɡɹˈin grey=ɡɹˈA home=hˈOm keeps=kˈips know=nˈO lent=lˈɛnt login=lˈɔɡˌɪn losses=lˈɔsᵻz new=nˈu nothing=nˈʌθɪŋ only=ˈOnli open=ˈOpᵊn opens=ˈOpᵊnz password=pˈæswˌɜɹd phone=fˈOn protect=pɹətˈɛkt queue=kjˈu receive=ɹəsˈiv result=ɹəzˈʌlt sample=sˈæmpᵊl screen=skɹˈin send=sˈɛnd shows=ʃˈOz sofa=sˈOfə switch=swˈɪʧ tap=tˈæp turn=tˈɜɹn verification=vˌɛɹəfəkˈAʃən way=wˈA while=wˌIl
added=ˈædᵻd gained=ɡˈAnd becomes=bəkˈʌmz bigger=bˈɪɡəɹ climbs=klˈImz count=kˈWnt counts=kˈWnts curve=kˈɜɹv dips=dˈɪps down=dˌWn draw=dɹˈɔ drawn=dɹˈɔn end=ˈɛnd far=fˈɑɹ goes=ɡˈOz itself=ɪtsˈɛlf lines=lˈInz live=lˈIv losing=lˈuzɪŋ lost=lˈɔst many=mˈɛni minus=mˈInəs month=mˈʌnθ more=mˈɔɹ most=mˈOst moves=mˈuvz number=nˈʌmbəɹ or=ɔɹ round=ɹˈWnd rounds=ɹˈWndz scale=skˈAl sign=sˈIn stays=stˈAz tells=tˈɛlz they=ðA time=tˈIm trades=tɹˈAdz us=ˌʌs week=wˈik where=wˌɛɹ""".split())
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
    ('And that\'s Neural Bet.', 'And that’s Neural Bet.', .5),
    ('On the next page, you\'ll see how it works, step by step.', 'On the next page, you’ll see how it works, step by step.', .75),
    ('Thank you for watching.', 'Thank you for watching.', 2.2)],
 'how': [
    ('How does Neural Bet work?', 'How does Neural Bet work?', .5),
    ('It\'s one loop that runs all day:', 'It’s one loop that runs all day:', .2),
    ('five steps, from two prices, to one line in your list.', 'five steps, from two prices to one line in your list.', 1.15),
    ('One: watch.', 'One: Watch.', .5),
    ('The engine reads the prices on both exchanges, question by question.', 'The engine reads the prices on both exchanges, question by question.', 1.15),
    ('Two: match.', 'Two: Match.', .4),
    ('The same question, the same deadline, and the same rules, on both sides.', 'The same question, the same deadline and the same rules on both sides.', .45),
    ('If one of them differs, it isn\'t a pair.', 'If one of them differs, it isn’t a pair.', 1.15),
    ('Three: compute.', 'Three: Compute.', .4),
    ('It adds up both prices, and the fees.', 'It adds up both prices and the fees.', .4),
    ('The gap must reach three percent, says its guide.', 'The gap must reach 3%, says its guide.', .5),
    ('Too small? It waits for the next one.', 'Too small? It waits for the next one.', 1.15),
    ('Four: buy both.', 'Four: Buy Both.', .4),
    ('Both orders go out together,', 'Both orders go out together,', .15),
    ('so that no ticket is left alone.', 'so that no ticket is left alone.', 1.15),
    ('Five: report.', 'Five: Report.', .4),
    ('The trade appears in your app, line by line.', 'The trade appears in your app, line by line.', 1.15),
    ('And the loop starts again.', 'And the loop starts again.', 1.2),
    ('This is how Neural Bet describes its own method.', 'This is how Neural Bet describes its own method.', .4),
    ('See what we could check ourselves, just below.', 'See what we could check ourselves, just below.', 1.15),
    ('So, that\'s the whole loop:', 'So, that’s the whole loop:', .2),
    ('watch, match, compute, buy both, and report.', 'watch, match, compute, buy both and report.', .85),
    ('On the next page, you\'ll meet the two people behind it.', 'On the next page, you’ll meet the two people behind it.', .75),
    ('Thank you for watching.', 'Thank you for watching.', 2.2)],
 'team': [
    ('Who is behind Neural Bet?', 'Who is behind Neural Bet?', .5),
    ('Two co-founders:', 'Two co-founders:', .3),
    ('one from the product side of crypto,', 'one from the product side of crypto,', .2),
    ('and one from the markets side.', 'and one from the markets side.', 1.0),
    ('Meet Pierre Lavarague: the product side.', 'Meet Pierre Lavarague: the product side.', .6),
    ('The team lists three years at Trust Wallet,', 'The team lists three years at Trust Wallet,', .15),
    ('then Bitpanda,', 'then Bitpanda,', .2),
    ('and advisory work for Kiln, and Mobula.', 'and advisory work for Kiln and Mobula.', 1.1),
    ('And meet Lucas Caporgno: the markets side.', 'And meet Lucas Caporgno: the markets side.', .6),
    ('The team presents Lucas as a fund manager, who oversees ninety million dollars,', 'The team presents Lucas as a fund manager who oversees $90 million,', .2),
    ('and an expert in prediction markets.', 'and an expert in prediction markets.', 1.1),
    ('Now, together.', 'Now, together.', .75),
    ('One knows how to build a crypto app that people use every day.', 'One knows how to build a crypto app that people use every day.', .5),
    ('The other knows what trading on real markets asks for.', 'The other knows what trading on real markets asks for.', .4),
    ('That is how its guide puts it.', 'That is how its guide puts it.', .75),
    ('The photos and backgrounds are as presented by the team, in its own guide.', 'The photos and backgrounds are as presented by the team, in its own guide.', 1.0),
    ('So, that\'s who is behind Neural Bet:', 'So, that’s who is behind Neural Bet:', .2),
    ('one for the product, and one for the markets.', 'one for the product, and one for the markets.', .85),
    ('On the next page, you\'ll step inside the app.', 'On the next page, you’ll step inside the app.', .75),
    ('Thank you for watching.', 'Thank you for watching.', 2.2)],
 'app': [
    ('How does the app work?', 'How does the app work?', .5),
    ('It opens inside Telegram:', 'It opens inside Telegram:', .2),
    ('nothing to download, no new password.', 'nothing to download, no new password.', .55),
    ('You open it, you fund it, you follow it.', 'You open it, you fund it, you follow it.', 1.1),
    ('One: you open it.', 'One: You Open It.', .45),
    ('On the way home, in a queue, on the sofa.', 'On the way home, in a queue, on the sofa.', .5),
    ('Tap Open Dashboard in the Telegram chat,', 'Tap Open Dashboard in the Telegram chat,', .15),
    ('and the app fills your screen.', 'and the app fills your screen.', 1.1),
    ('Two: you fund it.', 'Two: You Fund It.', .45),
    ('Tap Receive, copy your address,', 'Tap Receive, copy your address,', .15),
    ('and send digital dollars from your exchange.', 'and send digital dollars from your exchange.', .75),
    ('While the Auto-deposit switch is green, what arrives is lent at once.', 'While the Auto-deposit switch is green, what arrives is lent at once.', 1.0),
    ('Tap it to grey, and it waits for you.', 'Tap it to grey, and it waits for you.', 1.1),
    ('Three: you follow it.', 'Three: You Follow It.', .45),
    ('Every trade is a line with its result,', 'Every trade is a line with its result,', .15),
    ('gains, and small losses alike,', 'gains and small losses alike,', .2),
    ('so you can follow along, day by day.', 'so you can follow along, day by day.', .8),
    ('The amounts are sample data, not a forecast.', 'The amounts are sample data, not a forecast.', 1.0),
    ('So, that\'s the app:', 'So, that’s the app:', .2),
    ('you open it, you fund it, and you follow it.', 'you open it, you fund it, and you follow it.', .85),
    ('On the next page, you\'ll see what it shows you each day.', 'On the next page, you’ll see what it shows you each day.', .75),
    ('Thank you for watching.', 'Thank you for watching.', 2.2)],
 'track': [
    ('What will you see each day?', 'What will you see each day?', .55),
    ('Every trade becomes a line,', 'Every trade becomes a line,', .3),
    ('and the app adds the lines up, by day, week, and month.', 'and the app adds the lines up by day, week and month.', 1.1),
    ('One: the curve.', 'One: The Curve.', .45),
    ('Your gains, so far.', 'Your gains so far.', .7),
    ('It climbs when trades gain, and dips when they don\'t.', 'It climbs when trades gain, and dips when they don’t.', 1.1),
    ('Two: each line.', 'Two: Each Line.', .45),
    ('One trade: the question, the time, and the result in dollars.', 'One trade: the question, the time, and the result in dollars.', .75),
    ('A loss stays in the list, with its minus sign.', 'A loss stays in the list, with its minus sign.', 1.1),
    ('Three: the count.', 'Three: The Count.', .45),
    ('How many trades, how many gained, how many lost.', 'How many trades, how many gained, how many lost.', .75),
    ('It counts trades, not dollars.', 'It counts trades, not dollars.', 1.1),
    ('Four: the scale.', 'Four: The Scale.', .45),
    ('On one hundred dollars lent, one trade moves cents, up or down.', 'On $100 lent, one trade moves cents, up or down.', .75),
    ('A day is all of them, added together.', 'A day is all of them added together.', 1.1),
    ('This is a sample day, drawn by us, not a forecast.', 'This is a sample day, drawn by us, not a forecast.', .75),
    ('In the app, the list comes from Neural Bet itself, and it isn\'t live.', 'In the app, the list comes from Neural Bet itself, and it isn’t live.', 1.0),
    ('So, that\'s your day:', 'So, that’s your day:', .2),
    ('every trade is a line, and together they draw the curve.', 'every trade is a line, and together they draw the curve.', .85),
    ('On the next page, you\'ll see where your money goes.', 'On the next page, you’ll see where your money goes.', .75),
    ('Thank you for watching.', 'Thank you for watching.', 2.2)],
}

# how a number on the screen is said: it tells the subtitles how long each word lasts
SAID = {'48¢': 'forty-eight cents', '49¢': 'forty-nine cents', '97¢': 'ninety-seven cents', '3¢': 'three cents', '$1.00': 'one dollar', '$0': 'zero', '$100': 'one hundred dollars', '15': 'fifteen', '+': 'plus', '=': 'is', '3%': 'three percent', '96': 'ninety-six', '50': 'fifty', '80': 'eighty', '$90': 'ninety', 'US': 'united states'}
# spoken after the narration, when a visitor taps one of the picture's own buttons
EXTRA = {'what': {
    'y': [('If Bitcoin rises, “yes” pays one dollar, and “no” pays zero.', 'If Bitcoin rises, YES pays $1.00, and NO pays $0.', .35), ('Together, you paid ninety-seven cents.', 'Together, you paid 97¢.', .75),
          ('One dollar comes back. The three cents pay the fees first,', '$1.00 comes back. The 3¢ pay the fees first,', .15), ('and what is left is the gain.', 'and what is left is the gain.', 1.6)],
    'n': [('If Bitcoin falls, “no” pays one dollar, and “yes” pays zero.', 'If Bitcoin falls, NO pays $1.00, and YES pays $0.', .35), ('Together, you paid ninety-seven cents.', 'Together, you paid 97¢.', .75),
          ('One dollar comes back. The three cents pay the fees first,', '$1.00 comes back. The 3¢ pay the fees first,', .15), ('and what is left is the gain.', 'and what is left is the gain.', 1.6)]},
 'how': {
    'one': [('Say “yes” is bought, and “no” is gone.', 'Say YES is bought, and NO is gone.', .35), ('Neural Bet says the ticket left alone is sold back at once, sometimes at a small loss.', 'Neural Bet says the ticket left alone is sold back at once, sometimes at a small loss.', 1.6)],
    'day': [('A day has ninety-six quarter hours.', 'A day has 96 quarter hours.', .35), ('Its guide says fifty to eighty of them are used.', 'Its guide says 50 to 80 of them are used.', .35), ('The others are skipped, because the gap is too small.', 'The others are skipped, because the gap is too small.', 1.6)]},
 'team': {
    'co': [('Two companies stand behind the app.', 'Two companies stand behind the app.', .4), ('Neural Yield runs it, and borrows the money.', 'Neural Yield runs it, and borrows the money.', .4),
          ('Neural Software Solutions publishes the wallet.', 'Neural Software Solutions publishes the wallet.', .5), ('Both are in Sheridan, Wyoming, in the United States.', 'Both are in Sheridan, Wyoming, in the US.', 1.6)]},
 'app': {
    'log': [('Your Telegram account is the login.', 'Your Telegram account is the login.', .45), ('So protect it: turn on two-step verification in Telegram.', 'So protect it: turn on two-step verification in Telegram.', .5),
          ('On a new phone, Telegram then asks for your code,', 'On a new phone, Telegram then asks for your code,', .15), ('and for a password only you know.', 'and for a password only you know.', .5), ('That keeps your app yours.', 'That keeps your app yours.', 1.6)]},
 'track': {
    'pct': [('That number counts trades, not dollars.', 'That number counts trades, not dollars.', .45), ('Most rounds end with a small gain,', 'Most rounds end with a small gain,', .25), ('and one losing round can be bigger than one gain.', 'and one losing round can be bigger than one gain.', .6),
          ('So the result in dollars tells you more.', 'So the result in dollars tells you more.', 1.6)]}}
