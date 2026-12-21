"""SEO audit of the built Parity pages: python3 seo.py REPO"""
import sys, os, re, json, glob, html
repo = sys.argv[1]
pages = [os.path.join(repo, 'parity/index.html'), os.path.join(repo, 'parity/videos/index.html')] + sorted(glob.glob(os.path.join(repo, 'parity/videos/*/index.html')))
sm = open(os.path.join(repo, 'sitemap-home.xml'), encoding='utf-8').read()
issues = []
def flag(p, m): issues.append((p, m))
titles, descs = {}, {}
for f in pages:
    h = open(f, encoding='utf-8').read(); rel = '/' + os.path.relpath(os.path.dirname(f), repo) + '/'
    t = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1))
    d = html.unescape((re.search(r'<meta name="description" content="(.*?)"', h) or [None, ''])[1])
    can = (re.search(r'<link rel="canonical" href="(.*?)"', h) or [None, ''])[1]
    rob = (re.search(r'<meta name="robots" content="(.*?)"', h) or [None, ''])[1]
    h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    h2 = re.findall(r'<h2[^>]*>(.*?)</h2>', h, re.S)
    og = dict(re.findall(r'<meta property="(og:[a-z:_]+)" content="(.*?)"', h))
    tw = dict(re.findall(r'<meta name="(twitter:[a-z:]+)" content="(.*?)"', h))
    imgs = re.findall(r'<img\b[^>]*>', h)
    noalt = [i for i in imgs if 'alt=' not in i]
    emptyalt = [i for i in imgs if re.search(r'alt=""', i)]
    nolazy = [i for i in imgs if 'loading=' not in i]
    nodim = [i for i in imgs if 'width=' not in i or 'height=' not in i]
    lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    types = []
    for l in lds:
        try:
            j = json.loads(l)
            g = j.get('@graph', [j])
            types += [x.get('@type') for x in g]
            for x in g:
                if x.get('@type') == 'VideoObject':
                    for k in ('name', 'description', 'thumbnailUrl', 'uploadDate', 'contentUrl', 'duration'):
                        if not x.get(k): flag(rel, f'VideoObject {x.get("name")} lacks {k}')
                    if not re.match(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d', x.get('uploadDate', '')): flag(rel, 'uploadDate not full: ' + str(x.get('uploadDate')))
                    for c in x.get('hasPart', []):
                        for k in ('name', 'startOffset', 'endOffset', 'url'):
                            if c.get(k) in (None, ''): flag(rel, f'Clip lacks {k}')
        except Exception as e:
            flag(rel, 'JSON-LD does not parse: ' + str(e))
    links = re.findall(r'<a\b[^>]*href="([^"]+)"', h)
    internal = sorted({l.split('#')[0].split('?')[0] for l in links if l.startswith('/') and not l.startswith('//')})
    ins = 'https://mtgtribe.com' + rel in sm
    print(f'\n{rel}\n  title ({len(t)}): {t}\n  desc ({len(d)}): {d}\n  canonical: {can}  robots: {rob}\n  h1: {[re.sub("<.*?>", "", x) for x in h1]}\n  h2 ({len(h2)}): {[re.sub("<.*?>", "", x)[:40] for x in h2][:14]}')
    print(f'  og:title {og.get("og:title")!r}\n  og:image {og.get("og:image")} alt {bool(og.get("og:image:alt"))} tw {tw.get("twitter:card")}\n  imgs {len(imgs)} (no alt {len(noalt)}, empty alt {len(emptyalt)}, no loading attr {len(nolazy)}, no size {len(nodim)})  ld types {types}\n  in sitemap {ins}  internal links {internal}')
    if len(t) > 62: flag(rel, f'title {len(t)} chars (Google shows about 60)')
    if not 110 <= len(d) <= 165: flag(rel, f'description {len(d)} chars')
    if len(h1) != 1: flag(rel, f'{len(h1)} h1')
    if t in titles: flag(rel, 'duplicate title with ' + titles[t])
    if d in descs: flag(rel, 'duplicate description with ' + descs[d])
    titles[t] = rel; descs[d] = rel
    if noalt: flag(rel, f'{len(noalt)} images without alt')
    if nodim: flag(rel, f'{len(nodim)} images without width/height')
    if not ins: flag(rel, 'not in sitemap')
    if can != 'https://mtgtribe.com' + rel: flag(rel, 'canonical ' + can)
    for k in ('og:title', 'og:description', 'og:image', 'og:url', 'og:image:alt'):
        if not og.get(k): flag(rel, 'missing ' + k)
print('\nISSUES')
for p, m in issues: print(' ', p, m)
print(len(issues), 'issues')
