"""How to deposit on Parity, from MTG's own real deposit (MTG, 20 Dec 2026: his 15:50 screen recording of funding his Parity account with
$1,000 from Binance, narrated: "you are going to edit it accordingly and make it so that it's not this long and it doesn't include all the
fluff ... It just goes through to the point and shows them exactly how to do what I'm doing and explain all the important parts and details
... be very very careful because the transactions are not reversible ... and be very patient"; then his two screenshots of the credited
$1,000, "add that bit onto this video and just remind them what happens after making a deposit ... based on the video we did about what
happens next"). 9:16, the tutorial look of tools/parity-proof and tools/parity-2fa, MTG Master Voice V3.

The phone shows his real screens (screens.py: masked stills of the recording and his two screenshots), one still per moment, with zoom,
rings, taps and chips on the words that name them. The Binance History screen is not in the recording (Binance hides it from screen
recordings), so step 9 is a card drawn in code.

Banked lines come from the proof of payment take (HeyGen library "Speech 2026-12-15 16-52.wav", item a947a4e9-89b6-4368-bdb7-2c2a38b31425):
the greeting, the pause line, the gas line, "It starts with 0x ...", "And it's not a password ...", the habits and the whole ending.
Only the new lines (NEW) go in one request.

PARAS hold what people READ. Markup [display|spoken] gives the words the voice says; SAY adds the fixed spoken forms (the proof take's
own, so its banked lines match word for word). Every amount carries its $ on screen (MTG's rule); the voice says the numbers in words."""
import re

SAY = [('mtgtribe.com/parity', 'MTG tribe dot com slash parity'), ('USDT', 'U S D T'), ('USDC', 'U S D C'), ('ERC20', 'E R C twenty'),
       ('BEP20', 'B E P twenty'), ('TxID', 'T X I D'), ('ETH', 'E T H'), ('BNB', 'B N B'), ('0x', 'zero x'), ('BSC', 'B S C'),
       ('QR', 'Q R'), ('Web3', 'Web three'), ('7 PM', 'seven PM')]

PARAS = [
    ('hi', "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video."),
    ('welcome', "Well done on opening your Parity account. Now, let's fund it together, just like I funded mine."),
    ('careful', "Sending crypto is like posting a letter with no return address: once it's sent, it can't be called back. So we check everything twice."),
    ('outline', "In this video, you'll get your Parity deposit address, send your USDT from Binance, and submit your proof of payment."),
    ('pause', "Take your time. You can pause any step and follow along with me."),
    # on Parity
    ('funds', "Step [1.|one.] On your Parity dashboard, tap Add funds, or Funds at the bottom."),
    ('review', "Every deposit is checked before it's credited, so allow up to [24|twenty-four] hours."),
    ('coin', "Step [2.|two.] Choose your coin and network. I'm sending USDT on BNB Smart Chain, BEP20."),
    ('rule', "The golden rule: send only the selected token, on the selected network."),
    ('gas', "Sending from your own wallet? Keep a little ETH on ERC20, or BNB on BEP20, for the network fee."),
    ('open', "Step [3.|three.] Tap Click here to deposit and view QR, and take a minute to read the conditions. They matter."),
    ('intend', "Enter the amount you'll deposit, tick the box, and tap Accept [&|and] Continue."),
    ('qr', "Step [4.|four.] Your QR code and your own deposit address appear. Tap Copy address."),
    ('check', "Check the first and last few characters. And never copy an address from a video: always use your own."),
    # in Binance
    ('binance', "Step [5.|five.] Open the wallet you're sending from. Any wallet that sends USDT works. In Binance: Send, then Withdraw Asset."),
    ('paste', "Paste your Parity address, and check those characters again."),
    ('network', "Step [6.|six.] Choose the same network you chose on Parity. For me, that's BSC. Then tap Next."),
    ('fee', "Step [7.|seven.] Binance takes its fee out of the amount, so [$1,000|one thousand] would arrive as [$999.99.|nine hundred and ninety-nine point nine nine.] That's why I send [$1,001.|one thousand and one.]"),
    ('web3', "A Web3 wallet adds the fee on top instead."),
    ('withdraw', "Step [8.|eight.] Tap Withdraw, answer Binance's questions honestly, tick the declaration, and tap Submit."),
    ('confirm', "Now check the amount, the network, and the address one last time. Then slide to confirm, and enter your security codes."),
    ('wait', "Your withdrawal is processing. Binance can take a few minutes, so be patient."),
    # back on Parity
    ('txid', "Step [9.|nine.] When it's done, copy the transaction ID from your Binance History, or from Binance's email."),
    ('find', "It starts with 0x, and on Binance, it's called TxID."),
    ('safe', "And it's not a password, so it's safe to share."),
    ('form', "Step [10.|ten.] Back on Parity, fill in Amount sent, paste your transaction hash, and check its last few characters."),
    ('submit', "Then tap Submit payment for verification. Payment submitted!"),
    ('pending', "Your dashboard now shows one pending deposit, while Parity checks it."),
    ('habits', "Two smart habits: keep your payment receipt, and while verification is pending, don't send a second payment."),
    # the proof that it works (MTG's screenshots, 20 Dec 2026) and what happens next (episode 6, the page's #timing)
    ('credited', "And here it is: verified, and my trading total shows [$1,000.|one thousand dollars.]"),
    ('next', "So, what happens next? Your deposit is posted, it trades the day after, and its results are reported the day after that."),
    ('cutoff', "Send before 7 PM Panama time, and it's generally posted the same day. And until your first results arrive, your daily report says Awaiting first report. That's normal."),
    # Parity's new minimums (MTG, 21 Dec 2026, "PARITY | MORE FLEXIBILITY."): one more V3 request, take 'more' (HeyGen library item 3fe6e99a-dc03-4e0d-b77a-f87ecc4c91f3)
    ('more', "Adding more later? Once you're funded, additional deposits start at [$250.|two hundred and fifty dollars.] The steps are exactly the same."),
    ('recap', "Let's recap. You learned how to get your Parity deposit address, send your USDT on the right network, and submit your proof of payment."),
    ('cta', "Questions? Message me on WhatsApp, from mtgtribe.com/parity."),
    ('share', "This video is for every team, so feel free to share it."),
    ('teach', "We learn best when we teach others."),
    ('pays', "It pays to pay attention, and take action."),
    ('nfa', "This is education, not financial advice, so always do your own research."),
    ('bye', "Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect, and I'll see you in the next one."),
]
BANKED = {'hi', 'pause', 'gas', 'find', 'safe', 'habits', 'cta', 'share', 'teach', 'pays', 'nfa', 'bye'}
TAKE = {k: ('proof' if k in BANKED else 'more' if k == 'more' else 'new') for k, _ in PARAS}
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
