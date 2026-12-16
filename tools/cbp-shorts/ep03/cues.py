"""Episode 3 captions and sounds: how spoken words show, which words light up, and where the four signature sounds land
(spec "para:word", "para:word#n", "+0.3" for an offset, "^para" for the whoosh before a scene)."""
SHOW = {'prenet': 'PRENET', 'clickbaitpays': 'ClickBaitPays', 'stockfell': 'stokvel', 'mlm': 'MLM', 'parity': 'Parity'}
KEY = {'luck', 'many', 'see', 'fishing', 'pond', 'lake', 'chance', 'lines', 'click', 'join', 'normal', 'real', 'chances', 'link',
       'clickbaitpays', 'login', 'sleep', 'income', 'stream', 'paid', 'referrals', 'seen', 'win', 'bite', 'eyes', 'everything',
       'videos', 'calculators', 'copy', 'button', 'ad', 'time', 'staggering', 'level', 'budget', 'water'}
TOKENS = [(['clickbait', 'pays', 'us', 'dot', 'com'], 'clickbaitpaysus.com', 'url'),
          (['move', 'mint'], 'MoveMint', ''), (['jet', 'up'], 'JetUP', ''), (['bellver', 'cards'], 'Bellver Cards', ''),
          (['aureus', 'alliance'], 'Aureus Alliance', '')]
SFX = {
    'whoosh': ['^fish', '^odds', '^who', '^engine', '^streams', '^honest', '^tease', '^copy', '^quote', '^cta'],
    'pop': ['hook:luck', 'hook:many', 'fish:many', 'fish:chance', 'odds:more', 'who:link', 'engine:clickbaitpays', 'engine:login', 'engine:sleep',
            'streams:win', 'streams:win#2', 'streams:win#3', 'honest:more', 'tease:everything', 'tease:clickbait', 'copy:copy', 'quote:ad', 'quote:person',
            'quote:time', 'cta:seen', 'cta:clickbait'],
    'tick': ['fish:one', 'fish:wait', 'odds:sees', 'odds:click', 'odds:join', 'odds:normal', 'who:prenet', 'who:parity', 'who:bellver', 'who:move', 'who:jet',
             'who:aureus', 'who:network', 'who:mlm', 'who:digital', 'who:stockfell', 'who:smart', 'who:own', 'engine:real',
             'streams:view', 'streams:referrals', 'streams:seen', 'tease:budget', 'tease:login', 'tease:staggering', 'tease:step', 'tease:calculators', 'copy:button'],
    'click': ['hook:why', 'cta:got'],
}
