"""Episode 1 captions and sounds: how spoken words show, which words light up, and where the four signature sounds land
(spec "para:word", "para:word#n", "+0.3" for an offset, "^para" for the whoosh before a scene)."""
SHOW = {'prenet': 'PRENET', 'clickbaitpays': 'ClickBaitPays', 'stockfell': 'stokvel', 'leeds': 'leads', 'mlm': 'MLM', 'tiktok': 'TikTok', 'seven': '7'}
KEY = {'secret', 'business', 'traffic', 'eyeballs', 'person', 'leeds', 'signups', 'link', 'live', 'ends', 'clickbaitpays', 'sleep',
       'travel', 'love', 'income', 'stream', 'paid', 'referrals', 'seen', 'win', 'never', 'sleeps', 'everything', 'videos', 'calculators',
       'copy', 'button', 'ad', 'time', 'seven'}
TOKENS = [(['clickbait', 'pays', 'us', 'dot', 'com'], 'clickbaitpaysus.com', 'url'), (['twentyfour', 'seven'], '24/7', 'k'),
          (['move', 'mint'], 'MoveMint', ''), (['jet', 'up'], 'JetUP', ''), (['bellver', 'cards'], 'Bellver Cards', ''),
          (['aureus', 'alliance'], 'Aureus Alliance', ''), (['bitcoin', 'wealth'], 'Bitcoin Wealth', '')]
SFX = {
    'whoosh': ['^traffic', '^who', '^live', '^engine', '^streams', '^honest', '^tease', '^copy', '^quote', '^cta'],
    'pop': ['hook:secret', 'traffic:eyeballs', 'traffic:leeds', 'traffic:signups', 'who:link', 'live:ends', 'engine:clickbaitpays', 'engine:twentyfour',
            'streams:win', 'streams:win#2', 'streams:win#3', 'honest:never', 'tease:many', 'tease:clickbait', 'copy:copy', 'quote:ad', 'quote:person',
            'quote:time', 'cta:seen', 'cta:clickbait'],
    'tick': ['traffic:click', 'who:bellver', 'who:prenet', 'who:move', 'who:bitcoin', 'who:jet', 'who:aureus', 'who:network', 'who:mlm', 'who:digital',
             'who:stockfell', 'who:smart', 'who:own', 'engine:sleep', 'engine:travel', 'engine:love', 'streams:view', 'streams:referrals', 'streams:seen',
             'tease:campaigns', 'tease:login', 'tease:staggering', 'tease:seven', 'tease:videos', 'tease:calculators', 'copy:button'],
    'click': ['live:going', 'cta:got'],
}
