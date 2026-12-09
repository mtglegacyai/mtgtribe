"""Episode 2 captions and sounds: how spoken words show, which words light up, and where the four signature sounds land
(spec "para:word", "para:word#n", "+0.3" for an offset, "^para" for the whoosh before a scene)."""
SHOW = {'prenet': 'PRENET', 'clickbaitpays': 'ClickBaitPays', 'stockfell': 'stokvel', 'mlm': 'MLM', 'three': '3', 'seven': '7'}
KEY = {'same', 'traffic', 'problem', 'circle', 'fresh', 'eyes', 'new', 'quiet', 'busy', 'walk', 'link', 'clickbaitpays', 'street',
       'real', 'login', 'sleep', 'income', 'stream', 'paid', 'referrals', 'seen', 'win', 'chance', 'everything', 'videos',
       'calculators', 'copy', 'button', 'ad', 'time', 'staggering', 'level'}
TOKENS = [(['clickbait', 'pays', 'us', 'dot', 'com'], 'clickbaitpaysus.com', 'url'), (['twentyfour', 'seven'], '24/7', 'k'),
          (['move', 'mint'], 'MoveMint', ''), (['jet', 'up'], 'JetUP', ''), (['bellver', 'cards'], 'Bellver Cards', ''),
          (['aureus', 'alliance'], 'Aureus Alliance', ''), (['bitcoin', 'wealth'], 'Bitcoin Wealth', ''), (['maybe', 'later'], '"maybe later"', 'k')]
SFX = {
    'whoosh': ['^circle', '^shop', '^who', '^engine', '^streams', '^honest', '^tease', '^copy', '^quote', '^cta'],
    'pop': ['hook:50', 'hook:traffic', 'circle:fresh', 'shop:busy', 'shop:new', 'who:link', 'engine:clickbaitpays', 'engine:login', 'engine:twentyfour',
            'streams:win', 'streams:win#2', 'streams:win#3', 'honest:new', 'tease:everything', 'tease:clickbait', 'copy:copy', 'quote:ad', 'quote:person',
            'quote:time', 'cta:seen', 'cta:clickbait'],
    'tick': ['circle:people', 'circle:views', 'circle:maybe', 'shop:quiet', 'shop:three', 'who:bellver', 'who:prenet', 'who:move', 'who:bitcoin', 'who:jet',
             'who:aureus', 'who:network', 'who:mlm', 'who:digital', 'who:stockfell', 'who:smart', 'who:own', 'engine:real', 'engine:sleep',
             'streams:view', 'streams:referrals', 'streams:seen', 'tease:clicks', 'tease:login', 'tease:staggering', 'tease:step', 'tease:calculators', 'copy:button'],
    'click': ['hook:posting', 'cta:got'],
}
