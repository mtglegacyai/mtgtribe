"""Shot list for the PRENET dashboard walkthrough: which seconds of MTG's recording (12 Dec 2026, 1272 x 648, 25 fps) play under
each paragraph, where the camera looks (cx, cy, w in recording pixels; the height follows the screen's shape), the gold boxes
(HL: cue word, box in recording pixels) and the step titles. Privacy: BLUR lists every place a name or a private detail shows
(the live ticker, the sponsor, the tree usernames, the hover link bar); the Telegram pop-up (121.9 to 124.3 s), the MoveMint
pop-up (about 278 to 283 s), the leaderboard names (342 to 352 s) and the recorder widget (before 1 s) are never used."""

PAGE = (0, 68, 1272, 648)          # the web page inside the browser window (no tabs, no address bar)
FULL = (636, 358, 1272)

# para id: title, [(src_from, src_to, rect_start, rect_end)], [(cue word, (x0, y0, x1, y1))]
SHOTS = {
 'hi':        (None, [(2.5, 2.5, FULL, FULL)], []),
 'welcome':   (None, [(2.5, 2.5, FULL, FULL)], []),
 'outline':   (None, [(2.5, 2.5, FULL, FULL)], []),
 'login':     ('Log In', [(1.2, 1.2, FULL, FULL)], []),
 'count':     ('Members Worldwide', [(13.5, 18.5, FULL, (470, 215, 700))], [('worldwide', (285, 80, 400, 128))]),
 'live':      ('New Members, Live', [(18.5, 23.5, (470, 215, 700), (760, 215, 1000))], [('live', (300, 160, 1225, 200))]),
 'menu':      ('The Menu', [(1.2, 5.0, FULL, (330, 380, 660))], [('Dashboard', (10, 245, 226, 286))]),
 'structs':   ('Your 4 Structures', [(42.6, 47.5, (760, 420, 1000), (760, 420, 1000))], [('OneLine', (300, 380, 1215, 648))]),
 'oneline':   ('OneLine: Joined After You', [(49.0, 61.0, (760, 400, 1000), (540, 360, 620))],
               [('ninety', (600, 305, 748, 352)), ('twenty', (318, 360, 560, 380))]),
 'view':      ('View Structure', [(70.0, 77.5, (640, 380, 900), (640, 380, 900))], [('View', (615, 395, 735, 420))]),
 'link':      ('Your Referral Link', [(92.0, 96.8, (760, 470, 1000), (760, 470, 1000))], [('Copy', (1103, 432, 1222, 474))]),
 'side':      ('Left, Right Or Automatic', [(96.8, 98.0, (760, 470, 1000), (720, 500, 760))], [('left', (598, 497, 858, 535))]),
 'webinars':  ('Live With PRENET', [(104.0, 112.0, (760, 470, 1000), (760, 470, 1000))], [('Live', (300, 290, 520, 345))]),
 'join':      ('Find Your Language, Tap Join', [(112.0, 121.6, (760, 440, 1000), (760, 440, 1000))], [('Join', (300, 535, 1220, 580))]),
 'world':     ('232 Countries', [(136.0, 140.0, (760, 420, 1100), (760, 420, 1100)), (158.5, 163.0, (760, 430, 1000), (760, 430, 1000))],
               [('two', (615, 360, 901, 445))]),
 'sa':        ('Partners Per Country', [(166.0, 170.0, (760, 330, 920), (760, 330, 920))], [('South', (627, 298, 907, 326))]),
 'career':    ('Career & Ranks', [(174.0, 178.5, (760, 480, 1000), (760, 480, 1000)), (189.4, 190.8, (760, 380, 1000), (760, 380, 1000))],
               [('goal', (1003, 340, 1218, 422))]),
 'start':     ('Getting Started', [(205.0, 212.0, (760, 430, 1000), (760, 470, 1000))], [('register', (300, 455, 1220, 560))]),
 'principle': ('The Principle', [(224.0, 229.5, (760, 440, 1000), (760, 440, 1000))], [('Nex', (330, 580, 1190, 646))]),
 'profile':   ('Profile: Share And QR Code', [(269.6, 270.6, (640, 420, 900), (520, 420, 700))],
               [('buttons', (326, 425, 566, 465)), ('QR', (528, 425, 566, 465))]),
 'network':   ('Network Trees', [(303.2, 305.6, (330, 420, 660), (330, 420, 660)), (331.0, 336.0, (760, 380, 1000), (760, 380, 1000))], []),
 'leader':    ('Leaderboard By Country', [(366.0, 371.5, (760, 380, 1000), (760, 380, 1000))], [('Country', (461, 322, 603, 435))]),
 'tools':     ('Tools: Presentations', [(401.0, 405.0, (330, 420, 660), (330, 420, 660)), (409.0, 414.0, (760, 400, 1080), (760, 400, 1080))],
               [('Presentations', (60, 488, 228, 518))]),
 'future':    ('Future Businesses', [(447.5, 452.0, (330, 420, 660), (330, 420, 660))], [('opt', (30, 415, 245, 560))]),
 'recap':     (None, [(162.0, 162.0, FULL, FULL)], []),
 'cta':       (None, [('capture', 0, FULL, FULL)], []),
 'group':     (None, [('capture', 0, FULL, FULL)], []),
 'teach':     (None, [], []), 'pays': (None, [], []), 'nfa': (None, [], []), 'bye': (None, [], []),
}

# Privacy: (src_from, src_to, (x0, y0, x1, y1)) in recording pixels, blurred before anything else
BLUR = [
    (0, 40, (505, 160, 1230, 200)),        # names in the live ticker
    (0, 9999, (0, 630, 440, 648), 'bar'),  # the link bar a hover shows at the bottom left (only when it is there: light pixels)
    (262, 274, (780, 545, 1235, 648)),     # the sponsor's name and photo
    (326, 340, (270, 150, 1262, 505)),     # usernames in the Binary tree
]
