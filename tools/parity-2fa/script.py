"""How to turn on 2FA on Parity, in MTG's own voice (MTG, 20 Dec 2026: "Find the Turn On 2FA video from my Parity page, replace the voice
in it with mine, and edit it as if I am the one who did it in the first place like the one titled 'Submit Your Proof Of Payment'
tutorial video"). 9:16, plays in the pop-up phone on mtgtribe.com/parity (step 2 and the FAQ), like tools/parity-proof/.

The phone shows Parity's own 2FA screens, taken from Parity's 53 second tutorial (parity/media/parity-arbitrage-2fa-setup-google-
authenticator*.mp4, the video this one replaces), masked where they show a name, an email address, a balance, the QR code, the setup
key or the backup codes (screens.py). Everything around the phone is MTG's tutorial look and formula, the same as the proof of payment
video: greeting, In this video, the steps, the habits, recap, questions, sharing and the signature ending.

MTG Master Voice V3. The banked lines come from the proof of payment take (HeyGen library "Speech 2026-12-15 16-52.wav", item
a947a4e9-89b6-4368-bdb7-2c2a38b31425): the greeting, the pause line and the whole ending. Only the new lines (NEW) go in one request.

PARAS hold what people READ. Markup [display|spoken] gives the words the voice says; SAY adds the fixed spoken forms.
TAKE[id] = 'proof' for a banked paragraph (its words and times come from tools/parity-proof/stage/data.js)."""
import re

SAY = [('mtgtribe.com/parity', 'MTG tribe dot com slash parity'), ('2FA', 'two F A'), ('QR', 'Q R')]

PARAS = [
    ('hi', "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video."),
    ('welcome', "Well done on creating your Parity account. Now, before you add any funds, let's protect it with 2FA: two-factor authentication."),
    ('lock', "Think of it as a second lock on your door. Even if someone learns your password, they still need the code from your phone."),
    ('outline', "In this video, I'll show you how to connect Google Authenticator, enter your six-digit code, and save your backup codes."),
    ('pause', "Take your time. You can pause any step and follow along with me."),
    ('app', "Step [1.|one.] Download Google Authenticator. It's free on the App Store and Google Play."),
    ('login', "Step [2.|two.] Log in to Parity. When the 2FA pop-up appears, tap Set up 2FA."),
    ('email', "Step [3.|three.] Parity emails you a confirmation link. Open the email, and tap Confirm 2FA."),
    ('scan', "Step [4.|four.] Back on Parity, you'll see a QR code. Open Google Authenticator, tap the plus button, then Scan a QR code, and point your camera at it."),
    ('key', "Using the same phone? Tap Copy setup key instead. Then, in the app, tap Enter a setup key, paste it, and tap Add."),
    ('code', "Step [5.|five.] Your app now shows a six-digit code for Parity. It changes every thirty seconds, so always use the newest one. Type it into Parity, and it's checked as soon as you enter the sixth digit."),
    ('backup', "Step [6.|six.] Save your eight backup codes somewhere safe. Think of them as the spare key to your house: if you ever lose or change your phone, they get you back in. Each code works only once."),
    ('finish', "Tick I saved these codes, and tap Finish."),
    ('done', "Done! 2FA is now on for your withdrawals."),
    ('loginopt', "For extra security, you can also use 2FA every time you log in. It's optional, and you can turn it off any time."),
    ('habits', "Two smart habits: never share your codes with anyone, and keep your backup codes away from your phone."),
    ('recap', "Let's recap. In this video, you learned how to connect Google Authenticator, enter your six-digit code, and save your backup codes."),
    ('cta', "Questions? Message me on WhatsApp, from mtgtribe.com/parity."),
    ('share', "This video is for every team, so feel free to share it."),
    ('teach', "We learn best when we teach others."),
    ('pays', "It pays to pay attention, and take action."),
    ('nfa', "This is education, not financial advice, so always do your own research."),
    ('bye', "Thank you for watching to the end. You are the best. I'm MTG, Your Digital Architect, and I'll see you in the next one."),
]
BANKED = {'hi', 'pause', 'cta', 'share', 'teach', 'pays', 'nfa', 'bye'}
TAKE = {k: ('proof' if k in BANKED else 'new') for k, _ in PARAS}
NEW = [(k, t) for k, t in PARAS if TAKE[k] == 'new']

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
