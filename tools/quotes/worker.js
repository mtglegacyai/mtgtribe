// MTG live quotes (12 Dec 2026): the live prices behind mtgtribe.com/cryptostocks (Crypto Stocks Radar).
// GET /quotes?s=WYFI,BTC-USD,ZAR=X   latest price, previous close and day change for up to 100 symbols (Yahoo Finance spark, 20 a call)
// GET /chart?s=WYFI&r=1y              daily closes for one symbol (r: 1mo, 6mo, 1y, 5y), plus its name, currency and 52 week range
// Coins Yahoo does not carry come from Kraken's public ticker (KRAKEN below: CC-USD is Canton Coin, added for CNTN on 12 Dec 2026).
// Answers are cached at the edge (quotes 60 s, charts 15 min) so a busy page never floods the source. No keys, no secrets.
const OK = /^https:\/\/([a-z0-9-]+\.)?(mtgtribe\.com|musathegiant\.com)$|^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/;
const SYM = /^[A-Z0-9.=^\-]{1,20}$/;
const HOSTS = ['https://query1.finance.yahoo.com', 'https://query2.finance.yahoo.com'];
const UA = { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36', 'Accept': 'application/json' };

async function yahoo(path) {
  let last = '';
  for (const h of HOSTS) {
    try {
      const r = await fetch(h + path, { headers: UA, cf: { cacheTtl: 30 } });
      if (r.ok) return await r.json();
      last = 'status ' + r.status;
    } catch (e) { last = String(e); }
  }
  throw new Error('source unavailable (' + last + ')');
}

const KRAKEN = { 'CC-USD': 'CCUSD' };
async function kraken(list) {
  const out = {};
  if (!list.length) return out;
  try {
    const r = await fetch('https://api.kraken.com/0/public/Ticker?pair=' + list.map((s) => KRAKEN[s]).join(','), { headers: UA, cf: { cacheTtl: 30 } });
    const j = r.ok ? await r.json() : null, res = (j && j.result) || {};
    for (const s of list) {
      const v = res[KRAKEN[s]]; if (!v) continue;
      const p = parseFloat(v.c && v.c[0]), o = parseFloat(v.o);   // last trade, and today's open at 00:00 UTC (the day change reference, as Yahoo uses for coins)
      if (isFinite(p)) out[s] = { p: round(p), pc: isFinite(o) ? round(o) : null, ch: isFinite(o) && o ? round((p / o - 1) * 100) : null, t: Math.floor(Date.now() / 1000) };
    }
  } catch (e) {}
  return out;
}

const round = (x) => (typeof x === 'number' && isFinite(x) ? +x.toPrecision(7) : null);

async function quotes(all) {
  const out = {}, miss = [];
  const kr = all.filter((s) => KRAKEN[s]), list = all.filter((s) => !KRAKEN[s]);
  const parts = [];
  for (let i = 0; i < list.length; i += 20) parts.push(list.slice(i, i + 20));
  const [got, kq] = await Promise.all([Promise.all(parts.map((p) => yahoo('/v8/finance/spark?range=1d&interval=1d&symbols=' + encodeURIComponent(p.join(','))).catch(() => ({})))), kraken(kr)]);
  Object.assign(out, kq);
  for (const g of got) for (const [k, v] of Object.entries(g || {})) {
    if (!v || typeof v.fulldayPrice !== 'number') continue;
    const pc = v.chartPreviousClose ?? v.previousClose;
    out[k] = { p: round(v.fulldayPrice), pc: round(pc), ch: round(typeof v.fulldayChangePercent === 'number' ? v.fulldayChangePercent : (pc ? (v.fulldayPrice / pc - 1) * 100 : null)), t: (v.timestamp || []).slice(-1)[0] || null };
  }
  for (const s of all) if (!out[s]) miss.push(s);
  if (!Object.keys(out).length) throw new Error('no prices returned');
  return { asOf: new Date().toISOString(), src: kr.length ? 'Yahoo Finance, Kraken' : 'Yahoo Finance', q: out, miss };
}

async function chart(s, r) {
  const iv = r === '5y' ? '1wk' : '1d';
  const j = await yahoo('/v8/finance/chart/' + encodeURIComponent(s) + '?range=' + r + '&interval=' + iv);
  const x = j && j.chart && j.chart.result && j.chart.result[0];
  if (!x) throw new Error('no chart');
  const m = x.meta || {}, t = x.timestamp || [], c = ((x.indicators || {}).quote || [{}])[0].close || [];
  const T = [], C = [];
  t.forEach((ts, i) => { if (typeof c[i] === 'number') { T.push(ts); C.push(round(c[i])); } });
  return { s, r, cur: m.currency || null, name: m.longName || m.shortName || s, exch: m.fullExchangeName || m.exchangeName || null,
           p: round(m.regularMarketPrice), hi: round(m.fiftyTwoWeekHigh), lo: round(m.fiftyTwoWeekLow), vol: m.regularMarketVolume ?? null, t: T, c: C };
}

function reply(body, status, headers) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', ...headers } });
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    const origin = req.headers.get('Origin') || '';
    const cors = { 'Access-Control-Allow-Origin': OK.test(origin) ? origin : 'https://mtgtribe.com', 'Access-Control-Allow-Methods': 'GET, OPTIONS', 'Vary': 'Origin', 'X-Robots-Tag': 'noindex' };
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    if (req.method !== 'GET') return reply({ error: 'GET only' }, 405, cors);
    if (url.pathname === '/' || url.pathname === '') return reply({ ok: true, use: ['/quotes?s=WYFI,BTC-USD', '/chart?s=WYFI&r=1y'] }, 200, cors);
    if (url.pathname === '/robots.txt') return new Response('User-agent: *\nDisallow: /\n', { headers: { 'Content-Type': 'text/plain' } });

    let list, ttl, work;
    if (url.pathname === '/quotes') {
      list = [...new Set((url.searchParams.get('s') || '').toUpperCase().split(',').map((x) => x.trim()).filter(Boolean))].sort();
      if (!list.length || list.length > 100 || !list.every((x) => SYM.test(x))) return reply({ error: 'give 1 to 100 symbols in s' }, 400, cors);
      ttl = 60; work = () => quotes(list);
    } else if (url.pathname === '/chart') {
      const s = (url.searchParams.get('s') || '').toUpperCase(), r = url.searchParams.get('r') || '1y';
      if (!SYM.test(s) || !['1mo', '6mo', '1y', '5y'].includes(r)) return reply({ error: 'give one symbol in s and r = 1mo, 6mo, 1y or 5y' }, 400, cors);
      list = [s, r]; ttl = 900; work = () => chart(s, r);
    } else return reply({ error: 'not found' }, 404, cors);

    const key = new Request('https://quotes.cache' + url.pathname + '?k=' + encodeURIComponent(list.join(',')));
    const cache = caches.default;
    const hit = await cache.match(key);
    if (hit) {
      const r = new Response(hit.body, hit);
      for (const [k, v] of Object.entries(cors)) r.headers.set(k, v);
      r.headers.set('X-Cache', 'HIT');
      return r;
    }
    try {
      const body = await work();
      const res = reply(body, 200, { ...cors, 'Cache-Control': 'public, max-age=' + ttl, 'X-Cache': 'MISS' });
      ctx.waitUntil(cache.put(key, res.clone()));
      return res;
    } catch (e) {
      return reply({ error: String(e.message || e) }, 502, { ...cors, 'Cache-Control': 'no-store' });
    }
  },
};
