"""PRENET short 1: "The Back Of The Line" (MTG, 9 Dec 2026: "I've been loving the shorts ... for clickbait pays ... do a similar thing with
my prenet videos ... up to 3 minutes ... cover things ... a little bit more ... teasing them ... the goal is to drive traffic to
mtgtribe.com/prenet ... pick their interest so much so that they almost have no option but to go ... and claim their place").
Built on the ClickBaitPays shorts engine (tools/cbp-shorts). Every fact from MTG's guide (prenet/_build/guide.py), PRENET's official
videos and his back office (tools/prenet/BACKOFFICE.md): 100,000+ in 14 days, 229 countries (4 Dec 2026); not one project launched; mirroring
and opt-in (PRENET's 6:48 explainer); four structures in one sign-up; spillover (MTG's Binary, 3 Dec 2026); the 4 Sleeping Giants (NEX's AI
studio from the 10:10 film, AURIVA not public yet, PAIOS shown in the film as a health and nutrition helper, phase 4 not named); 64,863 joined
after MTG between 22 Nov and 3 Dec 2026; "no compulsory product purchases" (the film). PRENET forbids income talk: never money.
Spoken "Prenet", "Nex", "Auriva", "Paios", "MTG tribe dot com slash Prenet"."""
PARAS = [
    ('hook', "Most people join an opportunity after it launches. That's exactly why most people end up at the back of the line."),
    ('flipq', "So what if you could take your place before anything launches? And what if it was free?"),
    ('what', "That's Prenet. Over one hundred thousand people joined in just fourteen days, in two hundred and twenty-nine countries. And not a single project has launched yet."),
    ('zero', "Here's why. Every time a new opportunity comes along, you start again from zero. New company, new link, new team. Months of building, gone."),
    ('mirror', "Prenet flips the order. You build your community once. When a new project opens, you opt in, and your structure comes with you. Prenet calls it mirroring. No starting over."),
    ('four', "And this is the part that surprises people. One free sign-up places you in four team structures at the same time: the Matrix, the Global Line, the Unilevel, and the Binary. Each one counts your team differently. And some of them fill up with people you never even invited."),
    ('giants', "Prenet calls them the four sleeping giants. Right now, they're asleep. But they grow with every new person who joins. And one by one, projects will wake them up."),
    ('phases', "Phase one: Nex Generation Systems, an AI studio where you create songs, videos, logos, even full ad campaigns, from your phone. Phase two: Auriva, still under wraps. Phase three: Paios, shown in Prenet's new film as an AI helper for your health. And phase four? Nobody knows yet."),
    ('me', "Since the day I joined, sixty-four thousand, eight hundred and sixty-three people joined after me. In eleven days. Every one of them is in my Global Line."),
    ('optin', "And nobody forces you to buy anything. Every project is opt-in. You choose what fits you, and skip what doesn't."),
    ('honest', "Nobody can promise you results. But registration is free, and every single day, the line moves."),
    ('tease', "So what is spillover? Which structure fills first? What wakes each giant? And is Prenet legit? I answer all of it, with videos and drawings, at MTG tribe dot com slash Prenet."),
    ('quote', "Build once. Connect to what's next."),
    ('cta', "Claim your free place now, while it's still pre-launch. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
