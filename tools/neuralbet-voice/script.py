"""What the lady's voice says on each page of the Neural Bet guide (MTG, 27 Dec 2026: "create a nice smooth voice ... narrate what is happening here ... I don't want any text to be left out").
Every line is (what is spoken, what the subtitle shows, the pause after it in seconds). The words are the page's own words from neuralbet/_build/topics.py: when a fact changes there, change
it here and record again. `[word](/sounds/)` is how a name is said. A subtitle line is one breath: two short lines on a phone."""
KAL, POLY = '[Kalshi](/kˈælʃiː/)', '[Polymarket](/pˈɑːlimˌɑːɹkɪt/)'          # said KAL-shee and POLL-ee-market
LINES = {
 'what': [
    ('What is Neural Bet?', 'What is Neural Bet?', .45),
    ('It\'s a service inside Telegram.', 'It’s a service inside Telegram.', .55),
    ('As its team explains it, a robot buys YES, and NO, on one question,', 'As its team explains it, a robot buys YES and NO on one question,', .12),
    ('for less than one dollar together.', 'for less than $1.00 together.', .6),
    ('You lend the money, and half of every gain is yours.', 'You lend the money, and half of every gain is yours.', .8),
    ('Here\'s an example. Will Bitcoin be higher in fifteen minutes?', 'Here’s an example: Will Bitcoin be higher in 15 minutes?', .75),
    (f'First: YES, on {POLY}.', 'First: YES on Polymarket.', .35),
    ('A YES ticket, for forty-eight cents.', 'A YES ticket for 48¢.', .35),
    ('It pays one dollar if Bitcoin rises,', 'It pays $1.00 if Bitcoin rises,', .3),
    ('and zero if it falls.', 'and $0 if it falls.', .75),
    (f'Second: NO, on {KAL}.', 'Second: NO on Kalshi.', .35),
    ('A NO ticket for forty-nine cents, on the same question.', 'A NO ticket for 49¢, on the same question.', .4),
    ('It pays one dollar if Bitcoin falls.', 'It pays $1.00 if Bitcoin falls.', .8),
    ('Now, the gap.', 'Now, the gap.', .4),
    ('Forty-eight cents, plus forty-nine cents, is ninety-seven cents.', '48¢ + 49¢ = 97¢.', .5),
    ('When both exchanges give the same answer, one of the two pays one dollar.', 'When both exchanges give the same answer, one of the two pays $1.00.', .55),
    ('The three cents in between covers the exchanges\' fees first,', 'The 3¢ in between covers the exchanges’ fees first,', .25),
    ('and what is left, is the gain.', 'and what is left is the gain.', .8),
    ('You lend, you share.', 'You lend, you share.', .4),
    ('You don\'t trade.', 'You don’t trade.', .35),
    ('You lend digital dollars to its company, from one hundred dollars,', 'You lend digital dollars to its company, from $100,', .2),
    ('and half of every gain is yours.', 'and half of every gain is yours.', .5),
    ('It is a loan, so start with an amount you can leave there.', 'It is a loan, so start with an amount you can leave there.', .8),
    ('This is an independent guide, not Neural Bet\'s website.', 'This is an independent guide, not Neural Bet’s website.', .4),
    ('The prices are the example from its own guide.', 'The prices are the example from its own guide.', .7),
    ('Next, let\'s see how it works.', 'Next, let’s see how it works.', 1.2)],
}

# how a number on the screen is said: it tells the subtitles how long each word lasts
SAID = {'48¢': 'forty-eight cents', '49¢': 'forty-nine cents', '97¢': 'ninety-seven cents', '3¢': 'three cents', '$1.00': 'one dollar', '$0': 'zero', '$100': 'one hundred dollars', '15': 'fifteen', '+': 'plus', '=': 'is'}
# spoken after the narration, when a visitor taps one of the picture's own buttons
EXTRA = {'what': {
    'y': [('If Bitcoin rises, YES pays one dollar, and NO pays zero.', 'If Bitcoin rises, YES pays $1.00, and NO pays $0.', .35), ('Together, you paid ninety-seven cents.', 'Together, you paid 97¢.', .5)],
    'n': [('If Bitcoin falls, NO pays one dollar, and YES pays zero.', 'If Bitcoin falls, NO pays $1.00, and YES pays $0.', .35), ('Together, you paid ninety-seven cents.', 'Together, you paid 97¢.', .5)]}}
