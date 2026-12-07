"""The ClickBaitPays site tour, "How to use this guide" (MTG, 7 Dec 2026: "do the site tour video and publish it too, don't wait
for my approval on this one"). The tour at the top of the guide's dashboard (clickbaitpaysus.com/dashboard and mtgtribe.com/cbp),
built like the MTG TRIBE tour (tools/site-tour, approved and live since 4 Dec 2026): 9:16, his real website filmed tap by tap on a
phone, his V3 voice, the ClickBaitPays series ending (tools/cbp/VIDEOS.md: the series quote, the short outro).

One paragraph per pause (MTG Master Voice V3 takes no break tags). Spoken forms: "Click Bait Pays", "clickbait pays us dot com",
"U S D T", numbers and amounts in words; the captions turn them back (DISP in make_data.py). MTG's income streams are never named
in the voice: the screen shows whatever the menu lists that day, so the video stays true when they change."""

PARAS = [
    ('hi', "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video."),
    ('welcome', "Welcome to my Click Bait Pays guide. I'm really glad you're here, and well done for taking this first step."),
    ('what', "Click Bait Pays is a traffic source that lets anyone, anywhere in the world, put whatever they already promote in front of real people, and get paid in U S D T to view other members' ads while they do. Got a link? Get it seen."),
    ('outline', "In this video, I'll show you around this guide, tap by tap: the home page, the dashboard, and the menu. So you can find any answer, video or tutorial in seconds."),
    ('pause', "Take your time. You can pause any step and follow along with me."),
    ('start', "Let's start where you'll start, clickbait pays us dot com."),
    ('hero', "Right at the top, the big promise. Got a link? Get it seen. Just below it, my welcome video. Watch it first. Then two buttons: Join Click Bait Pays Free, and the Compensation Plan."),
    ('bar', "Now look at the bottom of your screen. These five buttons stay with you wherever you scroll. Home, Videos, Join Free, Plan and Menu."),
    ('scroll', "Let's scroll down. Here's what people really promote, and how it works in three moves. Then two more videos, the compensation plan and the back office. Then my own story, and my income streams, if you have nothing to promote yet."),
    ('updown', "See these two buttons on the right? Down takes you to the next section, all the way to the bottom. Up takes you straight back to the top. No endless scrolling."),
    ('dash', "Now, let's open the dashboard. Tap Dashboard, right here at the top."),
    ('board', "This is your dashboard. One topic per page, in order. These arrows take you forward and back, one page at a time, and the counter shows where you are."),
    ('first', "Not sure where to begin? Start with these four pages, in this order."),
    ('topics', "Below them, every topic, in groups, as big buttons. Tap one, and you're there."),
    ('menu', "But the fastest way around is the menu. Tap Menu at the top left, or Menu at the bottom, and it slides in from the left."),
    ('book', "Think of it like the contents page of a book. It shows you every chapter, and exactly where to find it."),
    ('groups', "At the top, Start Here: what Click Bait Pays is, how to promote your link, the compensation plan, and how to join. Then Levels And Earnings, with the calculator. Every Day, your daily routine. Then all seven tutorials, in the right order. And Help, with the video library, Is It Legit, and the FAQ."),
    ('more', "Then More From MTG: my income streams. If you don't have something to promote yet, or you want to add an income stream, check these out, and promote them right here."),
    ('copy', "And Get This Website: your own copy of this exact guide, with your name and your link on every Join button. One thousand rand, or fifty dollars in U S D T, once-off, with unlimited free edits. And you pay only after it's built and you've seen it. That's a no-brainer."),
    ('login', "Down here, Member Login takes you straight to your Click Bait Pays account."),
    ('tap', "Tap any item, and the menu closes and takes you straight there. Let's try one."),
    ('page', "Every page works the same way: a short video, the key points in writing, and Next at the bottom, to the next topic."),
    ('good', "Good to know: you can start on any level, and run up to three campaigns at the same time. This page shows how, with my staggering video."),
    ('join', "Ready? Tap Join Free at the top. Joining is free, through my link. Invited by someone else? Use their link."),
    ('home', "And if you ever feel lost, tap the little house at the top. Wherever you are, it brings you right back home. That's it. You now know your way around the whole guide."),
    ('recap', "In this video, you learned the home page and its five buttons at the bottom, the up and down buttons on the right, the dashboard and its arrows, and the menu, your contents page for everything."),
    ('next', "Your next step? Open the dashboard, tap Next, and read What Is Click Bait Pays. One page at a time."),
    ('save', "Save this video, and share it with someone who's ready to start."),
    ('teach', "We learn best when we teach others."),
    ('pays', "It pays to pay attention, and take action."),
    ('quote', "One ad. The right person. The right time."),
    ('nfa', "None of this is financial advice. Always do your own research."),
    ('thanks', "Thank you for tuning in, and for every like, share, and comment. And thank yourself for taking massive action today to change your future!"),
    ('best', "I wish you nothing but the best, because YOU are the best."),
    ('bye', "I'm MTG, Your Digital Architect. See you on the next one."),
]

TTS_TEXT = '\n\n'.join(t for _, t in PARAS)     # the exact text sent to HeyGen (create_speech, V3, with_timestamps)

if __name__ == '__main__':
    import sys
    assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
    print(len(TTS_TEXT), 'characters,', len(TTS_TEXT.split()), 'words,', len(PARAS), 'paragraphs')
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write(TTS_TEXT)
