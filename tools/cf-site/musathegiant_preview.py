"""Private preview of a musathegiant.com change at https://preview.musathegiant.com (12 Dec 2026).

  python3 tools/cf-site/musathegiant_preview.py
  PREVIEW_BASE=origin/main python3 tools/cf-site/musathegiant_preview.py   (also the branch's committed work)

Takes every changed or new file in /home/user/musathegiant (git status: the work not yet on the live site), puts them inside a
small Worker (musathegiant-preview) and serves them at preview.musathegiant.com; every other address comes from the live
www.musathegiant.com, so the whole site can be tapped through. Never indexed (noindex header, robots Disallow). Run it again
after each change. The Cloudflare key is the one the session proxy adds (Mtglegacyai account, zone musathegiant.com)."""
import hashlib, json, os, subprocess, sys, urllib.request
# Builds a private overlay preview worker for musathegiant.com: changed files are embedded, everything else comes from the live site.
repo = '/home/user/musathegiant'
# PREVIEW_BASE=origin/main also includes the work already committed on the branch (14 Dec 2026), not only uncommitted files
paths = subprocess.run(['git', '-C', repo, 'status', '--porcelain', '-uall'], capture_output=True, text=True).stdout.split('\n')
paths = [l[3:] for l in paths if l.strip()]
if os.environ.get('PREVIEW_BASE'):
    paths += subprocess.run(['git', '-C', repo, 'diff', '--name-only', os.environ['PREVIEW_BASE'] + '...HEAD'], capture_output=True, text=True).stdout.split()
files = {}
for p in dict.fromkeys(paths):
    if p.startswith('.github') or not os.path.isfile(os.path.join(repo, p)): continue
    files['/' + p] = open(os.path.join(repo, p), encoding='utf-8').read()
print(sorted(files))
js = '''const F = ''' + json.dumps(files) + ''';
const T = {html:'text/html; charset=utf-8',css:'text/css; charset=utf-8',js:'application/javascript; charset=utf-8',json:'application/json; charset=utf-8',xml:'application/xml; charset=utf-8',txt:'text/plain; charset=utf-8'};
export default { async fetch(req) {
  const u = new URL(req.url); let p = decodeURIComponent(u.pathname);
  if (p === '/robots.txt') return new Response('User-agent: *\\nDisallow: /\\n', {headers: {'content-type': T.txt, 'x-robots-tag': 'noindex'}});
  let k = p.endsWith('/') ? p + 'index.html' : p;
  if (!(k in F) && (k + '/index.html') in F) return Response.redirect(u.origin + p + '/' + u.search, 301);
  if (k in F) { const ext = k.split('.').pop(); return new Response(F[k], {headers: {'content-type': T[ext] || 'text/plain', 'cache-control': 'no-store', 'x-robots-tag': 'noindex, nofollow'}}); }
  const r = await fetch('https://www.musathegiant.com' + p + u.search, {headers: {'user-agent': req.headers.get('user-agent') || 'preview'}, redirect: 'manual'});
  const h = new Headers(r.headers); h.set('x-robots-tag', 'noindex, nofollow');
  const loc = h.get('location'); if (loc) h.set('location', loc.replace(/^https?:\\/\\/(www\\.)?musathegiant\\.com/, u.origin));
  return new Response(r.body, {status: r.status, headers: h});
}};
'''
API='https://api.cloudflare.com/client/v4'; ACC='8d9ff9dc58dffd8b2e6c4cf78df823f3'; ZONE='c52619414d412edb2b4ff7863b100dc1'
HOST='preview.musathegiant.com'; W='musathegiant-preview'
def call(m,u,d=None,ct='application/json'):
    if isinstance(d,(dict,list)): d=json.dumps(d).encode()
    r=urllib.request.Request(u,data=d,method=m,headers={'Content-Type':ct,'Authorization':'Bearer x'} if d is not None else {'Authorization':'Bearer x'})
    try:
        with urllib.request.urlopen(r,timeout=120) as x: b=x.read()
    except urllib.error.HTTPError as e: b=e.read()
    return json.loads(b)
code=js
meta={'main_module':'worker.js','compatibility_date':'2026-11-01'}
b='cfp'+hashlib.md5(code.encode()).hexdigest()
body=(f'--{b}\r\nContent-Disposition: form-data; name="metadata"\r\nContent-Type: application/json\r\n\r\n{json.dumps(meta)}\r\n'
      f'--{b}\r\nContent-Disposition: form-data; name="worker.js"; filename="worker.js"\r\nContent-Type: application/javascript+module\r\n\r\n{code}\r\n--{b}--\r\n').encode()
r=call('PUT',f'{API}/accounts/{ACC}/workers/scripts/{W}',body,f'multipart/form-data; boundary={b}'); print('worker',r.get('success'),r.get('errors'))
have=call('GET',f'{API}/zones/{ZONE}/dns_records?name={HOST}').get('result') or []
if not have:
    r=call('POST',f'{API}/zones/{ZONE}/dns_records',{'type':'AAAA','name':HOST,'content':'100::','proxied':True,'comment':'private preview of musathegiant.com changes (Worker), never indexed'}); print('dns',r.get('success'),r.get('errors'))
else: print('dns ok')
routes={x['pattern'] for x in call('GET',f'{API}/zones/{ZONE}/workers/routes').get('result') or []}
if f'{HOST}/*' not in routes:
    r=call('POST',f'{API}/zones/{ZONE}/workers/routes',{'pattern':f'{HOST}/*','script':W}); print('route',r.get('success'),r.get('errors'))
else: print('route ok')
