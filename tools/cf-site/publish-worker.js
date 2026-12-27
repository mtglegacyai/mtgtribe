// Receives mtgtribe.com's files from GitHub Actions after every merge to main (27 Dec 2026) and puts them in the live bucket (binding SITE).
// No password exists anywhere: GitHub signs a short-lived pass for each run (OIDC), and this Worker checks the signature and that the run is
// this repository's publish workflow on main. A branch, a pull request, a fork or anyone else gets 403. Client: publish.py.
const ISS = 'https://token.actions.githubusercontent.com', AUD = 'mtgtribe-publish';
const REPO = '1432010778', OWNER = '258351713', FLOW = '/.github/workflows/publish-cloudflare.yml@refs/heads/main';
const dec = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const json = s => JSON.parse(new TextDecoder().decode(dec(s)));
let KEYS = null;

async function allowed(req) {
  const t = /^Bearer ([\w-]+)\.([\w-]+)\.([\w-]+)$/.exec(req.headers.get('authorization') || '');
  if (!t) return false;
  const head = json(t[1]), c = json(t[2]), now = Date.now() / 1000;
  if (head.alg !== 'RS256' || c.iss !== ISS || c.aud !== AUD || !(c.exp > now) || (c.nbf && c.nbf > now + 60)) return false;
  if (c.repository_id !== REPO || c.repository_owner_id !== OWNER || c.ref !== 'refs/heads/main' || !String(c.workflow_ref).endsWith(FLOW) || !['push', 'schedule', 'workflow_dispatch'].includes(c.event_name)) return false;
  if (!KEYS || !KEYS.some(k => k.kid === head.kid)) KEYS = (await (await fetch(ISS + '/.well-known/jwks')).json()).keys;
  const jwk = KEYS.find(k => k.kid === head.kid);
  if (!jwk) return false;
  const key = await crypto.subtle.importKey('jwk', { kty: jwk.kty, n: jwk.n, e: jwk.e }, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  return crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, dec(t[3]), new TextEncoder().encode(`${t[1]}.${t[2]}`));
}

export default {
  async fetch(req, env) {
    let ok = false;
    try { ok = await allowed(req); } catch (e) { ok = false; }
    if (!ok) return new Response('Not allowed\n', { status: 403, headers: { 'x-robots-tag': 'noindex' } });
    const url = new URL(req.url);
    if (req.method === 'GET' && url.pathname === '/list') {
      const r = await env.SITE.list({ limit: 1000, cursor: url.searchParams.get('cursor') || undefined });
      return Response.json({ files: Object.fromEntries(r.objects.map(o => [o.key, o.etag])), cursor: r.truncated ? r.cursor : null });
    }
    const key = url.pathname.startsWith('/f/') ? decodeURIComponent(url.pathname.slice(3)) : '';
    if (!key) return new Response('Not found\n', { status: 404 });
    if (req.method === 'PUT') { const o = await env.SITE.put(key, req.body, { md5: req.headers.get('x-md5') }); return Response.json({ etag: o.etag }); }   // R2 refuses a file that arrives damaged
    if (req.method === 'DELETE') { await env.SITE.delete(key); return Response.json({ deleted: key }); }
    return new Response('Method not allowed\n', { status: 405 });
  }
};
