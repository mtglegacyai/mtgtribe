"""ClickBaitPays short 2: "The Same 50 People" (MTG, 9 Dec 2026: "Start short 2"; episode 1 approved: "keep this momentum and just
build on it"). One topic: fresh eyes. Posting your link to the same circle every day is a traffic problem, not a marketing problem;
the shop on a quiet street versus the busy street; ClickBaitPays as the busy street (campaigns and Login Ads, 24/7). Then the series
parts every episode carries (MTG's streams and the categories, the income stream inside, the honest line, the tease, the copy, the
quote, the address twice). Spoken spellings: "Prenet", "Move Mint", "Jet Up", "stock-fell", "clickbait pays us dot com"."""
PARAS = [
    ('hook', "Posting your link to the same 50 people every day? Your friends and family have already seen it. That's not a marketing problem. It's a traffic problem."),
    ('circle', "Your status reaches the same circle. Same people, same views, same maybe later. To grow, you need fresh eyes: new people who have never seen your offer."),
    ('shop', "Think of the best shop in town, on a quiet street. The same three neighbours walk past every day. Move it to a busy street, and new people walk in."),
    ('who', "And it doesn't matter what you promote. Bellver Cards, Prenet, Move Mint, Bitcoin Wealth, Jet Up, Aureus Alliance. Network marketing, MLM and affiliate programs, digital products, stock-fell programs, smart contract platforms, even your own business. If it has a link, it needs fresh eyes."),
    ('engine', "That's what ClickBaitPays gives you: a busy street. Real people open your ad, every single day. And login ads put it in front of members the moment they log in. Your campaign keeps working twenty-four seven, even while you sleep."),
    ('streams', "And ClickBaitPays is an income stream too. You get paid for the ads you view, and for the campaigns your referrals buy. Your offer gets seen, and you earn while it happens. Win, win, win."),
    ('honest', "Nobody can promise you sign-ups. That depends on your offer and your ad. But new eyes, every day, give your offer a real chance."),
    ('tease', "How many clicks does each level give you? How do login ads work? How does staggering keep your ad running? I show you everything, step by step, with videos and calculators, at clickbait pays us dot com."),
    ('copy', "You can even get your own copy of the website, with your link on every button."),
    ('quote', "One ad. The right person. The right time."),
    ('cta', "Got a link? Get it seen. Clickbait pays us dot com."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
