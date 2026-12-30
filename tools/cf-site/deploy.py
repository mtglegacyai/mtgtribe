"""Hosts a guide's own domain on its own Cloudflare account, independent of GitHub Pages (3 Dec 2026).

  python3 tools/cf-site/deploy.py SITE dry        list what would be uploaded (changes nothing)
  python3 tools/cf-site/deploy.py SITE sync       upload the repo's files to the private R2 bucket (changed files only, removes old ones)
  python3 tools/cf-site/deploy.py SITE worker     upload worker.js with its bucket binding
  python3 tools/cf-site/deploy.py SITE routes     send APEX and www.APEX to the worker
  python3 tools/cf-site/deploy.py SITE forward-off / forward-on   switch the temporary forward to mtgtribe.com off (or back on)
  python3 tools/cf-site/deploy.py mtglive publisher   upload publish-worker.js at publish.mtgtribe.com (GitHub Actions sends main there: publish.py)
  python3 tools/cf-site/deploy.py SITE bucket / preview   create the private bucket / the private preview host (mtgtribe)
  SITE: bwp (bitcoinwealthpays.com), cbpus (clickbaitpaysus.com), mtglive (mtgtribe.com, the live website) or mtgtribe (preview.mtgtribe.com, private previews)

The files are the repo's main branch (git ls-tree origin/main; CF_REF=origin/<branch> publishes a branch), so run `git fetch` first. After every /bw or /cbp
build and its pull request, run `sync` for that site. The API token is the one saved on MTG's Default cloud environment."""
import concurrent.futures, gzip, hashlib, json, os, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path

API = 'https://api.cloudflare.com/client/v4'
SITES = {
    'bwp': dict(apex='bitcoinwealthpays.com', account='8d9ff9dc58dffd8b2e6c4cf78df823f3', zone='f09e5c5d6982cc93af3b10bba24b16a4',
                bucket='bitcoinwealthpays-site', worker='bitcoinwealthpays-site', repo='/home/user/bitcoinwealthpays'),
    'cbpus': dict(apex='clickbaitpaysus.com', account='b230d3c389ad52e95d275c1ede82d422', zone='fcc4509e7c648b15fecf69829971a0dc',
                  bucket='clickbaitpaysus-site', worker='clickbaitpaysus-site', repo='/home/user/clickbaitpays'),
    # mtgtribe.com (4 Dec 2026): GitHub Pages stays the live host; this is the private preview (preview.mtgtribe.com, never indexed)
    # and the standby copy that takes over with `routes` if GitHub ever fails. exclude = _config.yml's exclude list.
    'mtgtribe': dict(apex='mtgtribe.com', account='8d9ff9dc58dffd8b2e6c4cf78df823f3', zone='a3af20362333d2fee2da2a568225d697',
                     bucket='mtgtribe-site', worker='mtgtribe-site', repo='/home/user/mtgtribe', preview='preview.mtgtribe.com',
                     exclude=('tools/', 'jetup/media/', 'altruva/media/', 'mint/media/', 'cntn/media/', 'parity/media/', 'neuralbet/media/', 'private-alpha/media/', 'Gemfile', 'node_modules/', 'vendor/')),
}
# mtgtribe.com itself, served by Cloudflare (27 Dec 2026). Its own bucket and Worker, so a private preview (the bucket above) can never reach visitors.
# publish.py fills it from main after every merge (GitHub Actions); `sync` here is only for repairs and always publishes main.
SITES['mtglive'] = {**{k: v for k, v in SITES['mtgtribe'].items() if k != 'preview'}, 'bucket': 'mtgtribe-live', 'worker': 'mtgtribe-live', 'fallback': True, 'live': True}
SKIP = {'CNAME', 'README.md', 'LICENSE'}
# What to publish: the repo's main branch, or CF_REF=origin/<branch> while the MusaTheGiant account is offline and pull requests
# cannot be merged there (4 Dec 2026). Always run `dry` first: it must say 0 to remove unless files really go.
REF = __import__('os').environ.get('CF_REF', 'origin/main')


def call(method, url, data=None, ctype='application/json'):
    if isinstance(data, (dict, list)): data = json.dumps(data).encode()
    req = urllib.request.Request(url, data=data, method=method, headers={'Content-Type': ctype} if data is not None else {})
    try:
        with urllib.request.urlopen(req, timeout=120) as r: body = r.read()
    except urllib.error.HTTPError as e: body = e.read()
    try: j = json.loads(body)
    except Exception: return {'success': False, 'raw': body[:300]}
    return j


def files(repo, exclude=()):
    out = subprocess.run(['git', '-C', repo, 'ls-tree', '-r', '-z', REF], capture_output=True, check=True).stdout.split(b'\0')
    res = {}
    for line in filter(None, out):
        meta, path = line.split(b'\t', 1); path = path.decode()
        if path in SKIP or any(seg.startswith(('.', '_')) for seg in path.split('/')): continue   # as GitHub Pages (Jekyll) leaves them out
        if any(path == e.rstrip('/') or path.startswith(e) for e in exclude): continue                 # the site's own _config.yml exclude
        res[path] = meta.split()[2].decode()
    return res


def blob(repo, sha): return subprocess.run(['git', '-C', repo, 'cat-file', 'blob', sha], capture_output=True, check=True).stdout


GZ = '.publish/gz/'                              # the live website keeps a gzip copy of every page for worker.js
def with_gz(want): return {**want, **{GZ + k: v for k, v in want.items() if k.endswith('.html')}}
def pack(data): return gzip.compress(data, 9, mtime=0)
def content(repo, k, sha): return pack(blob(repo, sha)) if k.startswith(GZ) else blob(repo, sha)


def stored(c):
    have, cur = {}, None
    while True:
        r = call('GET', f"{API}/accounts/{c['account']}/r2/buckets/{c['bucket']}/objects?per_page=1000" + (f'&cursor={cur}' if cur else ''))
        if not r.get('success'): sys.exit(f'cannot list the bucket: {r.get("errors") or r}')
        for o in r['result']: have[o['key']] = o.get('etag', '').strip('"')
        cur = (r.get('result_info') or {}).get('cursor')
        if not (r.get('result_info') or {}).get('is_truncated'): return have


def upload_worker(account, name, code, meta):
    b = 'cfsite' + hashlib.md5(code.encode()).hexdigest()
    body = (f'--{b}\r\nContent-Disposition: form-data; name="metadata"\r\nContent-Type: application/json\r\n\r\n{json.dumps(meta)}\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="worker.js"; filename="worker.js"\r\nContent-Type: application/javascript+module\r\n\r\n{code}\r\n--{b}--\r\n').encode()
    r = call('PUT', f"{API}/accounts/{account}/workers/scripts/{name}", body, f'multipart/form-data; boundary={b}')
    return 'uploaded' if r.get('success') else r.get('errors') or r


def host_route(c, host, worker, comment):         # a host with no server behind it: an originless proxied record and a route to the worker
    if not call('GET', f"{API}/zones/{c['zone']}/dns_records?name={host}").get('result'):
        r = call('POST', f"{API}/zones/{c['zone']}/dns_records", {'type': 'AAAA', 'name': host, 'content': '100::', 'proxied': True, 'comment': comment})
        print('dns', host, 'added' if r.get('success') else r.get('errors'))
    if f'{host}/*' in {x['pattern'] for x in call('GET', f"{API}/zones/{c['zone']}/workers/routes").get('result') or []}: print('route ok', f'{host}/*'); return
    r = call('POST', f"{API}/zones/{c['zone']}/workers/routes", {'pattern': f'{host}/*', 'script': worker})
    print('route', f'{host}/*', 'added' if r.get('success') else r.get('errors'))


def main():
    site, step = sys.argv[1], sys.argv[2]; c = SITES[site]
    if c.get('live') and REF != 'origin/main': sys.exit('mtglive is the live website: only main is published there. Private previews go to `mtgtribe`.')
    if site == 'mtgtribe' and step in ('routes', 'proxy-on', 'proxy-off'): sys.exit('`mtgtribe` is the private preview. The live website is `mtglive`.')
    if step in ('dry', 'sync'):
        want = files(c['repo'], c.get('exclude', ())); have = stored(c) if step == 'sync' else {}
        if c.get('live'): want = with_gz(want)
        todo = []
        for k, sha in sorted(want.items()):
            data = content(c['repo'], k, sha)
            if have.get(k) != hashlib.md5(data).hexdigest(): todo.append((k, data))
        keep = tuple(x for x in os.environ.get('CF_KEEP', '').split(',') if x)   # private preview folders MTG still opens, e.g. parity-remakes/
        gone = [k for k in have if k not in want and k != '.publish/version' and not (keep and k.startswith(keep))]
        print(f"{c['apex']}: {len(want)} files, {len(todo)} to upload, {len(gone)} to remove")
        if step == 'dry': return
        obj = lambda k: f"{API}/accounts/{c['account']}/r2/buckets/{c['bucket']}/objects/{urllib.parse.quote(k)}"
        def put(kd):
            for i in range(4):
                try: r = call('PUT', obj(kd[0]), kd[1], 'application/octet-stream')
                except OSError as e: r = {'errors': str(e)}
                if r.get('success'): return
                time.sleep(3 * 2 ** i)
            raise SystemExit(f'upload failed for {kd[0]}: {r.get("errors") or r}')
        with concurrent.futures.ThreadPoolExecutor(8) as ex:      # pictures, styles and scripts first, then the pages that use them
            list(ex.map(put, [x for x in todo if not x[0].endswith('.html')])); list(ex.map(put, [x for x in todo if x[0].endswith('.html')]))
        for k in gone: call('DELETE', obj(k))
        after = stored(c)
        bad = [k for k, sha in want.items() if after.get(k) != hashlib.md5(content(c['repo'], k, sha)).hexdigest()]
        if c.get('live') and (todo or gone):      # a new number: the edge cache of worker.js lets go of the old pages
            call('PUT', f"{API}/accounts/{c['account']}/r2/buckets/{c['bucket']}/objects/.publish/version", f'{int(time.time())}'.encode(), 'text/plain')
        print('checked against the bucket:', 'all files match' if not bad else f'{len(bad)} differ: {bad[:5]}')
        if bad: sys.exit(1)
    elif step == 'worker':
        code = (Path(__file__).parent / 'worker.js').read_text()
        meta = {'main_module': 'worker.js', 'compatibility_date': '2026-11-01',
                'bindings': [{'type': 'r2_bucket', 'name': 'SITE', 'bucket_name': c['bucket']}, {'type': 'plain_text', 'name': 'APEX', 'text': c['apex']}]}
        if c.get('preview'): meta['bindings'].append({'type': 'plain_text', 'name': 'PREVIEW', 'text': c['preview']})
        if c.get('fallback'): meta['bindings'].append({'type': 'plain_text', 'name': 'FALLBACK', 'text': c['apex']})
        if c.get('live'): meta['bindings'].append({'type': 'plain_text', 'name': 'CACHE', 'text': '1'})
        print('worker', c['worker'], upload_worker(c['account'], c['worker'], code, meta))
    elif step == 'publisher':                     # the Worker that GitHub Actions sends main's files to (publish-worker.js, publish.py)
        code = (Path(__file__).parent / 'publish-worker.js').read_text()
        print('worker', upload_worker(c['account'], 'mtgtribe-publish', code, {'main_module': 'worker.js', 'compatibility_date': '2026-11-01', 'bindings': [{'type': 'r2_bucket', 'name': 'SITE', 'bucket_name': c['bucket']}]}))
        host_route(c, 'publish.' + c['apex'], 'mtgtribe-publish', 'receives the website from GitHub Actions (Worker), signed runs of main only')
    elif step == 'routes':
        have = {x['pattern']: x for x in call('GET', f"{API}/zones/{c['zone']}/workers/routes").get('result') or []}
        for pat in (f"{c['apex']}/*", f"www.{c['apex']}/*"):
            if pat in have and have[pat].get('script') == c['worker']: print('route ok', pat); continue
            r = call('POST', f"{API}/zones/{c['zone']}/workers/routes", {'pattern': pat, 'script': c['worker'], 'request_limit_fail_open': bool(c.get('fallback'))})   # over the free daily limit: the old host answers
            print('route', pat, 'added' if r.get('success') else r.get('errors'))
    elif step == 'bucket':
        r = call('POST', f"{API}/accounts/{c['account']}/r2/buckets", {'name': c['bucket']})
        print('bucket', c['bucket'], 'created' if r.get('success') else r.get('errors'))
    elif step == 'preview':                       # the private preview host: an originless proxied record and a route to the worker
        host_route(c, c['preview'], c['worker'], 'private preview and standby copy of the site (Worker), never indexed')
    elif step in ('proxy-on', 'proxy-off'):       # the switch itself, after `routes`: the website records through Cloudflare (on) or straight to GitHub Pages (off)
        on = step == 'proxy-on'
        for x in call('GET', f"{API}/zones/{c['zone']}/dns_records?per_page=100").get('result') or []:
            if x['type'] not in ('A', 'AAAA', 'CNAME') or x['name'] not in (c['apex'], 'www.' + c['apex']): continue
            if x['proxied'] == on: print('already', x['name'], x['content']); continue
            r = call('PATCH', f"{API}/zones/{c['zone']}/dns_records/{x['id']}", {'proxied': on})
            print('proxied' if on else 'dns only', x['name'], x['content'], r.get('success'), r.get('errors') or '')
    elif step in ('forward-off', 'forward-on'):
        rs = [x for x in call('GET', f"{API}/zones/{c['zone']}/rulesets")['result'] if x['phase'] == 'http_request_dynamic_redirect']
        for s in rs:
            full = call('GET', f"{API}/zones/{c['zone']}/rulesets/{s['id']}")['result']
            for rule in full.get('rules', []):
                if 'mtgtribe.com' not in json.dumps(rule.get('action_parameters', {})): continue
                upd = {k: rule[k] for k in ('action', 'expression', 'description', 'action_parameters') if k in rule}
                upd['enabled'] = step == 'forward-on'
                r = call('PATCH', f"{API}/zones/{c['zone']}/rulesets/{s['id']}/rules/{rule['id']}", upd)
                print('forward', 'on' if upd['enabled'] else 'off', rule.get('description', '')[:60], r.get('success'), r.get('errors') or '')


if __name__ == '__main__':
    main()
