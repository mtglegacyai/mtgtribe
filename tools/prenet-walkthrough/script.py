"""PRENET dashboard walkthrough (MTG, 12 Dec 2026): "create a short step-by-step, click-by-click PRENET dashboard walkthrough
video that you will later include in one of the emails in the email sequence" (built from his own screen recording of 12 Dec 2026,
no names of other members on screen). One paragraph per pause (V3 takes no break tags). "Prenet" in the spoken text so V3 says
it as one word; the screen shows PRENET. Each id maps to a shot in shots.py."""

PARAS = [
    ('hi', "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video."),
    ('welcome', "If you've just registered with Prenet, congratulations. You've already done the most important part: you took the step."),
    ('outline', "In this video, I'll walk you through your Prenet dashboard, click by click. Your numbers, your four structures, your link, the live webinars, and the tools you'll use the most."),
    ('login', "It all starts at prenet dot world slash login. Sign in with the email and password you registered with, and your dashboard opens."),
    ('count', "Right at the top, you see how many people are in Prenet worldwide. Today, that's over one hundred and twenty four thousand."),
    ('live', "Just below, new members appear live, as they join from around the world."),
    ('menu', "On the left is your menu. Dashboard is already selected, so let's start right here."),
    ('structs', "This is your structure overview: OneLine, Matrix, Unilevel and Binary. One free registration places you in all four at once."),
    ('oneline', "OneLine counts everyone who joined after you. Think of a queue at a stadium gate: everyone who arrives after you stands behind you. In my case, that's over ninety three thousand people, in just twenty days."),
    ('view', "Tap View Structure on any card to open that structure."),
    ('link', "Now scroll down to Your Referral Link. Tap Copy, and your link is ready to share."),
    ('side', "Right below it, you choose where new partners land in your Binary: left, right, or automatic, which fills the smaller side."),
    ('webinars', "Next, the webinars. Live with Prenet runs official calls in many languages."),
    ('join', "Swipe to find your language. The date and time are shown in your own time zone. Then tap Join."),
    ('world', "Further down, you see where your team is in the world. And Prenet worldwide: two hundred and thirty two countries, on six continents."),
    ('sa', "And look at this. South Africa is number two in the world, right after the Philippines."),
    ('career', "Then your career. There are thirteen ranks, and your card always shows your next goal."),
    ('start', "Now, the menu. Getting Started shows the first three steps: register, share your link, and build your structure."),
    ('principle', "The Principle explains how Prenet works in phases, and when the first project, Nex Generation Systems, is planned."),
    ('profile', "Under Profile, you'll find buttons to share your link on different platforms, and your own QR code."),
    ('network', "Network shows each of your structures as a tree."),
    ('leader', "The Leaderboard also ranks the countries. Tap By Country to see them."),
    ('tools', "Under Tools, Prenet Media, Presentations, you can view or download the Prenet presentation in your own language."),
    ('future', "And Future Businesses is where the projects will appear. Each one opens only if you choose to opt in."),
    ('recap', "Let's recap. In this video, you learned where to find your numbers, your four structures, your referral link, the webinars, the presentation, and what's coming next."),
    ('cta', "Not registered yet? Go to mtgtribe dot com slash Prenet, and claim your free place. It takes about two minutes. If someone else invited you, use their link instead."),
    ('group', "Got questions? Join my free WhatsApp group at mtgtribe dot com slash group. The links to the daily live presentations are shared there."),
    ('teach', "We learn best when we teach others. So share this video with someone who just joined."),
    ('pays', "It pays to pay attention, and take action."),
    ('nfa', "This is education, not financial advice, so always do your own research."),
    ('bye', "Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect. See you inside."),
]

TTS_TEXT = '\n\n'.join(t for _, t in PARAS)

if __name__ == '__main__':
    import sys
    assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
    import re
    assert not re.search(r'\b(earn\w*|income|money|profit\w*|paid|cash)\b', TTS_TEXT, re.I)
    print(len(TTS_TEXT), 'characters,', len(TTS_TEXT.split()), 'words,', len(PARAS), 'paragraphs')
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write(TTS_TEXT)
