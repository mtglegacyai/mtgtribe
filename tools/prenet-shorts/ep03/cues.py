"""PRENET short 3 captions and sounds (see ep01/cues.py for the spec)."""
SHOW = {'prenet': 'PRENET', 'prenets': "PRENET's", 'mtg': 'MTG', 'three': '3', 'twenty': '20', 'one': '1', 'two': '2'}
KEY = {'free', 'catch', 'three', 'pay', 'no', 'card', 'starter', 'nothing', 'give', 'name', 'email', 'whatsapp', 'twenty', 'seconds',
       'tap', 'claim', 'boxes', 'in', 'sponsor', 'own', 'real', 'wait', 'thousands', 'before', 'already', 'single', 'building', 'first',
       'everything', 'build', 'connect', 'next', 'choice', 'now', 'place'}
TOKENS = [(['mtg', 'tribe', 'dot', 'com', 'slash', 'prenet'], 'mtgtribe.com/prenet', 'url'),
          (['one', 'hundred', 'and', 'fifteen', 'thousand'], '115,000', 'k'), (['five', 'thousand'], '5,000', 'k'),
          (['twenty', 'seconds'], '20 seconds', 'k'), (['claim', 'my', 'free', 'place'], 'Claim My Free Place', 'k')]
SFX = {
    'whoosh': ['^trust', '^q1', '^q2', '^q3', '^flow', '^turn', '^proof', '^loop', '^quote', '^cta'],
    'pop': ['hook:free', 'hook:catch', 'q1:no', 'q1:free', 'q2:twenty', 'q3:watch', 'flow:in#2', 'flow:sponsor', 'turn:thousands',
            'proof:one', 'proof:five', 'loop:mtg', 'quote:connect', 'cta:choice', 'cta:mtg'],
    'tick': ['trust:three', 'q1:card', 'q1:starter', 'q1:nothing', 'q2:name', 'q2:email', 'q2:whatsapp', 'flow:fill', 'turn:wait',
             'loop:building', 'loop:first', 'cta:twenty'],
    'click': ['flow:tap', 'flow:registration', 'cta:claim'],
}
