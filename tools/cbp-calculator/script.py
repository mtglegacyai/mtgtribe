"""The ClickBaitPays calculator tutorial, "How to use the ClickBaitPays calculator" (MTG, 7 Dec 2026: "I want people to know exactly
how to use that calculator. And I don't want to skip anything ... show it from level 1 all the way to level 7 ... the benefits, the
potential ... especially when it's supplemented with staggering campaigns"). 9:16, the real calculator (clickbaitpaysus.com/calculator)
filmed tap by tap on a phone, MTG Master Voice V3 (one request), the ClickBaitPays series ending (tools/cbp/VIDEOS.md).

PARAS hold what people READ. Markup [display|spoken] gives the words MTG's voice says for it ($1,320 is said "one thousand three
hundred and twenty dollars": MTG, 6 Dec 2026), and SAY adds the fixed spoken forms (Click Bait Pays, clickbait pays us dot com,
U S D T). spoken(text) is what goes to HeyGen; tokens(text) tells the captions which spoken words make one word on screen.
Figures: LEVELS in cbp/_build/build.py (platform figures of 21 Nov 2026), checked against the calculator's own result."""
import re

SAY = [('clickbaitpaysus.com/calculator', 'clickbait pays us dot com slash calculator'),
       ('clickbaitpaysus.com', 'clickbait pays us dot com'), ('ClickBaitPays', 'Click Bait Pays'), ('USDT', 'U S D T')]

PARAS = [
    ('hi', "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video."),
    ('welcome', "Welcome, and well done. You want to plan before you spend, and that's exactly what smart members do."),
    ('what', "ClickBaitPays is a traffic source that lets anyone, anywhere in the world, put whatever they already promote in front of real people, and get paid in USDT to view other members' ads while they do. Got a link? Get it seen."),
    ('outline', "In this video, I'll show you my ClickBaitPays calculator, step by step: where to find it, its four questions, what every result means, every level from Level 1 to Level 7, and how to plan your campaigns a week apart."),
    ('pause', "Take your time. You can pause any step and follow along with me."),
    ('map', "Think of the calculator like a map app. Before you leave, it shows the route, and when you'll arrive. The calculator shows what you'll pay, how many ads you'll click, and the day your campaign reaches your Available Balance. Where the picture stops: a map can't drive the car for you, and the calculator can't click your ads for you."),
    ('find', "Let's find it. Open the dashboard on clickbaitpaysus.com, and tap Menu. Under Levels And Earnings, tap Calculator. Or go straight to clickbaitpaysus.com/calculator."),
    ('here', "Here it is. A free tool, with four simple questions."),
    ('lvl', "Question 1: choose a level. There are seven, and each card shows the campaign price, from Level 1 at [$13|thirteen dollars], all the way up to Level 7 at [$2,400|two thousand four hundred dollars]. Level 4 is picked for you, so let's start there."),
    ('first', "Question 2: is this your first campaign at this level? Activation is a one time fee, paid the first time you buy at a level. Yes adds it. No leaves it out, because that level is already active."),
    ('count', "Question 3: how many campaigns at this level. Tap plus or minus, from 1 to 3, because you can run up to 3 campaigns at the same time. Each one brings its own daily clicks."),
    ('date', "Question 4: your first click day. Usually, that's the day you buy. Tap it to choose another day."),
    ('reset', "And Reset takes you back to the start."),
    ('res', "Now scroll down to your results. This is where it gets exciting. Here's Level 4, as your first campaign."),
    ('pay', "Pay today: [$330|three hundred and thirty dollars]. That's the [$300|three hundred dollar] campaign, plus the [$30|thirty dollar] activation."),
    ('clicks', "Clicks a day: 5. That's 5 ads you view, about 15 seconds each. Less than 2 minutes a day."),
    ('day', "Earned per click day: [$32.40|thirty two dollars and forty cents]. That's [$6.48|six dollars and forty eight cents] a click, times 5."),
    ('total', "Campaign total, the platform's own figure: [$388.80|three hundred and eighty eight dollars and eighty cents], for 12 click days."),
    ('when', "Reaches your Available Balance: day 19. That's 12 click days, then a 7 day rest. And it shows you the exact date."),
    ('net', "If you then withdraw it all: [$349.92|three hundred and forty nine dollars and ninety two cents], after the 10% withdrawal fee."),
    ('line', "And this last line puts it all in one sentence."),
    ('dyk1', "Did you know? The activation is paid only once per level. Watch. Tap No, this level is already active, and your next Level 4 campaign costs [$300|three hundred dollars], not [$330.|three hundred and thirty.]"),
    ('levels', "Now let's go through every level, from Level 1 to Level 7, each as your first campaign, with its activation. Watch the numbers."),
    ('l1', "Level 1: [$14|fourteen dollars] today. 3 clicks a day, and a campaign total of [$17.17.|seventeen dollars and seventeen cents.]"),
    ('l2', "Level 2: [$84|eighty four dollars] today. 3 clicks a day, and [$101.74.|one hundred and one dollars and seventy four cents.]"),
    ('l3', "Level 3: [$165.|one hundred and sixty five dollars.] Still 3 clicks a day, and [$194.40.|one hundred and ninety four dollars and forty cents.]"),
    ('l4', "Level 4, as we saw: [$330,|three hundred and thirty dollars,] and 5 clicks a day."),
    ('l5', "Level 5: [$660.|six hundred and sixty dollars.] 6 clicks a day, and [$777.60.|seven hundred and seventy seven dollars and sixty cents.]"),
    ('l6', "Level 6: [$1,320.|one thousand three hundred and twenty dollars.] 10 clicks a day, at [$12.96|twelve dollars and ninety six cents] a click. Campaign total: [$1,555.20.|one thousand five hundred and fifty five dollars and twenty cents.]"),
    ('l7', "And Level 7, the top level: [$2,640.|two thousand six hundred and forty dollars.] 20 clicks a day, at [$13.50|thirteen dollars and fifty cents] a click. Campaign total: [$3,240.|three thousand two hundred and forty dollars.]"),
    ('dyk2', "Did you know? A higher level doesn't only pay more per click. It gives you more clicks a day too: 3 at Level 1, and 20 at Level 7. And at higher levels, your ad is seen by the advertisers at that level."),
    ('honest', "Every figure here is the platform's own, if you complete every click day. Nothing is guaranteed, and a missed day moves your date back by a day."),
    ('stag', "Now, the power move: staggering. It simply means starting things at different times, instead of all at once. Let's plan three Level 4 campaigns, a week apart."),
    ('s1', "Campaign 1, on a Monday. It's your first at Level 4, so the activation is in: [$330|three hundred and thirty dollars] today, and it reaches your Available Balance on day 19."),
    ('s2', "Campaign 2, the next Monday. Change the date, and tap No, because Level 4 is already active. [$300|three hundred dollars] today, and its date is one week later."),
    ('s3', "Campaign 3, one more Monday later. [$300|three hundred dollars] again, and its date moves one more week."),
    ('sres', "So from day 19, a campaign finishes every week, and one is always running. Each week you choose: withdraw, Pay It Forward, or start the next campaign from your Available Balance, with no new deposit."),
    ('sall', "Now compare: all three on that first Monday. Set the date back, tap Yes, and plus to 3. [$930|nine hundred and thirty dollars] today, 15 clicks a day, a campaign total of [$1,166.40,|one thousand one hundred and sixty six dollars and forty cents,] and all three on one date. After that, nothing is running."),
    ('sbest', "Same three campaigns. Staggered, you get a steady rhythm, one week at a time. My staggering video explains it in full, on the Compensation Plan page, right next to the official ClickBaitPays strategy video."),
    ('good', "Good to know: you can start on any level, no need to begin at Level 1. And your 3 campaigns can be any mix of levels. The calculator does one level at a time, so work out each level, and add them up."),
    ('tips', "Two smart tips. Screenshot your plan, so you remember your dates. And set a reminder on your phone, so you never miss a click day."),
    ('all', "And this works for everyone: builders and people who never recruit, people who post every day, and people who never post."),
    ('streams', "Nothing to promote yet? Tap here, and see my income streams. Promote them right here, on ClickBaitPays."),
    ('copy', "Want this exact website, with your name and your link on every Join button? [R1,000,|one thousand rand,] or [$50|fifty dollars] in USDT, once-off, with unlimited free edits. You pay only after it's built and you've seen it."),
    ('join', "Ready to start? Tap Join ClickBaitPays Free. Joining is free, through my link. Invited by someone else? Use their link."),
    ('recap', "In this video, you learned where to find the calculator, its four questions, what every result means, every level from Level 1 to Level 7, and how to plan three campaigns a week apart."),
    ('next', "In the next video, I'll show you how to buy and activate your first campaign, step by step."),
    ('save', "Save this video, and share it with someone who's ready to start."),
    ('teach', "We learn best when we teach others."),
    ('pays', "It pays to pay attention, and take action."),
    ('quote', "One ad. The right person. The right time."),
    ('nfa', "None of this is financial advice. Always do your own research."),
    ('thanks', "Thank you for tuning in, and for every like, share, and comment. And thank yourself for taking massive action today to change your future!"),
    ('best', "I wish you nothing but the best, because YOU are the best."),
    ('bye', "I'm MTG, Your Digital Architect. See you on the next one."),
]

_MK = re.compile(r'\[([^|\]]+)\|([^\]]+)\]')
_SAYRX = re.compile('|'.join(re.escape(a) for a, _ in SAY))


def _marked(text):
    """the fixed spoken forms (SAY) added as markup, outside markup that is already there"""
    out, i = [], 0
    for m in _MK.finditer(text):
        out.append(_SAYRX.sub(lambda k: '[' + k.group(0) + '|' + dict(SAY)[k.group(0)] + ']', text[i:m.start()])); out.append(m.group(0)); i = m.end()
    out.append(_SAYRX.sub(lambda k: '[' + k.group(0) + '|' + dict(SAY)[k.group(0)] + ']', text[i:]))
    return ''.join(out)


def tokens(text):
    """[(display word, [spoken words])] for one paragraph"""
    text = _marked(text); marks = []
    def keep(m):
        marks.append((m.group(1), m.group(2))); return f'\x00{len(marks) - 1}\x00'
    flat = _MK.sub(keep, text)
    out = []
    for w in flat.split():
        d, s = w, w
        for k, (a, b) in enumerate(marks):
            d = d.replace(f'\x00{k}\x00', a); s = s.replace(f'\x00{k}\x00', b)
        out.append((d, s.split()))
    return out


def spoken(text):
    s = ' '.join(x for _, ss in tokens(text) for x in ss)
    return re.sub(r'(^|[.?!]\s+)([a-z])', lambda m: m.group(1) + m.group(2).upper(), s)     # a sentence starts with a capital


def display(text):
    return ' '.join(d for d, _ in tokens(text))


TTS_TEXT = '\n\n'.join(spoken(t) for _, t in PARAS)     # the exact text sent to HeyGen (create_speech, V3, with_timestamps)

if __name__ == '__main__':
    import sys
    allt = TTS_TEXT + ' '.join(display(t) for _, t in PARAS)
    assert '—' not in allt and '–' not in allt
    assert not re.search(r'\d,\d{3}', TTS_TEXT), 'an amount of 1,000 or more in digits goes to the voice'
    assert '$' not in TTS_TEXT, 'every amount is spoken in words'
    print(len(TTS_TEXT), 'characters,', len(TTS_TEXT.split()), 'spoken words,', len(PARAS), 'paragraphs')
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write(TTS_TEXT)
