"""How to deposit and withdraw on Neural Bet, step by step, in MTG's voice (MTG, 27 Dec 2026, on Neural Bet's own 3:58 tutorial:
"create a proper, proper, step by step tutorial video based on this one ... much better and much clearer ... I don't like the accent
of the presenter ... use a clear voice, a male voice"). 9:16, MTG Master Voice V3, the tutorial formula of the skill mtg-tutorial-video.

Every fact comes from neuralbet/_build/neural.py (DEP, CARD, WDR, DIFFER). Never in it: earnings, rates, a referral link, "join",
Neural Bet's logo, $3,000. The risk is said once, calmly (paragraph `loan`).

Banked lines come from the Parity proof of payment take (private R2 bucket prenet-media, parity-proof/2026-12-15-voice.wav; HeyGen
library item a947a4e9-89b6-4368-bdb7-2c2a38b31425): the greeting, the pause line and the ending. The new lines (NEW) go in ONE request.

PARAS hold what people READ. Markup [display|spoken] gives the words the voice says; SAY adds the fixed spoken forms. Every amount
carries its $ on screen (MTG's rule); the voice says the numbers in words."""
import re

SAY = [('mtgtribe.com/neuralbet', 'MTG tribe dot com slash neural bet'), ('USDC', 'U S D C'), ('Auto-deposit', 'auto deposit'),
       ('$100', 'one hundred dollars'), ('$200', 'two hundred dollars'), ('$5', 'five dollars'), ('3%', 'three percent'),
       ('30', 'thirty'), ('48', 'forty eight')]

PARAS = [
    ('hi', "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video."),
    ('welcome', "Moving crypto for the first time can feel scary. So today, I'm right next to you, and we'll go one tap at a time."),
    ('outline', "In this video, I'll show you how to deposit into Neural Bet with crypto, how to withdraw it again, and three habits that prevent expensive mistakes."),
    ('pause', "Take your time. You can pause any step and follow along with me."),
    ('train', "First, picture a train. The address is your station, and the network is the line. Right station, wrong line? Your money may never arrive. So always match both."),
    # part one: deposit
    ('part1', "Part one. Let's deposit."),
    ('open', "Step one. In Telegram, go to your Neural Bet chat, and tap Open dashboard. This is your Neural Wallet."),
    ('switch', "Step two. Before you send anything, look at the Auto-deposit switch. Green means whatever arrives is lent out at once. Grey means it waits in your wallet, until you decide. Let's turn it grey."),
    ('receive', "Step three. Tap Receive. Choose your coin, and choose your network. We'll use USDC, on Polygon."),
    ('copy', "Step four. Tap Copy. That's your own wallet address. Never type it by hand."),
    ('paste', "Step five. Open your exchange, the app where you keep your crypto. Find USDC, tap Send, and paste the address."),
    ('match', "Now compare. The first few characters, and the last few, must match your Neural Wallet."),
    ('network', "Step six. Choose the same network: Polygon here, and Polygon there. Same station, same line."),
    ('test', "Step seven. Send a small test first. Check the fee, check what will arrive, and confirm."),
    ('track', "Step eight. Follow it. Your exchange gives you a transaction hash. Paste it on Polygonscan, and watch your money travel."),
    ('history', "When it lands, you'll see it under History, in your app. Test arrived? Now send the rest, the same way."),
    ('lend', "Step nine. Ready to lend it? Open Earn, tap Deposit, then From Neural Wallet. The minimum is $100. Check the amount, the borrower, and the repayment terms, then confirm."),
    ('loan', "And know what this is: a loan. Loans carry risk, and you can lose money, so only lend what you can spare."),
    ('card', "Paying by card instead? The minimum is $200, the fee is 3%, and nothing can leave for 30 days."),
    # part two: withdraw
    ('part2', "Part two. Let's take money out."),
    ('ask', "Step one. Open Earn, and tap Withdraw. You'll see how much you can ask for."),
    ('amount', "Step two. Type your amount, from $5 up, and tap Request withdrawal."),
    ('wait', "Now it waits for approval. Neural Bet's videos say minutes, and 48 hours at most. The written terms name no time, so give it time."),
    ('lands', "Step three. Once it's approved, it lands in your Neural Wallet. Keep that switch grey, so it isn't lent out again."),
    ('home', "Step four. On your exchange, open Deposit. Choose USDC, on Polygon, and copy your address there."),
    ('send', "Step five. Back in your Neural Wallet, tap Send. Paste that address, check the coin, the network, and the amount, then confirm. And there it is, back in your exchange. Well done!"),
    # good habits, recap, ending
    ('habits', "Three habits to keep. One: write your wallet key on paper. If you lose it, nobody can bring it back. Two: never share that key, not even with support. Three: test a withdrawal, before you add more."),
    ('recap', "Let's recap. In this video, you learned how to deposit with crypto, how to withdraw, and how to send it back to your exchange. Same coin, same network, small test first."),
    ('cta', "Want every step in writing? It's all at mtgtribe.com/neuralbet. And if you get stuck, message me on WhatsApp, right from the page."),
    ('share', "This video is for every team, so feel free to share it."),
    ('teach', "We learn best when we teach others."),
    ('pays', "It pays to pay attention, and take action."),
    ('nfa', "This is education, not financial advice, so always do your own research."),
    ('bye', "Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect, and I'll see you in the next one."),
]
BANKED = {'hi', 'pause', 'share', 'teach', 'pays', 'nfa', 'bye'}
TAKE = {k: ('proof' if k in BANKED else 'new') for k, _ in PARAS}
NEW = [(k, t) for k, t in PARAS if TAKE[k] == 'new']

_MK = re.compile(r'\[([^|\]]+)\|([^\]]+)\]')
_SAYRX = re.compile('|'.join(r'(?<![\w$])' + re.escape(a) + r'(?![\w])' for a, _ in SAY))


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


TTS_TEXT = '\n\n'.join(spoken(t) for _, t in NEW)     # the exact text sent to HeyGen (create_speech, V3, with_timestamps)

if __name__ == '__main__':
    import sys
    allt = TTS_TEXT + ' '.join(display(t) for _, t in PARAS)
    assert '\u2014' not in allt and '\u2013' not in allt
    assert '$' not in TTS_TEXT and not re.search(r'\d', TTS_TEXT), 'numbers go to the voice in words'
    print(len(TTS_TEXT), 'characters,', len(TTS_TEXT.split()), 'spoken words,', len(NEW), 'new paragraphs of', len(PARAS))
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write(TTS_TEXT)
    else:
        print(TTS_TEXT)
