"""MTG live quotes Worker (12 Dec 2026): python3 tools/quotes/deploy.py [worker|domain|test]
worker: upload worker.js as the Worker `mtgtribe-quotes` on the Mtglegacyai account.
domain: point quotes.mtgtribe.com at it (an originless proxied AAAA record and a route, like preview.mtgtribe.com).
test:   ask the live Worker for a few prices.
The API token is the one saved on MTG's Default cloud environment (the proxy adds it)."""
import hashlib, json, sys, urllib.request
from pathlib import Path

API = 'https://api.cloudflare.com/client/v4'
ACCOUNT, ZONE, NAME, HOST = '8d9ff9dc58dffd8b2e6c4cf78df823f3', 'a3af20362333d2fee2da2a568225d697', 'mtgtribe-quotes', 'quotes.mtgtribe.com'


def call(method, url, data=None, ctype='application/json'):
    if isinstance(data, (dict, list)): data = json.dumps(data).encode()
    req = urllib.request.Request(url, data=data, method=method, headers={'Content-Type': ctype} if data is not None else {})
    try:
        with urllib.request.urlopen(req, timeout=120) as r: body = r.read()
    except urllib.error.HTTPError as e: body = e.read()
    try: return json.loads(body)
    except Exception: return {'success': False, 'raw': body[:300]}


step = sys.argv[1] if len(sys.argv) > 1 else 'test'
if step == 'worker':
    code = (Path(__file__).parent / 'worker.js').read_text()
    meta = {'main_module': 'worker.js', 'compatibility_date': '2026-11-01'}
    b = 'q' + hashlib.md5(code.encode()).hexdigest()
    body = (f'--{b}\r\nContent-Disposition: form-data; name="metadata"\r\nContent-Type: application/json\r\n\r\n{json.dumps(meta)}\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="worker.js"; filename="worker.js"\r\nContent-Type: application/javascript+module\r\n\r\n{code}\r\n--{b}--\r\n').encode()
    r = call('PUT', f'{API}/accounts/{ACCOUNT}/workers/scripts/{NAME}', body, f'multipart/form-data; boundary={b}')
    print('worker', NAME, 'uploaded' if r.get('success') else r.get('errors') or r)
elif step == 'domain':
    have = call('GET', f'{API}/zones/{ZONE}/dns_records?name={HOST}').get('result') or []
    if not have:
        r = call('POST', f'{API}/zones/{ZONE}/dns_records', {'type': 'AAAA', 'name': HOST, 'content': '100::', 'proxied': True,
                 'comment': 'live prices for mtgtribe.com/cryptostocks (Worker mtgtribe-quotes)'})
        print('dns', HOST, 'added' if r.get('success') else r.get('errors'))
    else: print('dns ok', HOST)
    routes = {x['pattern']: x for x in call('GET', f'{API}/zones/{ZONE}/workers/routes').get('result') or []}
    if f'{HOST}/*' not in routes:
        r = call('POST', f'{API}/zones/{ZONE}/workers/routes', {'pattern': f'{HOST}/*', 'script': NAME})
        print('route', f'{HOST}/*', 'added' if r.get('success') else r.get('errors'))
    else: print('route ok', f'{HOST}/*')
else:
    req = urllib.request.Request(f'https://{HOST}/quotes?s=BTC-USD,WYFI,3350.T,BAC.JO,ZAR=X', headers={'Origin': 'https://mtgtribe.com', 'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) Chrome/131.0'})
    with urllib.request.urlopen(req, timeout=30) as r: print(r.status, r.headers.get('X-Cache'), r.read()[:600])
