"""PRENET short 1 captions and sounds: how spoken words show, which words light up, and where the four signature sounds land
(spec "para:word", "para:word#n", "+0.3" for an offset, "^para" for the whoosh before a scene)."""
SHOW = {'prenet': 'PRENET', 'prenets': "PRENET's", 'nex': 'NEX', 'auriva': 'AURIVA', 'paios': 'PAIOS', 'ai': 'AI', 'fourteen': '14',
        'eleven': '11', 'mtg': 'MTG', 'optin': 'opt-in', 'prelaunch': 'pre-launch', 'signup': 'sign-up'}
KEY = {'launches', 'back', 'line', 'before', 'free', 'fourteen', 'countries', 'single', 'launched', 'zero', 'gone', 'flips', 'once', 'opt',
       'mirroring', 'starting', 'four', 'structures', 'invited', 'sleeping', 'giants', 'asleep', 'grow', 'wake', 'studio', 'phone', 'wraps',
       'health', 'nobody', 'eleven', 'buy', 'optin', 'moves', 'spillover', 'legit', 'place', 'prelaunch', 'surprises', 'everything', 'matrix',
       'unilevel', 'binary', 'songs', 'videos', 'logos', 'campaigns', 'skip', 'fits', 'first', 'next', 'build', 'connect', 'claim'}
TOKENS = [(['mtg', 'tribe', 'dot', 'com', 'slash', 'prenet'], 'mtgtribe.com/prenet', 'url'),
          (['one', 'hundred', 'thousand'], '100,000', 'k'), (['two', 'hundred', 'and', 'twentynine'], '229', 'k'),
          (['sixtyfour', 'thousand', 'eight', 'hundred', 'and', 'sixtythree'], '64,863', 'k'),
          (['nex', 'generation', 'systems'], 'NEX Generation Systems', 'k'), (['global', 'line'], 'Global Line', 'k')]
SFX = {
    'whoosh': ['^flipq', '^what', '^zero', '^mirror', '^four', '^giants', '^phases', '^me', '^optin', '^honest', '^tease', '^quote', '^cta'],
    'pop': ['hook:back', 'flipq:free', 'what:hundred', 'what:single', 'zero:gone', 'mirror:mirroring', 'four:signup', 'four:invited', 'giants:giants',
            'phases:studio', 'phases:nobody', 'me:sixtyfour', 'optin:optin', 'honest:free', 'tease:mtg', 'quote:connect', 'cta:mtg'],
    'tick': ['what:fourteen', 'what:two', 'zero:company', 'zero:link', 'zero:team', 'mirror:opt', 'four:matrix', 'four:global', 'four:unilevel',
             'four:binary', 'giants:asleep', 'giants:grow', 'giants:wake', 'phases:phase', 'phases:phase#2', 'phases:phase#3', 'phases:phase#4',
             'me:eleven', 'optin:fits', 'optin:skip', 'honest:moves', 'tease:spillover', 'tease:fills', 'tease:wakes', 'tease:legit'],
    'click': ['flipq:place', 'cta:claim'],
}
