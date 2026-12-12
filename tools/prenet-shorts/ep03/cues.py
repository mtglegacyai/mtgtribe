"""PRENET short 3 v2 "Late Again?" captions and sounds (see ep01/cues.py for the spec)."""
SHOW = {'prenet': 'PRENET', 'three': '3', 'sixty': '60', 'twenty': '20', 'one': '1'}
KEY = {'big', 'first', 'seats', 'gone', 'front', 'full', 'earlier', 'early', 'once', 'free', 'community', 'launch', 'bus', 'seat', 'back',
       'saved', 'order', 'behind', 'stops', 'run', 'growing', 'today', 'nearly', 'nobody', 'reserved', 'later', 'hour', 'front', 'prelaunch',
       'open', 'card', 'nothing', 'everything', 'choice', 'wait', 'claim', 'place', 'now'}
TOKENS = [(['mtg', 'tribe', 'dot', 'com', 'slash', 'prenet'], 'mtgtribe.com/prenet', 'url'),
          (['one', 'hundred', 'and', 'fifteen', 'thousand'], '115,000', 'k'),
          (['one', 'hundred', 'and', 'twentythree', 'thousand'], '123,000', 'k'),
          (['eight', 'thousand'], '8,000', 'k'), (['sixty', 'seconds'], '60 seconds', 'k'), (['twenty', 'seconds'], '20 seconds', 'k')]
SFX = {
    'whoosh': ['^pain', '^promise', '^what', '^bus', '^line', '^stop', '^proof', '^fomo', '^now', '^easy', '^loop', '^cta'],
    'pop': ['hook:big', 'promise:early', 'what:bus', 'bus:seat', 'line:saved', 'stop:growing', 'proof:today', 'proof:nearly', 'fomo:reserved',
            'now:prelaunch', 'now:once', 'loop:mtg', 'cta:front', 'cta:claim', 'cta:mtg'],
    'tick': ['pain:gone', 'pain:full', 'pain:earlier', 'what:free', 'what:launch', 'bus:back', 'line:order', 'stop:out', 'proof:three',
             'fomo:later', 'fomo:hour', 'now:open', 'easy:free', 'easy:card', 'easy:nothing', 'easy:twenty', 'loop:first', 'loop:already', 'cta:back'],
    'click': ['line:register', 'cta:wait'],
}
