"""Upload a built site folder to its R2 bucket: new or changed files only (MD5), never deletes (client copies and old pages stay).
python3 r2patch.py ACCOUNT BUCKET FOLDER dry        list what would change
python3 r2patch.py ACCOUNT BUCKET FOLDER sync N     upload, only when exactly N files would change
Always use a NEW, empty folder holding only what this job changed, made from the live files. On 27 Dec 2026 a folder left from
15 Dec put 37 old pages back on bitcoinwealthpays.com for a few minutes: that is why sync asks for the number dry showed."""
import hashlib, json, os, sys, urllib.request, urllib.parse
API = 'https://api.cloudflare.com/client/v4'
acc, bucket, root, step = sys.argv[1:5]
SKIP = {'CNAME', 'README.md', 'LICENSE'}
def call(method, url, data=None, ctype='application/octet-stream'):
    req = urllib.request.Request(url, data=data, method=method, headers={'Content-Type': ctype} if data is not None else {})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
def stored():
    have, cur = {}, None
    while True:
        r = call('GET', f'{API}/accounts/{acc}/r2/buckets/{bucket}/objects?per_page=1000' + (f'&cursor={cur}' if cur else ''))
        for o in r['result']: have[o['key']] = o.get('etag', '').strip('"')
        info = r.get('result_info') or {}
        if not info.get('is_truncated'): return have
        cur = info.get('cursor')
want = {}
for d, ds, fs in os.walk(root):
    ds[:] = [x for x in ds if not x.startswith(('.', '_'))]
    for f in fs:
        k = os.path.relpath(os.path.join(d, f), root)
        if k in SKIP or any(seg.startswith(('.', '_')) for seg in k.split('/')): continue
        want[k] = os.path.join(d, f)
have = stored()
todo = [(k, p) for k, p in sorted(want.items()) if have.get(k) != hashlib.md5(open(p, 'rb').read()).hexdigest()]
new = [k for k, _ in todo if k not in have]; only_live = sorted(k for k in have if k not in want)
print(f'{bucket}: {len(want)} built, {len(have)} live, {len(todo)} to upload ({len(new)} new), {len(only_live)} live-only kept')
if step == 'dry':
    print('upload:', [k for k, _ in todo][:60]); print('live only (kept):', only_live[:40]); sys.exit()
if len(sys.argv) < 6 or sys.argv[5] != str(len(todo)):
    sys.exit(f'STOPPED, nothing uploaded: {len(todo)} files would change. Run dry, read the list, then: sync {len(todo)}')
for k, p in todo:
    r = call('PUT', f'{API}/accounts/{acc}/r2/buckets/{bucket}/objects/{urllib.parse.quote(k)}', open(p, 'rb').read())
    if not r.get('success'): sys.exit(f'upload failed {k}: {r}')
after = stored()
bad = [k for k, p in want.items() if after.get(k) != hashlib.md5(open(p, 'rb').read()).hexdigest()]
print('checked:', 'all uploaded files match' if not bad else f'{len(bad)} differ {bad[:5]}')
