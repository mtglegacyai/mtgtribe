// A small static web host on Cloudflare for a guide's own domain (bitcoinwealthpays.com, clickbaitpaysus.com), so the site
// does not depend on GitHub Pages (3 Dec 2026: GitHub took the MusaTheGiant account's Pages offline). It serves the files of the
// site's repository from a private R2 bucket (binding SITE), the way GitHub Pages did:
//   /dir/ -> dir/index.html, /dir -> 301 /dir/, /page -> page.html, missing -> 404.html with status 404,
//   www and http -> https://APEX, Range and If-None-Match answered by R2, one cache rule (10 minutes, like GitHub Pages).
//   One step better than GitHub Pages: a forward page (noindex + instant meta refresh) answers with a real 301 (7 Dec 2026).
const TYPES = { html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8',
  mjs: 'text/javascript; charset=utf-8', json: 'application/json; charset=utf-8', xml: 'application/xml; charset=utf-8',
  txt: 'text/plain; charset=utf-8', md: 'text/plain; charset=utf-8', csv: 'text/csv; charset=utf-8', ics: 'text/calendar; charset=utf-8',
  vtt: 'text/vtt; charset=utf-8', webmanifest: 'application/manifest+json', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg',
  jpeg: 'image/jpeg', webp: 'image/webp', gif: 'image/gif', avif: 'image/avif', ico: 'image/x-icon', pdf: 'application/pdf',
  mp4: 'video/mp4', webm: 'video/webm', mp3: 'audio/mpeg', m4a: 'audio/mp4', woff: 'font/woff', woff2: 'font/woff2', ttf: 'font/ttf' };
const typeOf = k => TYPES[(k.split('.').pop() || '').toLowerCase()] || 'application/octet-stream';

// The target of a forward page: robots noindex and <meta http-equiv="refresh" content="0; url=..."> (the builders' old-address pages).
function forwardTarget(html) {
  if (!/<meta\s+name=["']?robots["']?\s+content=["'][^"']*noindex/i.test(html)) return null;
  const m = /<meta\s+http-equiv=["']?refresh["']?\s+content=["']\s*0\s*;\s*url=([^"'>]+)["']/i.exec(html);
  return m ? m[1].trim().replace(/&amp;/g, '&') : null;
}

function reply(obj, key, req, status) {
  const h = new Headers();
  h.set('content-type', typeOf(key));
  h.set('cache-control', 'public, max-age=600');
  h.set('x-content-type-options', 'nosniff');
  if (obj.httpEtag) h.set('etag', obj.httpEtag);
  if (obj.uploaded) h.set('last-modified', obj.uploaded.toUTCString());
  h.set('accept-ranges', 'bytes');
  if (!('body' in obj) || obj.body === undefined) return new Response(null, { status: 304, headers: h });   // If-None-Match matched
  let code = status || 200;
  if (obj.range && status !== 404 && req.headers.has('range')) {   // R2 reports a range even for a whole file: 206 only when one was asked for
    const r = obj.range, off = r.offset ?? (obj.size - r.suffix), len = r.length ?? (obj.size - off);
    h.set('content-range', `bytes ${off}-${off + len - 1}/${obj.size}`); h.set('content-length', String(len)); code = 206;
  } else h.set('content-length', String(obj.size));
  return new Response(req.method === 'HEAD' ? null : obj.body, { status: code, headers: h });
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (env.FALLBACK) {   // mtgtribe.com's live Worker
      if (env.FALLBACK === url.hostname) ctx.passThroughOnException();   // an error here: GitHub Pages answers instead
      if (url.pathname.startsWith('/.well-known/acme-challenge/')) return fetch(req);   // GitHub renews its own certificate through this address
    }
    const r = env.CACHE ? await cached(req, env, ctx, url) : await serve(req, env);
    if (!(env.PREVIEW && url.hostname === env.PREVIEW)) return r;
    const h = new Headers(r.headers); h.set('x-robots-tag', 'noindex, nofollow');   // the private preview and standby copy is never indexed
    return new Response(r.body, { status: r.status, headers: h });
  }
};

// The live site's edge cache (27 Dec 2026): a page is kept at Cloudflare's edge under the number of the last publish, so it opens as fast as
// GitHub Pages did, and a new publish reaches visitors within about half a minute. The number is the object .publish/version, written by publish.py.
let V = null;   // each visitor's request asks for itself: on Cloudflare one request may not wait for another one's answer
async function version(env, ctx) {
  const ask = async () => { const o = await env.SITE.get('.publish/version'); V = { v: o ? (await o.text()).trim() : 'none', t: Date.now() }; };
  const age = V ? Date.now() - V.t : Infinity;
  if (age > 300000) await ask(); else if (age > 20000) { V.t += 10000; ctx.waitUntil(ask().catch(() => {})); }
  return V.v;
}

async function cached(req, env, ctx, url) {
  if (req.method !== 'GET' && req.method !== 'HEAD' || req.headers.has('range') || url.hostname !== env.APEX || url.protocol !== 'https:') return serve(req, env);
  const key = new Request(`https://${env.APEX}/.edge/${await version(env, ctx)}${url.pathname}`), hit = await caches.default.match(key);
  let r = hit;
  if (!r) {
    r = await serve(new Request(req.url), env);
    if (r.status !== 200) return req.method === 'HEAD' ? new Response(null, r) : r;
    if (Number(r.headers.get('content-length')) < 5e6) {
      const keep = r.clone(), h = new Headers(keep.headers); h.set('cache-control', 'public, max-age=86400');
      ctx.waitUntil(caches.default.put(key, new Response(keep.body, { status: 200, headers: h })).catch(() => {}));
    }
  }
  const h = new Headers(r.headers); h.set('cache-control', 'public, max-age=600'); h.set('x-edge', hit ? 'hit' : 'miss');
  for (const k of ['age', 'cf-cache-status', 'expires']) h.delete(k);
  const tag = x => x.trim().replace(/^W\//, ''), inm = req.headers.get('if-none-match'), etag = h.get('etag');
  // Cloudflare drops the etag of a page it adds its visitor counter to, so a browser may ask by date instead.
  const since = inm ? NaN : Date.parse(req.headers.get('if-modified-since') || ''), made = Date.parse(h.get('last-modified') || '');
  if (inm && etag && inm.split(',').some(x => tag(x) === tag(etag)) || made <= since) { r.body?.cancel(); h.delete('content-length'); return new Response(null, { status: 304, headers: h }); }
  if (req.method === 'HEAD') { r.body?.cancel(); return new Response(null, { status: 200, headers: h }); }
  return new Response(r.body, { status: 200, headers: h });
}

// The private preview (and standby) host, env.PREVIEW (e.g. preview.mtgtribe.com): the same site, never indexed, robots.txt says
// Disallow: /, redirects stay on that host. The real domain (env.APEX) behaves like GitHub Pages; www and http go to https://APEX.
async function serve(req, env) {
  const url = new URL(req.url), apex = env.APEX, preview = env.PREVIEW && url.hostname === env.PREVIEW, host = preview ? url.hostname : apex;
  if (!preview && (url.hostname !== apex || url.protocol !== 'https:')) return Response.redirect(`https://${apex}${url.pathname}${url.search}`, 301);
  if (req.method !== 'GET' && req.method !== 'HEAD') return new Response('Method not allowed', { status: 405, headers: { allow: 'GET, HEAD' } });
  if (preview && url.pathname === '/robots.txt') return new Response('User-agent: *\nDisallow: /\n', { headers: { 'content-type': 'text/plain; charset=utf-8' } });
  let path;
  try { path = decodeURIComponent(url.pathname).replace(/^\/+/, ''); } catch (e) { path = null; }
  const opts = { range: req.headers, onlyIf: req.headers };
  if (path !== null && !path.split('/').some(s => s === '..' || s.startsWith('.'))) {
    const keys = path === '' || path.endsWith('/') ? [path + 'index.html'] : [path, path + '.html'];
    for (const k of keys) {
      const o = await env.SITE.get(k, opts);
      if (!o) continue;
      // A forward page (an old address: noindex plus an instant meta refresh) answers with a real 301 on the live domain, so Google
      // moves the old address to its new page instead of listing it as "Excluded by noindex" (Search Console, 7 Dec 2026).
      // GitHub Pages could only serve the forward page; visitors and social previews end on the same page either way.
      if (!preview && k.endsWith('.html') && o.size < 4096 && !req.headers.has('range')) {
        const full = 'body' in o && o.body ? o : await env.SITE.get(k);   // a conditional hit has no body: read it anyway
        const bytes = new Uint8Array(await full.arrayBuffer()), to = forwardTarget(new TextDecoder().decode(bytes));
        // A forward to another site (mtgtribe.com/group to WhatsApp, /JetUpZoom to Zoom) stays a page: it carries MTG's own link preview.
        if (to && new URL(to, `https://${host}/${path}`).hostname === host) return new Response(null, { status: 301, headers: { location: new URL(to, `https://${host}/${path}`).href, 'cache-control': 'public, max-age=600' } });
        if (!('body' in o) || !o.body) return reply(o, k, req);         // not a forward page: 304 as before
        return reply({ httpEtag: full.httpEtag, uploaded: full.uploaded, size: bytes.length, body: bytes }, k, req);
      }
      return reply(o, k, req);
    }
    if (path && !path.endsWith('/') && await env.SITE.head(path + '/index.html')) return Response.redirect(`https://${host}/${path}/${url.search}`, 301);
  }
  const nf = await env.SITE.get('404.html');
  return nf ? reply(nf, '404.html', req, 404) : new Response('Not found', { status: 404 });
}
