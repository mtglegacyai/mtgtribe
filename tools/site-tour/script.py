"""The MTG TRIBE site tour (MTG, 1 Dec 2026): "a short step-by-step tutorial video that shows everybody who lands on my
mtgtribe.com/dashboard ... how to browse my MTG Tribe website ... tap by tap, click by click, from the home page, to the pull down
menu on the left, and then ... everything from top to bottom, left and right ... 5 minutes or less ... let them know that some of
the income streams ... might change over time ... my signature at the end ... shorter ... strong, powerful, and ... about them ...
feel good ... connect ... follow me on all the socials ... proper icons for those social media platforms."

One paragraph per pause (MTG Master Voice V3 takes no break tags). Each paragraph has an id the shot list and the scenes use,
and `cue` words the screen actions are tied to, so the video re-times itself to the real voice.
The streams are never named in the voice (they change over time); the screen shows whatever the site lists that day."""

PARAS = [
    ('hi', "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video."),
    ('welcome', "Welcome to the MTG TRIBE. I'm really glad you're here, and well done for taking this first step."),
    ('outline', "In this video, I'll show you around my website, tap by tap: the home page, the menu, and the dashboard from top to bottom. So you can find any income stream, video or tool in seconds."),
    ('pause', "Take your time. You can pause any step and follow along with me."),
    ('start', "Let's start where you'll start, MTG tribe dot com."),
    ('hero', "Right at the top, you have two big buttons. Enter The Dashboard opens everything. Join The Tribe takes you to our WhatsApp group. And just below them, you can watch my invite video."),
    ('bar', "Now look at the bottom of your screen. These five buttons stay with you wherever you scroll. Home, Streams, Join Free, Invite and Dashboard."),
    ('scroll', "Let's scroll down. This is how the tribe works. Then our wealth engine in five simple moves, a live crypto price, and a little bit about me."),
    ('updown', "See these gold buttons on the right? Down takes you to the next section, all the way to the bottom, where you'll find links to every income stream. Up takes you straight back to the top. No endless scrolling."),
    ('dash', "Now, let's open the dashboard. Tap Dashboard, right here at the bottom. This is the command centre, where everything lives."),
    ('menu', "And here's the most important button on the whole website: the menu. Tap the three lines at the top left, or Menu at the bottom, and it slides in from the left."),
    ('map', "Think of it like the map at the entrance of a shopping mall. It shows you every shop, and exactly where to find it."),
    ('groups', "At the top, the command centre. Then my income streams, ranked from number one down. Then the crypto portfolio, tutorials and tools, my websites, and right at the bottom, Go Home, our WhatsApp group, and all my socials."),
    ('tap', "Tap any item, and the menu closes and takes you straight there. Let's try one."),
    ('streams', "These are my income streams, ranked by how much we use them right now. Each card tells you what it is, with a button to open its full guide, and a button to join with me."),
    ('change', "Now, here's something I want you to know. These income streams can change over time. If one stops performing, I take it out and bring in the next best one."),
    ('change2', "So when you come back, you might see something new, more streams, or fewer. It all depends on what's doing well at the time. We keep what works."),
    ('down1', "Let's keep scrolling. The wealth engine shows how everything fits together. The portfolio playbook shows how we grow a crypto portfolio. Then live prices and seven day trends."),
    ('down2', "Then your Tribe Path, with missions and ranks, so you always know your next step. Then every tutorial and explainer, and every tool and calculator, each on its own page."),
    ('ask', "And right at the bottom, questions? Ask me. Tap Message MTG, and send me a WhatsApp message or a voice note. I read every one, and I answer personally."),
    ('home', "And if you ever feel lost, tap Go Home at the top. Wherever you are, it brings you right back. That's it. You now know your way around the whole website."),
    ('recap', "Let's recap what you learned in this video. The home page and its five buttons at the bottom. The up and down buttons on the right. The menu on the left, your map to everything. And the dashboard, from top to bottom."),
    ('next', "Your next step? Open the menu, tap income stream number one, and read its guide. One stream at a time."),
    ('teach', "We learn best when we teach others. So share this website with someone who's ready to grow."),
    ('pays', "It pays to pay attention, and take action."),
    ('hope', "And remember, you didn't land here by accident. You're someone who looks for a better way, and that already sets you apart. Wherever you're starting from, you're not alone anymore. You've got a tribe."),
    ('socials', "Let's stay connected. Follow me on TikTok, YouTube and Facebook. Join my Telegram channel, and join the MTG TRIBE WhatsApp group. Every link is at the bottom of the home page, and at the bottom of the menu."),
    ('nfa', "This is education, not financial advice, so always do your own research."),
    ('bye', "Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect. See you inside the tribe."),
]

TTS_TEXT = '\n\n'.join(t for _, t in PARAS)     # the exact text sent to HeyGen (create_speech, V3, with_timestamps)

if __name__ == '__main__':
    import sys
    assert '\u2014' not in TTS_TEXT and '\u2013' not in TTS_TEXT
    print(len(TTS_TEXT), 'characters,', len(TTS_TEXT.split()), 'words,', len(PARAS), 'paragraphs')
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write(TTS_TEXT)
