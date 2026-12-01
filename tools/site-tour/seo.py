"""Puts the site tour's duration, structured data and video sitemap entry on mtgtribe.com/dashboard/ (run again after any re-render).

  python3 tools/site-tour/seo.py SECONDS UPLOAD_DATE        e.g. 263.4 2026-12-03

Writes: the VideoObject in the dashboard's JSON-LD (@id .../dashboard/#tour, full date, time and zone), the duration shown on the
cover and in the pop-up (MTGV), and the <video:video> in sitemap-home.xml under /dashboard/."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
secs = round(float(sys.argv[1])); day = sys.argv[2]
mmss = f'{secs // 60}:{secs % 60:02d}'
NAME = 'How to use the MTG TRIBE website: a tap by tap tour'
DESC = ('MTG shows you around mtgtribe.com, tap by tap: the home page and its bottom bar, the Up and Down buttons, the dashboard, '
        'the menu, the income streams ranked from #1 (they change over time), live prices, the Tribe Path, tutorials, tools, '
        'and how to message him and follow him on TikTok, YouTube, Facebook, Telegram and the WhatsApp group.')
U = 'https://mtgtribe.com'
VO = {'@type': 'VideoObject', '@id': f'{U}/dashboard/#tour', 'name': NAME, 'description': DESC,
      'thumbnailUrl': [f'{U}/dashboard/img/mtg-tribe-site-tour-cover-1280.jpg', f'{U}/dashboard/img/mtg-tribe-site-tour-poster.jpg'],
      'uploadDate': f'{day}T00:00:00+02:00', 'duration': f'PT{secs // 60}M{secs % 60}S',
      'contentUrl': f'{U}/dashboard/media/mtg-tribe-site-tour.mp4', 'inLanguage': 'en-ZA', 'isFamilyFriendly': True,
      'author': {'@id': f'{U}/altruva/#mtg'}, 'isPartOf': {'@id': f'{U}/dashboard/#webpage'}}

p = ROOT / 'dashboard/index.html'; s = p.read_text()
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
ld = json.loads(m.group(1)); g = [n for n in ld['@graph'] if n.get('@id') != VO['@id']]
g.insert(1, VO); ld['@graph'] = g
s = s[:m.start(1)] + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]
s = re.sub(r'(<span data-tour-d>)[0-9:]+(</span>)', rf'\g<1>{mmss}\g<2>', s)
s = re.sub(r'("tour":\{[^}]*?"d":")[0-9:]+(")', rf'\g<1>{mmss}\g<2>', s)
p.write_text(s)

sm = ROOT / 'sitemap-home.xml'; x = sm.read_text()
VX = (f'<video:video><video:thumbnail_loc>{U}/dashboard/img/mtg-tribe-site-tour-cover-1280.jpg</video:thumbnail_loc>'
      f'<video:title>{NAME}</video:title><video:description>{DESC}</video:description>'
      f'<video:content_loc>{U}/dashboard/media/mtg-tribe-site-tour.mp4</video:content_loc><video:duration>{secs}</video:duration>'
      f'<video:publication_date>{day}T00:00:00+02:00</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>')
i = x.index(f'<url><loc>{U}/dashboard/</loc>'); j = x.index('</url>', i)
entry = re.sub(r'<video:video>.*?</video:video>', '', x[i:j], flags=re.S)
x = x[:i] + entry + VX + x[j:]
sm.write_text(x)
print('tour', mmss, secs, 's; uploadDate', VO['uploadDate'])
