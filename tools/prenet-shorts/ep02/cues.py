"""PRENET short 2 captions and sounds (see ep01/cues.py for the spec)."""
SHOW = {'prenet': 'PRENET', 'mtg': 'MTG', 'four': '4', 'thirteen': '13', 'seventeen': '17', 'five': '5', 'one': '1', 'three': '3'}
KEY = {'promoted', 'boss', 'interview', 'thing', 'leader', 'four', 'thirteen', 'fusor', 'starter', 'builder', 'seventeen', 'straight', 'today',
       'free', 'before', 'recognition', 'single', 'six', 'diamond', 'five', 'titan', 'supreme', 'architect', 'legend', 'apex', 'ranks', 'careers',
       'everyone', 'sooner', 'climb', 'build', 'connect', 'claim', 'place', 'community', 'next'}
TOKENS = [(['mtg', 'tribe', 'dot', 'com', 'slash', 'prenet'], 'mtgtribe.com/prenet', 'url'),
          (['eightyfive', 'thousand', 'four', 'hundred', 'and', 'forty'], '85,440', 'k'),
          (['ninetytwo', 'thousand'], '92,000', 'k'), (['one', 'hundred', 'and', 'fifteen', 'thousand'], '115,000', 'k'),
          (['five', 'thousand'], '5,000', 'k'), (['back', 'office'], 'back office', 'k')]
SFX = {
    'whoosh': ['^rank', '^climb', '^proof', '^what', '^me', '^growth', '^next', '^tease', '^early', '^quote', '^cta'],
    'pop': ['hook:promoted', 'rank:leader', 'climb:leader', 'proof:straight', 'what:recognition', 'me:eightyfive', 'me:five', 'growth:fifteen',
            'next:diamond', 'next:apex', 'tease:mtg', 'early:everyone', 'early:climb', 'quote:connect', 'cta:mtg'],
    'tick': ['hook:boss', 'hook:interview', 'hook:thing', 'rank:four', 'climb:fusor', 'climb:starter', 'climb:builder', 'climb:seventeen',
             'what:free', 'what:before', 'me:single', 'growth:ninetytwo', 'next:titan', 'next:supreme', 'next:architect', 'next:legend',
             'tease:thirteen', 'tease:three', 'early:seventeen'],
    'click': ['proof:today', 'cta:claim'],
}
