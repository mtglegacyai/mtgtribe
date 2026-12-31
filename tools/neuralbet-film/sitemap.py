#!/usr/bin/env python3
"""python3 tools/neuralbet-film/sitemap.py : writes each filmed page's video into sitemap-home.xml (after encode.py and build.py; safe to run again)"""
import html, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); M = 'https://media.mtgtribe.com/neuralbet/media/'; e = html.escape
PAGES = {'what': ('what-is-neural-bet', 'what-is-neural-bet'), 'how': ('how-it-works', 'how-neural-bet-works'), 'team': ('founders', 'who-is-behind-neural-bet'), 'app': ('the-app', 'how-the-neural-bet-app-works'), 'track': ('daily-tracking', 'neural-bet-daily-tracking'), 'money': ('where-your-money-goes', 'where-your-money-goes-in-neural-bet'), 'io': ('deposits-and-withdrawals', 'how-neural-bet-deposits-and-withdrawals-work')}     # page: its address, the name of its film
p = R + '/sitemap-home.xml'; s = open(p, encoding='utf-8').read()
for k, (slug, name) in PAGES.items():
    J = json.load(open(f'{R}/neuralbet/_build/voice/{k}.json')); F = json.load(open(f'{R}/neuralbet/_build/voice/{k}.film.json'))
    v = f'<video:video><video:thumbnail_loc>https://mtgtribe.com/neuralbet/img/{name}-explained-cover-1280.jpg</video:thumbnail_loc><video:title>{e(J["title"])}</video:title><video:description>{e(J["desc"])}</video:description><video:content_loc>{M}{F["wide"]["hd"]}</video:content_loc><video:duration>{round(J["end"])}</video:duration><video:publication_date>{J["up"]}</video:publication_date><video:family_friendly>yes</video:family_friendly><video:uploader info="https://mtgtribe.com/">MTG</video:uploader></video:video>'
    row = re.compile(rf'<url><loc>https://mtgtribe\.com/neuralbet/{slug}/</loc>.*?</url>'); assert len(row.findall(s)) == 1, slug
    def put(m):                                                                      # the film first; another video of the same page (the app's walkthrough) stays after it
        old = [x for x in re.findall(r'<video:video>.*?</video:video>', m[0]) if f'/{name}-explained' not in x]
        return re.sub(r'<video:video>.*?</video:video>', '', m[0])[:-6] + v + ''.join(old) + '</url>'
    s = row.sub(put, s)
open(p, 'w', encoding='utf-8').write(s); print('sitemap-home.xml', len(PAGES), 'films')
