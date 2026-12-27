"""Publishes main to mtgtribe.com on Cloudflare. Runs in GitHub Actions (.github/workflows/publish-cloudflare.yml) after every merge to main and
once a day as a self-check. It compares every file with the live bucket (MD5), sends what changed (pictures, styles and scripts first, pages after
them), removes what main no longer has, then checks everything again. Which files are the website: deploy.py (files(), the same list as before)."""
import concurrent.futures as cf, hashlib, json, os, sys, threading, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ['CF_REF'] = 'HEAD'
import deploy

URL, ROOT = 'https://publish.mtgtribe.com', os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
UA = {'User-Agent': 'mtgtribe-publish'}
_pass, _lock = {'t': 0}, threading.Lock()


def token():
    with _lock:
        if time.time() - _pass['t'] > 120:      # GitHub's pass lives about five minutes
            r = urllib.request.Request(os.environ['ACTIONS_ID_TOKEN_REQUEST_URL'] + '&audience=mtgtribe-publish', headers={'Authorization': 'Bearer ' + os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']})
            _pass.update(v=json.load(urllib.request.urlopen(r, timeout=30))['value'], t=time.time())
        return _pass['v']


def call(method, path, data=None, head={}):
    for i in range(4):
        try:
            r = urllib.request.Request(URL + path, data=data, method=method, headers={**UA, **head, 'Authorization': 'Bearer ' + token()})
            return json.load(urllib.request.urlopen(r, timeout=120))
        except Exception as e:
            if i == 3: raise SystemExit(f'STOPPED: {method} {path}: {e}')
            time.sleep(2 ** i * 2)


def stored():
    have, cur = {}, ''
    while True:
        r = call('GET', '/list?cursor=' + urllib.parse.quote(cur or '')); have.update(r['files']); cur = r['cursor']
        if not cur: return {k: v for k, v in have.items() if k != '.publish/version'}


def read(k):
    b = open(os.path.join(ROOT, k.removeprefix(deploy.GZ)), 'rb').read()
    return deploy.pack(b) if k.startswith(deploy.GZ) else b

def key(k): return '/f/' + urllib.parse.quote(k)
def put(k): b = read(k); call('PUT', key(k), b, {'x-md5': hashlib.md5(b).hexdigest(), 'Content-Type': 'application/octet-stream'})


def main():
    want = {k: hashlib.md5(read(k)).hexdigest() for k in deploy.with_gz(deploy.files(ROOT, deploy.SITES['mtglive']['exclude']))}
    have = stored(); todo = [k for k in want if have.get(k) != want[k]]; gone = [k for k in have if k not in want]
    print(f'{len(want)} files on main, {len(todo)} to send, {len(gone)} to remove')
    if have and (len(want) < 500 or len(gone) > 0.3 * len(have)): sys.exit('STOPPED: this would remove a large part of the website. Nothing was changed.')
    with cf.ThreadPoolExecutor(6) as ex:
        list(ex.map(put, [k for k in todo if not k.endswith('.html')])); list(ex.map(put, [k for k in todo if k.endswith('.html')]))
        list(ex.map(lambda k: call('DELETE', key(k)), gone))
    if todo or gone:
        v = str(int(time.time())).encode(); call('PUT', key('.publish/version'), v, {'x-md5': hashlib.md5(v).hexdigest()})
    after = stored(); bad = [k for k in want if after.get(k) != want[k]] + [k for k in after if k not in want]
    print('checked: every file matches main' if not bad else f'STOPPED: {len(bad)} files differ: {bad[:5]}')
    for k in (todo + ['removed ' + g for g in gone])[:60]: print(' ', k)
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
