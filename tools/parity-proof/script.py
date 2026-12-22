"""How to submit your proof of payment on Parity (MTG, 15 Dec 2026: "create a short tutorial video to demonstrate how to send proof of
payment ... make that section smaller because you'll just put a similar play button like the one for the 2FA video ... the same button
in the FAQ as well"). 9:16, plays in the pop-up phone on mtgtribe.com/parity (step 3 and the FAQ). MTG Master Voice V3, one request.

No screen recording exists, so the phone shows Parity's Funds page drawn in code from MTG's screenshot (15 Dec 2026), with its exact
labels: Funds, Amount sent / to send, Transaction hash, Submit payment for verification, the lock line, the keep-your-receipt line,
Before you send / The right token. Parts we have not seen (the wallet access button's own label, the deposit address) are never drawn
as Parity's screen: the voice and the chips name them. If MTG sends a recording of the Funds page, the phone can show the real screen.

PARAS hold what people READ. Markup [display|spoken] gives the words the voice says; SAY adds the fixed spoken forms."""
import re

SAY = [('mtgtribe.com/parity', 'MTG tribe dot com slash parity'), ('USDT', 'U S D T'), ('USDC', 'U S D C'), ('ERC20', 'E R C twenty'),
       ('BEP20', 'B E P twenty'), ('TxID', 'T X I D'), ('ETH', 'E T H'), ('BNB', 'B N B'), ('0x', 'zero x')]

PARAS = [
    ('hi', "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video."),
    ('welcome', "Well done on funding your Parity account. Now, one more step makes it count: your proof of payment."),
    ('outline', "In this video, I'll show you how to send your deposit, copy your transaction hash, and submit your proof of payment."),
    ('pause', "Take your time. You can pause any step and follow along with me."),
    ('funds', "Step [1.|one.] In your Parity dashboard, tap Funds, at the bottom of your screen."),
    ('access', "Step [2.|two.] Tap the wallet access button, and accept the deposit conditions. That unlocks the form."),
    ('token', "Step [3.|three.] Send USDT or USDC, on ERC20 or BEP20, to the deposit address Parity gives you."),
    ('gas', "Sending from your own wallet? Keep a little ETH on ERC20, or BNB on BEP20, for the network fee."),
    ('hash', "Step [4.|four.] Copy your transaction hash. Think of it as the tracking number on a parcel: it proves your payment was sent, and anyone can look it up."),
    ('find', "It starts with 0x, and on Binance, it's called TxID."),
    ('safe', "And it's not a password, so it's safe to share."),
    ('fill', "Step [5.|five.] Back on Funds, type the exact amount you sent under Amount sent, then paste your hash under Transaction hash."),
    ('submit', "Step [6.|six.] Tap Submit payment for verification. Done! Parity checks your payment, and credits it once it's verified."),
    ('habits', "Two smart habits: keep your payment receipt, and while verification is pending, don't send a second payment."),
    ('recap', "Let's recap. In this video, you learned how to send your deposit, copy your transaction hash, and submit your proof of payment."),
    ('cta', "Questions? Message me on WhatsApp, from mtgtribe.com/parity."),
    ('share', "This video is for every team, so feel free to share it."),
    ('teach', "We learn best when we teach others."),
    ('pays', "It pays to pay attention, and take action."),
    ('nfa', "This is education, not financial advice, so always do your own research."),
    ('bye', "Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect, and I'll see you in the next one."),
]

# The neutral version (MTG, 18 Dec 2026: "we will use my voice, but not my name, music, or signature ... so that it will be easier to clone
# this page and sell copies later on to the other builders"): the same V3 take, cut (neutral.py), no new credits. NEUTRAL=1 switches PARAS.
# Out: "my name is MTG, Your Digital Architect", the WhatsApp line with MTG's address, "We learn best ...", "It pays to ...", "You are the best.
# I'm MTG ...". NEUTRAL_PLAN: the new paragraph, then the spoken-word ranges [from, to) of the original paragraph that make it.
PARAS_FULL = list(PARAS)
NEUTRAL_PLAN = [('hi', "Hi, thank you for taking the time to watch this video.", 'hi', [(0, 1), (8, 18)])] + \
    [(k, t, k, None) for k, t in PARAS_FULL if k in ('welcome', 'outline', 'pause', 'funds', 'access', 'token', 'gas', 'hash', 'find', 'safe',
                                                      'fill', 'submit', 'habits', 'recap', 'share', 'nfa')] + \
    [('bye', "Thank you for watching to the end.", 'bye', [(0, 7)])]
if __import__('os').environ.get('NEUTRAL') == '1':
    PARAS = [(k, t) for k, t, _, _ in NEUTRAL_PLAN]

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
    assert '\u2014' not in allt and '\u2013' not in allt
    assert '$' not in TTS_TEXT and not re.search(r'\d', TTS_TEXT), 'numbers go to the voice in words'
    print(len(TTS_TEXT), 'characters,', len(TTS_TEXT.split()), 'spoken words,', len(PARAS), 'paragraphs')
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write(TTS_TEXT)
    else:
        print(TTS_TEXT)
