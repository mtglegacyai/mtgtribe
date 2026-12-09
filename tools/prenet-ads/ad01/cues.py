"""PRENET ad 1 captions and sounds (spec as in tools/prenet-shorts/ep01/cues.py)."""
SHOW = {'prenet': 'PRENET', 'mtg': 'MTG', 'ai': 'AI', 'twenty': '20'}
KEY = {'early', 'long', 'already', 'free', 'thousands', 'every', 'community', 'first', 'projects', 'later', 'ai', 'everyone', 'behind', 'twenty',
       'claim', 'place', 'now'}
TOKENS = [(['mtg', 'tribe', 'dot', 'com', 'slash', 'prenet'], 'mtgtribe.com/prenet', 'url'),
          (['one', 'hundred', 'and', 'fifteen', 'thousand'], '115,000', 'k')]
SFX = {
    'whoosh': ['^proof', '^what', '^line', '^cta'],
    'pop': ['hook:long', 'proof:thousand', 'what:later', 'line:behind', 'cta:claim', 'cta:mtg'],
    'tick': ['proof:thousands', 'what:community', 'what:ai', 'line:lines', 'cta:free', 'cta:twenty'],
    'click': ['cta:now'],
}
