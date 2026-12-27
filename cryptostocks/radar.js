/* Crypto Stocks Radar (mtgtribe.com/cryptostocks), 12 Dec 2026.
   Research facts come from /cryptostocks/data.json; live prices from MTG's own price service (quotes.mtgtribe.com, tools/quotes/).
   Everything live is worked out here: market value (live price x the 11 Dec share count), day and since-research moves,
   contract multiples, mNAV, the movers and the group totals. Refreshes every 60 seconds while the page is open.
   20 Dec 2026: every stock shows its ATH and ATL, key facts and the Radar score; every list runs strongest to riskiest (data.json sc,
   worked out by _build/rank.py from _build/facts.json). */
(() => {
'use strict';
const API = 'https://quotes.mtgtribe.com';
const FXR = { HKD: 7.83, JPY: 161.4, CAD: 1.44, ZAR: 17.63, GBP: 1.29 };   // research-day rates (11 Dec 2026), used until live rates arrive
const SYM = { USD: '$', HKD: 'HK$', JPY: '¥', CAD: 'C$', GBP: '£', ZAR: 'R' };
const $ = (s, r = document) => r.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const store = { get(k, d) { try { return localStorage.getItem('radar.' + k) || d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem('radar.' + k, v); } catch (e) {} } };

const VIEWS = [
  ['overview', 'Overview', '<rect x="3" y="3" width="7" height="9" rx="2"/><rect x="14" y="3" width="7" height="5" rx="2"/><rect x="14" y="12" width="7" height="9" rx="2"/><rect x="3" y="16" width="7" height="5" rx="2"/>'],
  ['screener', 'Screener', '<path d="M3 6h18M3 12h18M3 18h12"/>'],
  ['miners', 'AI miners', '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>'],
  ['exchanges', 'Exchanges', '<path d="M7 4 3 8l4 4"/><path d="M3 8h14"/><path d="m17 20 4-4-4-4"/><path d="M21 16H7"/>'],
  ['treasury', 'Treasuries', '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6"/><path d="M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>'],
  ['tokenized', 'Tokenized', '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M15 6v12" stroke-dasharray="2 2"/><path d="M7 10h4M7 14h3"/>'],
  ['robotics', 'Robotics', '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4"/><circle cx="12" cy="3" r="1"/><path d="M9 13v2M15 13v2M2 13v3M22 13v3"/>'],
  ['etfs', 'ETFs', '<path d="m12 2 9 5-9 5-9-5 9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/>'],
  ['buy', 'Buy from SA', '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/>'],
  ['risk', 'Risk check', '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M12 8v4M12 16h.01"/>'],
  ['research', 'Research', '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'],
];
const FLAGS = {
  contracts: ['Signed AI contracts', 'g'], nodebt: ['No debt', 'g'], profit: ['Profitable', 'g'], growth: ['Revenue growing', 'g'], cashpile: ['Cash pile', 'g'],
  under1: ['Under $1', 'w'], rsplit: ['Reverse split', 'w'], dilution: ['Heavy dilution', 'w'], debt: ['Debt', 'w'], pref: ['High preferred dividend', 'w'],
  gov: ['Governance trouble', 'w'], highcost: ['Mining cost above price', 'w'], loss: ['Loss-making', 'w'], rename: ['Renamed', 'n'], ref: ['Larger reference', 'n'],
};
const WARN = [
  ['highcost', 'Mining costs above the bitcoin price', 'Compare the all-in cost to mine one bitcoin with today\'s price. Listed miners averaged about $75,500 cash cost in Q2 2026.'],
  ['debt', 'Debt that can force coin sales', 'Check loan due dates, coins pledged as collateral and convertible notes. MARA sold 15,133 BTC in March 2026 to buy back convertibles.'],
  ['nocontract', '"Contracts" that are only announced', 'Is it signed? Is the tenant named? Is it already in reported revenue? Over $70bn of miner AI deals is announced value, not revenue.'],
  ['dilution', 'Heavy share issuance', 'Compare the share count now with two years ago. Soluna went from 5.8m shares (Aug 2024) to 258.8m (Nov 2026).'],
  ['pref', 'Expensive fixed payments', 'Preferred shares paying 14% to 15% a year must be paid before shareholders see anything.'],
  ['under1', 'Share under $1, reverse splits', 'Exchanges send warning letters below $1, then companies often reverse split. Several did in 2026.'],
  ['gov', 'Governance trouble', 'A controlling owner, regulator action or board walkouts.'],
  ['rename', 'Sudden rename to the hot theme', 'Long Blockchain (2017) renamed itself, and its blockchain business never started.'],
  ['loss', 'Losing money', 'Check the latest quarter: a loss in a bear market means the company may need to sell new shares.'],
];

let D = null;
const S = { q: {}, asOf: null, ok: null, ccy: store.get('ccy', 'USD'), view: 'overview', search: '', grp: 'all', flt: '', sort: 'rk', dir: 1, rkAll: false, last: null, range: '1y', open: null, timer: null, busy: false, spark: {}, hist: {} };

/* ---------- live numbers ---------- */
const live = (y) => (S.q[y] && typeof S.q[y].p === 'number' ? S.q[y] : null);
const fx = (c) => { if (c === 'USD') return 1; const y = D.fx[c]; const l = y && live(y); return l ? l.p : FXR[c]; };
const toUSD = (v, c) => (c === 'USD' ? v : c === 'GBP' ? v * fx('GBP') : v / fx(c));
const coin = (k) => D.coins.find((c) => c.k === k);
const coinPx = (k) => { const c = coin(k); if (!c) return null; const l = !c.noLive && live(c.y); return l ? l.p : c.px ?? null; };
const unit = (s) => s.unit || 1;
const price = (s) => { const l = live(s.y); return l ? l.p : s.px; };
const isLive = (s) => !!live(s.y);
const day = (s) => { const l = live(s.y); return l && typeof l.ch === 'number' ? l.ch : null; };
const since = (s) => (pending(s) ? null : (price(s) / s.px - 1) * 100);
/* research date of a stock's price: 11 Dec 2026, or its own date (pxd) for the few added later without a confirmed 11 Dec close.
   Those stay out of the "since 11 Dec" averages so every average starts from the same day. */
const base = (s) => s.pxd || '11 Dec';
const mcLocal = (s) => (s.mc / (s.px / unit(s))) * (price(s) / unit(s));
const mcUSD = (s) => toUSD(mcLocal(s), s.cur);
/* price of one share in US dollars, so shares in rand, yen, pence or HK$ compare fairly.
   Since 20 Dec 2026 every list runs strongest to riskiest by the Radar score (byRank); cheapest first is still a sort option. */
const usdPx = (s) => toUSD(price(s) / unit(s), s.cur);
const cheapFirst = (a, b) => usdPx(a) - usdPx(b);
/* shares priced in HK$, yen, pence, C$ or rand also show their dollar price, so the cheapest-first order is easy to follow */
const usdNote = (s) => (s.cur === 'USD' ? '' : `<small class="usd">${pending(s) ? 'offer price<br>' : ''}about $${usdPx(s).toFixed(2)}</small>`);
const coinUSD = (s) => { const p = coinPx(s.coin); return p && s.held ? p * s.held : null; };
/* Peaks never go stale (MTG, 12 Dec 2026): the peak is the highest of the researched peak, the highest weekly close in
   the last 5 years (S.hist, read once from the price service) and the live price, so a new high shows as a new high. */
const MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const monthOf = (d) => { const x = d instanceof Date ? d : new Date(d); return isNaN(x) ? '' : MON[x.getUTCMonth()] + ' ' + x.getUTCFullYear(); };
function peakOf(k) {
  const c = coin(k); if (!c || !c.peak) return null;
  let v = c.peak, when = monthOf(c.peakDate);
  const h = S.hist[k]; if (h && h.v > v) { v = h.v; when = monthOf(new Date(h.t * 1000)); }
  const p = coinPx(k), isNew = p != null && p >= v;
  return { v: isNew ? p : v, when, prev: v, p, isNew, down: p == null ? null : Math.max(0, (1 - p / v) * 100) };
}
const usd0 = (v) => '$' + (v >= 100 ? Math.round(v).toLocaleString('en-US') : String(+v.toPrecision(4)));
/* how far a coin is from its peak, in words: 'long' for sentences, 'short' for small labels */
function peakTxt(k, mode) {
  const q = peakOf(k); if (!q || q.p == null) return '';
  const n = coin(k).n;
  if (q.isNew) return mode === 'long' ? `${esc(n)} is <em>at a new high</em>, above its ${q.when} peak of ${usd0(q.prev)}.` : `New high, above the ${usd0(q.prev)} ${q.when} peak`;
  const d = q.down < 1 ? 'within 1% of' : `${q.down.toFixed(0)}% below`;
  return mode === 'long' ? `${esc(n)} is <em>${d}</em> its ${q.when} peak.` : `${d[0].toUpperCase() + d.slice(1)} its ${usd0(q.prev)} ${q.when} peak`;
}

function metric(s) {
  if (pending(s)) return { l: 'Status', v: null, h: 'Due to list ' + listDay(s) };
  const mc = mcUSD(s);
  if (s.contract) return { l: 'Signed contracts', v: s.contract / mc, t: 'x', h: (s.contract / mc).toFixed(1) + 'x market value' };
  if (s.parts) { const st = D.stocks.find((x) => x.t === s.parts.stake); const v = mcUSD(st) * s.parts.pct + coinPx(s.parts.coin) * s.parts.held; return { l: 'Holdings vs value', v: v / mc, h: (v / mc).toFixed(2) + 'x market value' }; }
  if (s.cashUsd) return { l: 'Cash vs value', v: s.cashUsd / mc, h: (s.cashUsd / mc).toFixed(2) + 'x market value' };
  if (s.g === 'treasury' || s.g === 'jse' || (s.g === 'tokenized' && s.coin)) {
    if (s.mnavResearch) return { l: 'mNAV (research)', v: s.mnavResearch, h: s.mnavResearch.toFixed(2) + ' (research)' };
    const cv = coinUSD(s); if (!cv) return { l: 'mNAV', v: null, h: 'n/a' };
    const m = mc / cv; return { l: s.g === 'jse' ? 'Value vs its BTC' : 'mNAV', v: m, h: m.toFixed(2) + (s.g === 'jse' ? 'x its bitcoin' : '') };
  }
  if (s.coin) { const cv = coinUSD(s); return { l: 'BTC held vs value', v: cv / mc, h: (cv / mc).toFixed(2) + 'x market value' }; }
  if (s.cost) { const b = coinPx('BTC'); return { l: 'All-in cost per BTC', v: s.cost / b, h: '$' + s.cost.toLocaleString('en-US') + ' (' + Math.round((s.cost / b - 1) * 100) + '% above BTC)' }; }
  if (s.hi52 && !s.ipo) { const v = (price(s) / s.hi52 - 1) * 100; return { l: 'Vs 52-week high', v, h: sign(v) + '%' }; }
  if (s.ipo) { const v = (price(s) / s.ipo - 1) * 100; return { l: 'Vs IPO price', v, h: sign(v) + '%' }; }
  /* lastQ: the latest period and its result, where it differs from the 12 month flag */
  if (s.lastQ) return { l: s.lastQ[0], v: s.lastQ[1] === 'Profitable' ? 1 : -1, h: s.lastQ[1] };
  if (s.flags.includes('profit')) return { l: 'Q3 2026', v: 1, h: 'Profitable' };
  if (s.flags.includes('loss')) return { l: 'Q3 2026', v: -1, h: 'Loss-making' };
  return { l: 'Key number', v: null, h: 'n/a' };
}

/* ---------- formatting ---------- */
const sign = (v) => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(Math.abs(v) >= 10 ? 0 : 1);
const pctPill = (v) => (v == null || !isFinite(v) ? '<span class="pill mu">n/a</span>' : `<span class="pill ${v > 0 ? 'up' : v < 0 ? 'dn' : 'mu'}">${sign(v)}%</span>`);
/* Shares outstanding (MTG, 17 Dec 2026: "Include shares outstanding on all the radar stocks"): the count from each company's
   latest filing (`so` in data.json: n, its date d, source, and p on date pd about a year earlier). g is the growth in %, so heavy
   dilution (new shares sold) shows at a glance: 20% or more a year is red, a falling count (buybacks) green. */
const cnt = (n) => (n >= 1e9 ? (n / 1e9).toFixed(2) + 'bn' : n >= 1e6 ? (n / 1e6).toFixed(1) + 'm' : Math.round(n).toLocaleString('en-US'));
const isoD = (d) => new Date(d + 'T00:00:00Z');
const dLong = (d) => { const x = isoD(d); return `${x.getUTCDate()} ${MON[x.getUTCMonth()].slice(0, 3)} ${x.getUTCFullYear()}`; };
const mShort = (d) => { const x = isoD(d); return `${MON[x.getUTCMonth()].slice(0, 3)} ${x.getUTCFullYear()}`; };
const soG = (s) => (s.so && s.so.g != null ? s.so.g : null);
const soCls = (g) => (g >= 20 ? 'dn' : g < 0 ? 'up' : '');
const soPct = (g) => (g == null ? '' : `<b class="${soCls(g)}">${g > 0 ? '+' : g < 0 ? '−' : ''}${Math.abs(g).toFixed(Math.abs(g) >= 10 ? 0 : 1)}%</b>`);
const soNow = (s) => (s.so && s.so.n ? cnt(s.so.n) : 'n/a');
const soSince = (s) => (soG(s) == null ? (s.so && s.so.n ? 'no count a year earlier' : '') : `${soPct(soG(s))} since ${mShort(s.so.pd)}`);
const soLine = (s) => `<p class="shl"><span>Shares outstanding</span> <b>${soNow(s)}</b>${soSince(s) ? ' · ' + soSince(s) : ''}</p>`;
/* ATH and ATL (MTG, 20 Dec 2026: "I want to clearly and easily see all stocks ALL TIME HIGHS and ALL TIME LOWS prices, just like how
   we did the tokens and coins"). The researched record (split-adjusted daily closes unless marked) is checked against the live price,
   so a new high or low shows the moment it happens. Companies that changed business count from the change (s.era); the older record
   of the same listing (s.all) came from the earlier business and is shown as a note. */
/* a researched price in the share's own money, with thousands separators (old records can run to $24,480) */
const pxR = (s, v) => (['USD', 'HKD', 'CAD'].includes(s.cur) && v >= 1000 ? SYM[s.cur] + v.toLocaleString('en-US', { minimumFractionDigits: v >= 10000 ? 0 : 2, maximumFractionDigits: v >= 10000 ? 0 : 2 }) : px(s, v));
const dOf = (d) => (!d ? '' : d.length === 7 ? mShort(d + '-01') : d.length === 4 ? d : dLong(d));
const yOf = (d) => (d ? d.slice(0, 4) : '');
const farTxt = (p, ref) => { const v = Math.abs((p / ref - 1) * 100); return v >= 99.5 && p < ref ? 'over 99%' : (v >= 100 ? Math.round(v).toLocaleString('en-US') : v.toFixed(v < 10 ? 1 : 0)) + '%'; };
const athOf = (s) => { if (!s.ath) return null; const p = price(s); return { v: Math.max(s.ath.p, p), isNew: p > s.ath.p, p, r: s.ath }; };
const atlOf = (s) => { if (!s.atl) return null; const p = price(s); return { v: Math.min(s.atl.p, p), isNew: p < s.atl.p, p, r: s.atl }; };
/* a share that is not listed yet (MTG, 27 Dec 2026: Youibot, due to list in Hong Kong on 30 Dec): `lists` in data.json is its first
   trading day and px is the offer price. Until the feed has a price from that day on, every place says so and shows no day change,
   gain or X's to ATH. From its first live price the card switches by itself, and its ATH and ATL come from its daily closes (newExt). */
const pending = (s) => !!s.lists && !live(s.y);
const listDay = (s) => dLong(s.lists).replace(/ \d{4}$/, '');
const dayPill = (s) => (pending(s) ? '<span class="pill mu">Not trading yet</span>' : pctPill(day(s)));
const mcLab = (s) => (pending(s) ? 'Value at offer price' : 'Market value');
const sinceLab = (s) => (s.lists ? (pending(s) ? 'Since listing' : 'Since offer price') : 'Since ' + base(s));
async function newExt() {
  for (const s of D.stocks.filter((x) => x.lists && !pending(x) && !x.ath && !x.extAsked)) {
    s.extAsked = true;
    try {
      const r = await fetch(`${API}/chart?s=${encodeURIComponent(s.y)}&r=1y`); if (!r.ok) throw new Error('chart');
      const j = await r.json(), t0 = Date.parse(s.lists + 'T00:00:00Z') / 1000, a = j.t.map((t, i) => [j.c[i], t]).filter((x) => x[1] >= t0 && x[0] > 0);
      if (!a.length) throw new Error('no closes yet');
      const pick = (f) => { const x = a.reduce((m, v) => (f(v[0], m[0]) ? v : m)); return { p: x[0], d: new Date(x[1] * 1000).toISOString().slice(0, 10), b: 'c', src: 'Yahoo Finance daily closes since listing', u: `https://finance.yahoo.com/quote/${s.y}/history/` }; };
      s.ath = pick((v, m) => v > m); s.atl = pick((v, m) => v < m); renderAll();
    } catch (e) { setTimeout(() => { s.extAsked = false; }, 300000); }
  }
}
/* X's to ATH (MTG, 23 Dec 2026: "if the stock all-time high is $50, but currently it's at $2, I want to know how many X's will it be for
   it to get to its all-time high again"): ATH divided by the live price, both in the share's own money and both split-adjusted, like the
   X's to $1 on /path-to-1. Null when the ATH is not confirmed: never show a guess. */
const xAth = (s) => { const a = athOf(s); return a && a.p > 0 ? a.v / a.p : null; };
const xTxt = (v) => (v >= 100 ? Math.round(v).toLocaleString('en-US') : v >= 1.1 || v === 1 ? v.toFixed(1) : v.toFixed(2)) + 'x';
const xBox = (s) => { const x = xAth(s), a = athOf(s);   /* the strip on every card */
  return pending(s) ? `<div class="xa na"><div class="n">n/a</div><p>X's to ATH: <b>not trading yet</b>. It is due to list on ${listDay(s)}, so it has no ATH.</p></div>`
    : x == null ? `<div class="xa na"><div class="n">n/a</div><p>X's to ATH: its ATH is <b>not confirmed yet</b>, so no multiple is shown.</p></div>`
    : a.isNew || x === 1 ? `<div class="xa"><div class="n">1.0x</div><p><b>At its ATH now</b>, at ${px(s)}.</p></div>`
    : `<div class="xa"><div class="n">${xTxt(x)}</div><p><b>X's to ATH:</b> from ${px(s)} now back to its ATH of ${pxR(s, a.v)}.</p></div>`; };
const xCol = (s) => { const x = xAth(s); return x == null ? '<span class="xc na">n/a<small>to ATH</small></span>' : `<span class="xc">${xTxt(x)}<small>${x === 1 ? 'at ATH' : 'to ATH'}</small></span>`; };
const fromAth = (s) => { const a = athOf(s); return a ? (a.p / a.v - 1) * 100 : null; };
const BASIS = { c: 'close', i: 'intraday', m: 'monthly close', x: 'approximate' };   /* said on every tile: the chart's 52-week range uses intraday prices */
function extTiles(s, full) {
  const a = athOf(s), l = atlOf(s);
  const when = (r) => [dOf(r.d) || 'date not confirmed', BASIS[r.b]].filter(Boolean).join(', ');
  const line = (o, hi) => !o ? `<small class="mu">${pending(s) ? 'None yet: not trading' : 'Not confirmed yet'}</small>` : `${pxR(s, o.v)}<small class="mu ext-s">${o.isNew ? `<b class="${hi ? 'up' : 'dn'}">New ${hi ? 'ATH' : 'ATL'} now</b>` : `${farTxt(o.p, o.v)} ${hi ? 'below' : 'above'} it now`} · ${o.isNew ? 'live price' : when(o.r)}</small>`;
  const src = (o) => (full && o && !o.isNew && o.r.u ? `<a class="ext-s" href="${esc(o.r.u)}" target="_blank" rel="noopener">${esc(o.r.src)}</a>` : '');
  const note = (n) => (full && n ? `<small class="ext-s mu">${esc(n)}</small>` : '');
  return `${xBox(s)}<div class="xt"><div class="l">ATH · All-time high</div><div class="v">${line(a, true)}${src(a)}${note(s.athNote)}</div></div><div class="xt"><div class="l">ATL · All-time low</div><div class="v">${line(l, false)}${src(l)}${note(s.atlNote)}</div></div>`;
}
function eraNote(s) {
  if (!s.era) return '';
  const al = s.all || {}, old = [al.ath ? `ATH ${pxR(s, al.ath.p)} (${yOf(al.ath.d)})` : '', al.atl ? `ATL ${pxR(s, al.atl.p)} (${yOf(al.atl.d)})` : ''].filter(Boolean).join(' and ');
  return `<p class="cap" style="margin:8px 0 0">Counted from ${esc(dOf(s.era.d) || 'the change')}, when it ${esc(s.era.w)}.${old ? ` The older record of the same listing, ${old}, came from ${esc(al.w || 'the earlier business')}, so it says nothing about today's company.` : ''}</p>`;
}
/* the Radar score (MTG, 20 Dec 2026: "sort all the stocks in descending order from the best stocks/companies with great potential ... to
   the most risky ones at the bottom"). Five parts of up to 20 points, minus warning points: plain arithmetic, explained on the page. */
const TIER = { Strongest: 'g', Solid: 'g', Mixed: 'a', Risky: 'o', 'Highest risk': 'r' };
const TEMO = { Strongest: '🟢', Solid: '🟢', Mixed: '🟡', Risky: '🟠', 'Highest risk': '🔴' };
const byRank = (a, b) => (a.sc ? a.sc.n : 999) - (b.sc ? b.sc.n : 999);
const rkBadge = (s, short) => (s.sc ? `<span class="rk ${TIER[s.sc.l]}"><b>${s.sc.s}</b>/100${short ? '' : ` · ${esc(s.sc.l)}`}</span>${short ? '' : `<small class="mu rkn">Rank ${s.sc.n} of ${D.stocks.length}</small>`}` : '');
const PARTS = [['b', '💰 Money and debt'], ['r', '📈 Business results'], ['z', '🏢 Size'], ['d', '🧾 Share count'], ['c', '🚀 Catalysts']];
function scoreBox(s) {
  if (!s.sc) return '';
  const k = s.sc;
  return `<div class="scb">${PARTS.map(([p, n]) => `<div class="sp"><div class="lb"><span>${n}</span><b>${k.p[p]}/20</b></div><div class="hb"><i style="width:${k.p[p] * 5}%"></i></div><small>${esc(k.w[p])}</small></div>`).join('')}${k.pen.length ? `<div class="sp pen"><div class="lb"><span>⚠️ Warning points</span><b class="dn">−${k.pen.reduce((a, x) => a + x[1], 0)}</b></div><small>${k.pen.map((x) => `${esc(x[0])} (−${x[1]})`).join(', ')}</small></div>` : ''}</div>`;
}
/* key facts from the latest filing (fin in data.json): cash, debt, revenue and profit, each with its date and source */
function facts(s) {
  const f = s.fin || {}, rows = [];
  const has = (v) => v != null && isFinite(v);
  if (has(f.cash)) rows.push(['Cash', big(f.cash), s.coin ? 'Not counting its coins' : '']);
  if (has(f.debt)) rows.push(['Debt', f.debt ? big(f.debt) : 'None', 'Loans and convertible notes']);
  if (has(f.cash) && has(f.debt)) { const n = f.cash - f.debt; rows.push(['Cash minus debt', `<b class="${n >= 0 ? 'up' : 'dn'}">${n < 0 ? '−' : ''}${big(Math.abs(n))}</b>`, n >= 0 ? 'More cash than debt' : 'Owes more than its cash', true]); }
  if (has(f.rev)) rows.push(['Revenue, last 12 months', big(f.rev) + (has(f.revG) ? ` <b class="${f.revG >= 0 ? 'up' : 'dn'}">${f.revG >= 0 ? '+' : '−'}${Math.abs(f.revG).toFixed(Math.abs(f.revG) >= 10 ? 0 : 1)}%</b>` : ''), (has(f.revG) ? 'Change in a year. ' : '') + (f.gross ? 'Counts the full value of crypto sold, so it looks large' : ''), true]);
  else if (has(f.revG)) rows.push(['Revenue growth', `<b class="${f.revG >= 0 ? 'up' : 'dn'}">${f.revG >= 0 ? '+' : '−'}${Math.abs(f.revG).toFixed(0)}%</b>`, 'Latest comparable period', true]);
  if (has(f.ni)) rows.push(['Profit or loss, last 12 months', `<b class="${f.ni >= 0 ? 'up' : 'dn'}">${f.ni >= 0 ? 'Profit ' : 'Loss '}${big(Math.abs(f.ni))}</b>`, s.coin ? 'Moves with coin prices' : '', true]);
  if (s.gc) rows.push(['⚠️ Going concern', '<b class="dn">Warning in its latest filing</b>', 'It may not keep going for a year without new money', true]);
  if (s.spl && s.spl.length) rows.push(['Splits', s.spl.map(([d, r]) => `${esc(r)} (${esc(dOf(d))})`).join('; '), 'Prices on this page are adjusted for them', true]);
  if (s.nx) rows.push(['Next date', `${esc(dOf(s.nx.d))}`, esc(s.nx.w || ''), true]);
  return `<div class="kf">${rows.map(([a, b, c, raw]) => `<div><span>${esc(a)}</span><b>${raw ? b : esc(b)}</b>${c ? `<small>${raw ? c : esc(c)}</small>` : ''}</div>`).join('')}</div>${f.src ? `<p class="cap" style="margin:8px 0 0">Figures for the quarter to ${f.q ? esc(dLong(f.q)) : 'the latest report'}, from ${f.u ? `<a href="${esc(f.u)}" target="_blank" rel="noopener">${esc(f.src)}</a>` : esc(f.src)}${f.note ? '. ' + esc(f.note) : ''}. In US dollars${S.ccy === 'ZAR' ? ', shown in rand' : ''}.</p>` : ''}`;
}
const pctTxt = (v) => (v == null || !isFinite(v) ? 'n/a' : `<b class="${v > 0 ? 'up' : v < 0 ? 'dn' : ''}">${sign(v)}%</b>`);
function big(usd, c = S.ccy) {
  if (usd == null || !isFinite(usd)) return 'n/a';
  const v = c === 'ZAR' ? usd * fx('ZAR') : usd, s = c === 'ZAR' ? 'R' : '$', a = Math.abs(v);
  if (a >= 1e12) return s + (v / 1e12).toFixed(2) + 'tn';
  if (a >= 1e9) return s + (v / 1e9).toFixed(a >= 1e10 ? 1 : 2) + 'bn';
  if (a >= 1e6) return s + (v / 1e6).toFixed(a >= 1e8 ? 0 : 1) + 'm';
  return s + Math.round(v).toLocaleString('en-US');
}
function money(usd, c = S.ccy, d) {
  const v = c === 'ZAR' ? usd * fx('ZAR') : usd;
  return (c === 'ZAR' ? 'R' : '$') + v.toLocaleString('en-US', { minimumFractionDigits: d ?? (v < 10 ? 2 : 0), maximumFractionDigits: d ?? (v < 10 ? 2 : 0) });
}
function px(s, p = price(s)) {
  if (s.cur === 'GBP') return p.toFixed(2) + 'p';
  if (s.cur === 'ZAR') return 'R' + (p / 100).toFixed(2);
  if (s.cur === 'JPY') return '¥' + Math.round(p).toLocaleString('en-US');
  const d = p < 1 ? 4 : 2;
  return SYM[s.cur] + p.toFixed(d);
}
const tags = (s) => s.flags.map((f) => FLAGS[f] ? `<span class="tag ${FLAGS[f][1]}">${FLAGS[f][0]}</span>` : '').join('');
const list = () => D.stocks;
const NOTCRYPTO = ['tokenized', 'robotics'];   /* not crypto companies: left out of the "small crypto stocks" counts and averages */
const core = () => D.stocks.filter((s) => !s.ref && !NOTCRYPTO.includes(s.g));
const inGroup = (g) => (g === 'tokenized' ? D.stocks.filter((s) => s.tok) : NOTCRYPTO.includes(g) ? D.stocks.filter((s) => s.g === g) : core().filter((s) => s.g === g));
/* outside links: official websites, platforms, exchanges (MTG, 12 Dec 2026: "make it easy to go to the buy page") */
const PLAT = {
  ee: ['EasyEquities', 'https://www.easyequities.co.za/'],
  ib: ['Interactive Brokers', 'https://www.interactivebrokers.com/'],
  absa: ['Absa Smart Account', 'https://www.absa.co.za/personal/save-invest/stockbroker-and-portfolio-management/smart-account/'],
};
const out = (u, n, cls = 'btn gh', spons = false) => `<a class="${cls}" href="${esc(u)}" target="_blank" rel="${spons ? 'sponsored noopener' : 'noopener'}">${esc(n)}<span class="ar" aria-hidden="true">↗</span><span class="sr"> (opens in a new tab)</span></a>`;
const linkBtn = ([n, u, sp], cls) => /^https?:/.test(u) ? out(u, n, cls, sp) : `<a class="${cls}" href="${esc(u)}">${esc(n)}</a>`;
/* the REAL share, on platforms whose own page shows that company (MTG, 20 Dec 2026: "include the buy button or buttons for where real
   stocks can be purchased, besides on Binance ... on 2 or up to 3 platforms"). data.json "real" comes from _build/platforms.json via
   _build/platforms.py: never add a platform without checking its own page. Plain links, no referral codes. */
const RP = { ee: 'EasyEquities', etoro: 'eToro', xtb: 'XTB' };
const realOf = (s) => (s.real || []).filter(([k]) => RP[k]);
const realBtn = (s, [k, u, lab], cls) => `<a class="${cls}" href="${esc(u)}" target="_blank" rel="noopener"><span class="sr">Buy ${esc(s.t)} on </span>${esc(RP[k])}${lab ? `<small class="rl2">${esc(lab)}</small>` : ''}<span class="ar" aria-hidden="true">↗</span><span class="sr"> (opens in a new tab)</span></a>`;
const realBtns = (s, first = 'btn') => realOf(s).map((r, i) => realBtn(s, r, i ? 'btn gh' : first)).join('');
const realChk = (s) => (s && s.realChecked ? dLong(s.realChecked) : D && D.realChecked ? dLong(D.realChecked) : '');   /* a stock added later carries its own check date */
const REALNOTE = 'Links to third-party platforms. Availability depends on your country, so check on the platform that you are buying the share itself, not a CFD. Not financial advice.';
/* under every company card (the card itself is a button, so the links sit just below it) */
function realRow(s) {
  const r = realOf(s);
  return `<div class="pbuy">${r.length ? `<span class="pbl">🛒 Buy the real share on</span><div class="gl">${realBtns(s, 'btn gh')}</div>` : `<span class="pbl">${s.ib ? `🛒 Interactive Brokers lists the real share: <a href="#s-${esc(s.t)}">how to buy, in the profile</a>` : `🛒 No platform we checked lists the real share yet: <a href="#s-${esc(s.t)}">other routes in the profile</a>`}</span>`}</div>`;
}
function plats(s) {
  if (s.g === 'jse') return [PLAT.ee, PLAT.absa];
  if (/Hong Kong|TSX Venture|Tokyo|London/.test(s.x)) return [PLAT.ib];
  return s.ib ? [PLAT.ib, PLAT.ee] : [PLAT.ee, PLAT.ib];   /* ib: confirmed on Interactive Brokers' own stock list, EasyEquities not */
}

/* ---------- navigation ---------- */
function nav() {
  const a = (cls) => VIEWS.map(([k, n, i]) => `<a href="#${k}" data-v="${k}"><svg viewBox="0 0 24 24" aria-hidden="true">${i}</svg>${n}${cls && D ? `<span class="n">${count(k)}</span>` : ''}</a>`).join('');
  $('#snav').innerHTML = a(true);
  $('#tabs').innerHTML = a(false) + '<a href="/path-to-1/"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="8" r="6"/><path d="M18.09 10.37A6 6 0 1 1 10.34 18"/><path d="M7 6h1v4"/></svg>Coins: Path to $1</a>';
}
function count(k) { if (!D) return ''; if (k === 'screener') return D.stocks.length; if (k === 'tokenized') return D.stocks.filter((s) => s.tok).length; if (D.groups[k]) return D.stocks.filter((s) => s.g === k).length; if (k === 'etfs') return D.etfs.length; return ''; }
function route() {
  const h = decodeURIComponent(location.hash.slice(1));
  if (h.startsWith('s-')) { const t = h.slice(2).toUpperCase(), hit = D && D.stocks.find((s) => s.t === t || (s.tok && s.tok.t === t)); if (hit) { openStock(hit.t, false); return; } }
  if (S.open) closeStock(false);
  const alias = { coins: 'buy' }, v = VIEWS.some(([k]) => k === h) ? h : alias[h] || 'overview';
  S.view = v; if (D) volumes();
  document.querySelectorAll('.view').forEach((el) => { el.hidden = el.id !== 'v-' + v; });
  const el = $('#v-' + v);
  const lab = VIEWS.find(([k]) => k === v)[1];
  $('#vt').innerHTML = `<span class="tl">${el.dataset.t}</span><span class="ts">${lab}</span>`; $('#vs').textContent = el.dataset.sub;
  document.querySelectorAll('[data-v]').forEach((a) => { if (a.dataset.v === v) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  const tab = $('#tabs [aria-current=page]'); if (tab) tab.scrollIntoView({ block: 'nearest', inline: 'center' });
  if (h && h === v) window.scrollTo({ top: 0 });
  if (h === 'coins') { const c = $('#coinbuy'); if (c) setTimeout(() => c.scrollIntoView({ block: 'start' }), 50); }
}

/* ---------- renderers ---------- */
function renderAll() {
  if (!D) return;
  focus(); overview(); ranking(); screener(); miners(); exchanges(); treasury(); tokenized(); robotics(); etfs(); buy(); risk(); research();
  if (S.open) fillStock(S.open, true);
  ['USD', 'ZAR'].forEach((c) => $('#c-' + c.toLowerCase()).setAttribute('aria-pressed', S.ccy === c));
}

/* ---------- in focus (MTG, 12 Dec 2026: CNTN is his number one priority) ---------- */
function focus() {
  const el = $('#focus'); if (!el) return;
  el.innerHTML = D.stocks.filter((s) => s.feature).map((s) => {
    const m = metric(s), c = coin(s.coin), cp = coinPx(s.coin), cl = c && live(c.y), l = live(s.y);
    const cpx = cp == null ? 'n/a' : money(cp, S.ccy, S.ccy === 'ZAR' ? 3 : 4);
    const st = [
      [`${c ? c.n : s.coin} (${s.coin}), live`, `<b>${cpx}</b> ${cl ? pctPill(cl.ch) : ''}`, c && c.peak && cp ? peakTxt(s.coin, 'short') : ''],
      ['Market value, live', `<b>${big(mcUSD(s))}</b>`, `${esc(s.shares ? s.shares.split(' (')[0] : '')} shares counted`],
      [`Its ${s.coin}, live`, `<b>${big(coinUSD(s))}</b>`, `${(s.held / 1e9).toFixed(2)}bn ${esc(s.coin)} (${esc(s.heldDate)})`],
      ['mNAV', `<b>${esc(m.h)}</b>`, 'Share value per $1 of coins'],
      ['Cash and debt', `<b>${esc(s.cashShort || s.cash)}</b>`, esc(s.debt)],
      ['Since 11 Dec', pctTxt(since(s)), `${esc(s.coin)} ${cp && c && c.px ? sign((cp / c.px - 1) * 100) + '%' : 'n/a'}`],
    ];
    return `<section class="focus" aria-labelledby="fh-${s.t}">
 <div class="fl">
  <p class="eb"><span class="dot" aria-hidden="true"></span>In focus</p>
  <h2 id="fh-${s.t}">${esc(s.t)} <small>${esc(s.n)}</small></h2>
  <p class="fw">${esc(s.focus || s.what)}</p>
  <div class="fp"><span class="p">${px(s)}</span>${pctPill(day(s))}</div>
  <p class="ft">${l ? 'Live, ' + new Date(l.t * 1000).toLocaleString('en-ZA', { dateStyle: 'medium', timeStyle: 'short' }) : 'Research price, 11 Dec 2026'} · ${esc(s.x)}</p>
  <div class="fsp" data-sp="${s.t}">${sparkSvg(S.spark[s.t])}</div>
 </div>
 <div class="fg">${st.map(([a, b, c2]) => `<div><span>${a}</span>${b}<small>${c2}</small></div>`).join('')}</div>
 <div class="fb">${(s.guide || []).map((g, i) => linkBtn(g, i ? 'btn gh' : 'btn')).join('')}${s.web ? out(s.web, 'Official website') : ''}<button type="button" class="btn gh" data-s="${s.t}">Full profile and chart</button><a class="btn gh" href="/canton-weekly/">Canton Coin weekly</a></div>
</section>`;
  }).join('');
  D.stocks.filter((s) => s.feature && !S.spark[s.t]).forEach(async (s) => {
    S.spark[s.t] = 'wait';
    try {
      const r = await fetch(`${API}/chart?s=${encodeURIComponent(s.y)}&r=1mo`); if (!r.ok) throw new Error('chart');
      const j = await r.json(); S.spark[s.t] = j;
      const b = document.querySelector(`[data-sp="${s.t}"]`); if (b) b.innerHTML = sparkSvg(j);
    } catch (e) { S.spark[s.t] = 'fail'; }
  });
}
function sparkSvg(j) {
  if (!j || !j.c || j.c.length < 2) return '';
  const c = j.c, w = 320, h = 64, mn = Math.min(...c), mx = Math.max(...c), r = mx - mn || 1;
  const pts = c.map((v, i) => `${(i / (c.length - 1) * w).toFixed(1)},${(h - 4 - (v - mn) / r * (h - 8)).toFixed(1)}`).join(' ');
  const up = c[c.length - 1] >= c[0], col = up ? '#46e08f' : '#ff7a6b', chg = (c[c.length - 1] / c[0] - 1) * 100;
  return `<svg viewBox="0 0 ${w} ${h}" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="fsg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="${col}" stop-opacity=".3"/><stop offset="1" stop-color="${col}" stop-opacity="0"/></linearGradient></defs><polygon points="0,${h} ${pts} ${w},${h}" fill="url(#fsg)" stroke="none"/><polyline points="${pts}" fill="none" stroke="${col}" stroke-width="2" vector-effect="non-scaling-stroke"/></svg><span>Last month ${pctTxt(chg)}</span>`;
}

function overview() {
  const b = coinPx('BTC'), bl = live('BTC-USD');
  const cs = core(), ups = cs.filter((s) => day(s) > 0).length, dns = cs.filter((s) => day(s) < 0).length;
  const same = cs.filter((s) => !s.pxd), avgSince = same.reduce((a, s) => a + since(s), 0) / same.length;
  $('#find').innerHTML = `${peakTxt('BTC', 'long')} ${S.ok ? `In the latest session, ${ups} of ${cs.length} small crypto stocks rose and ${dns} fell.` : 'Showing research prices until the live feed connects.'}`;
  const k = [];
  k.push(kpi('Bitcoin', money(b), bl ? pctPill(bl.ch) : '', peakTxt('BTC', 'short'), true));
  [['ETH', 'Ether'], ['SOL', 'Solana']].forEach(([c, n]) => { const l = live(coin(c).y); k.push(kpi(n, money(coinPx(c)), l ? pctPill(l.ch) : '', `Since 11 Dec: ${sign((coinPx(c) / coin(c).px - 1) * 100)}%`)); });
  const z = live('ZAR=X');
  k.push(kpi('Rand per dollar', 'R' + fx('ZAR').toFixed(2), z ? pctPill(z.ch) : '', 'A rising number means a weaker rand'));
  const tot = ups + dns || 1;
  k.push(kpi('Stocks up, latest session', `${ups} of ${cs.length}`, '', `<div class="ud"><i style="width:${ups / tot * 100}%;background:var(--up)"></i><i style="width:${dns / tot * 100}%;background:var(--dn)"></i></div><div class="f">${dns} down. Average since 11 Dec: ${sign(avgSince)}%</div>`, false, true));
  $('#kpis').innerHTML = k.join('');

  const withDay = cs.filter((s) => day(s) != null).sort((a, b) => day(b) - day(a));
  const row = (s) => `<button type="button" class="mvr" data-s="${s.t}"><span><b>${esc(s.n)}</b><small>${esc(s.t)} · ${px(s)}</small></span>${pctPill(day(s))}</button>`;
  $('#movers').innerHTML = withDay.length ? `<div class="mcols"><div><h3>Up the most</h3><div class="mv">${withDay.slice(0, 4).map(row).join('')}</div></div><div><h3>Down the most</h3><div class="mv">${withDay.slice(-4).reverse().map(row).join('')}</div></div></div>` : '<p class="cap">Waiting for live prices.</p>';

  const rows = Object.keys(D.groups).map((g) => { const m = inGroup(g).filter((s) => !s.pxd); return [D.groups[g].n, m.length ? m.reduce((a, s) => a + since(s), 0) / m.length : null]; }).filter((r) => r[1] != null);   /* a group with no 11 Dec prices has no average */
  rows.push(['Bitcoin', (b / coin('BTC').px - 1) * 100]);
  const mx = Math.max(5, ...rows.map((r) => Math.abs(r[1])));
  $('#since').innerHTML = `<div class="bars">${rows.map(([n, v]) => divBar(n, v, mx, n === 'Bitcoin')).join('')}</div>`;

  $('#groups').innerHTML = Object.entries(D.groups).map(([g, x]) => {
    const m = inGroup(g), tot = m.reduce((a, s) => a + mcUSD(s), 0), dd = m.filter((s) => day(s) != null), av = dd.length ? dd.reduce((a, s) => a + day(s), 0) / dd.length : null;
    return `<a class="grp" href="#${g === 'jse' ? 'buy' : g}"><h3>${esc(x.n)}</h3><p>${esc(x.line)}</p><div class="row"><span><b>${m.length}</b> ${m.length === 1 ? 'company' : 'companies'}</span><span><b>${big(tot)}</b> total</span><span>Day ${av == null ? 'n/a' : pctTxt(av)}</span><span class="go">Open</span></div></a>`;
  }).join('');

  const today = new Date(); today.setHours(0, 0, 0, 0);
  let nextDone = false;
  // A passed date shows as Done for 7 days, then drops off. Month-only dates count from the end of that month.
  const shown = D.events.filter((e) => {
    const [y, m, d] = e.d.split('-').map(Number), last = e.approx ? new Date(y, m, 0) : new Date(y, m - 1, d);
    return Math.round((today - last) / 864e5) <= 7;
  });
  $('#tl').innerHTML = !shown.length ? '<li><span class="d">&nbsp;</span><span>No dates to watch right now.</span></li>' : shown.map((e) => {
    const [y, m, d] = e.d.split('-').map(Number), dt = new Date(y, m - 1, d), days = Math.round((dt - today) / 864e5);
    const done = days < 0, next = !done && !nextDone; if (next) nextDone = true;
    const when = e.approx ? dt.toLocaleDateString('en-ZA', { month: 'short', year: 'numeric' }) : dt.toLocaleDateString('en-ZA', { day: 'numeric', month: 'short', year: 'numeric' });
    const cd = done ? 'Done' : days === 0 ? 'Today' : days === 1 ? 'Tomorrow' : (e.approx ? 'About ' : '') + (days > 60 ? Math.round(days / 30.4) + ' months' : days + ' days');
    return `<li class="${done ? 'done' : next ? 'next' : ''}"><span class="d">${when}<small>${cd}</small></span><span>${esc(e.t)}${e.s ? ` <button type="button" class="tag n" data-s="${e.s}" style="border:0">${e.s}</button>` : ''}</span></li>`;
  }).join('');
}
/* the main page ranking: every stock, strongest to riskiest (MTG, 20 Dec 2026) */
function ranking() {
  const el = $('#ranklist'); if (!el) return;
  const all = D.stocks.slice().sort(byRank), rows = S.rkAll ? all : all.slice(0, 10);
  el.innerHTML = rows.map((s) => { const a = athOf(s), l = atlOf(s);
    return `<li><button type="button" class="rr" data-s="${s.t}"><span class="no">${s.sc.n}</span><span class="nm"><b>${esc(s.n)}</b><small>${esc(s.t)} · ${esc(D.groups[s.g].n)}</small></span><span class="rk ${TIER[s.sc.l]}" title="${esc(s.sc.l)}">${TEMO[s.sc.l]} <b>${s.sc.s}</b></span><span class="pq"><b>${px(s)}</b>${pending(s) ? `<span class="pill mu">Lists ${listDay(s)}</span>` : pctPill(day(s))}</span><span class="ea"><span>${a ? (a.isNew ? '<b class="up">New ATH now</b>' : `ATH <b>${pxR(s, a.v)}</b>`) : 'ATH n/a'}</span> <span>${l ? (l.isNew ? '<b class="dn">New ATL now</b>' : `ATL <b>${pxR(s, l.v)}</b>`) : 'ATL n/a'}</span></span>${xCol(s)}</button></li>`; }).join('');
  const b = $('#rkmore'); b.textContent = S.rkAll ? 'Show the top 10 only' : `Show all ${all.length} stocks`; b.setAttribute('aria-expanded', String(S.rkAll));
  const cnt = {}; all.forEach((s) => { cnt[s.sc.l] = (cnt[s.sc.l] || 0) + 1; });
  $('#rksum').innerHTML = Object.keys(TIER).map((k) => `<span class="rk ${TIER[k]}">${TEMO[k]} ${esc(k)} <b>${cnt[k] || 0}</b></span>`).join('');
}
function kpi(k, v, p, f, gold, raw) {
  return `<div class="kpi${gold ? ' gold' : ''}"><div class="k">${k}</div><div class="v">${v}</div>${p}${raw ? f : `<div class="f">${f}</div>`}</div>`;
}
function divBar(n, v, mx, btc) {
  const z = 50, w = Math.min(50, Math.abs(v) / mx * 50), l = v >= 0 ? z : z - w;
  return `<div class="br"><div class="lb"><b>${esc(n)}</b>${pctTxt(v)}</div><div class="dv"><div class="in"><span class="z" style="left:${z}%"></span><i class="${btc ? 'btc' : v >= 0 ? 'up' : 'dn'}" style="left:${l}%;width:${Math.max(w, .6)}%"></i></div></div></div>`;
}

function screener() {
  const q = S.search.trim().toLowerCase();
  let rows = list().filter((s) => (S.grp === 'all' || (S.grp === 'tokenized' ? !!s.tok : s.g === S.grp)) && (!S.flt || s.flags.includes(S.flt)) && (!q || (s.n + ' ' + s.t + ' ' + s.y + ' ' + s.x + (s.tok ? ' ' + s.tok.t + ' ' + s.tok.n : '')).toLowerCase().includes(q)));
  const key = { rk: (s) => (s.sc ? s.sc.n : 999), ath: (s) => xAth(s) ?? (S.dir < 0 ? -1 : 1e9), n: (s) => s.n.toLowerCase(), p: usdPx, ch: (s) => day(s) ?? -1e9, si: (s) => since(s) ?? -1e9, mc: mcUSD, sh: (s) => soG(s) ?? -1e9, m: (s) => metric(s).v ?? -1e9 }[S.sort];
  rows.sort((a, b) => { const x = key(a), y = key(b); return (x > y ? 1 : x < y ? -1 : 0) * (S.sort === 'n' ? -S.dir : S.dir); });
  $('#count').textContent = `${rows.length} of ${list().length} companies` + (S.ok ? '' : ' (research prices)');
  document.querySelectorAll('#tbl th').forEach((th) => { const b = th.querySelector('button'); if (b && b.dataset.k === S.sort) th.setAttribute('aria-sort', (S.sort === 'n' ? -S.dir : S.dir) > 0 ? 'ascending' : 'descending'); else th.removeAttribute('aria-sort'); });
  $('#rows').innerHTML = rows.map((s) => { const m = metric(s); return `<tr data-s="${s.t}" tabindex="0"><td class="co"><b>${esc(s.n)}</b><small>${esc(s.t)} · ${esc(s.x)} · ${esc(D.groups[s.g].n)}</small></td><td class="r">${rkBadge(s, true)}<br><small class="mu">#${s.sc ? s.sc.n : ''} ${s.sc ? esc(s.sc.l) : ''}</small></td><td class="r"><b>${px(s)}</b>${usdNote(s)}${isLive(s) || pending(s) ? '' : '<br><small class="mu">research</small>'}</td><td class="r">${xCol(s)}</td><td class="r">${athAtlCell(s)}</td><td class="r">${dayPill(s)}</td><td class="r">${pctTxt(since(s))}${s.pxd ? `<br><small class="mu">${s.lists ? 'since offer price' : 'since ' + esc(s.pxd)}</small>` : ''}</td><td class="r"><b>${big(mcUSD(s))}</b></td><td class="r"><b>${soNow(s)}</b>${soSince(s) ? `<br><small class="mu">${soSince(s)}</small>` : ''}</td><td class="km"><b>${esc(m.h)}</b><small>${esc(m.l)}</small></td><td>${tags(s)}</td></tr>`; }).join('') || '<tr><td colspan="11" class="mu">No company matches. Clear the search or the filters.</td></tr>';
  $('#mcards').innerHTML = rows.map((s) => { const m = metric(s); return `<button type="button" class="sc" data-s="${s.t}"><div class="t"><span><b>${esc(s.n)}</b><small>${esc(s.t)} · ${esc(s.x)}</small></span><span class="pr"><b>${px(s)}</b><br>${dayPill(s)}${usdNote(s)}</span></div><div class="rkl">${rkBadge(s)}</div><div class="st"><div><span>${mcLab(s)}</span><b>${big(mcUSD(s))}</b></div><div><span>${esc(sinceLab(s))}</span>${pctTxt(since(s))}</div><div><span>${esc(m.l)}</span><b>${esc(m.h)}</b></div></div><div class="ext">${extTiles(s)}</div>${soLine(s)}<div>${tags(s)}</div></button>`; }).join('') || '<p class="cap">No company matches. Clear the search or the filters.</p>';
}
function athAtlCell(s) {
  const a = athOf(s), l = atlOf(s);
  return `${a ? `<small class="mu">ATH</small> <b>${pxR(s, a.v)}</b> <small class="${a.isNew ? 'up' : 'mu'}">${a.isNew ? 'new' : ('−' + farTxt(a.p, a.v)).replace('−over ', 'over −')}</small>` : '<small class="mu">ATH n/a</small>'}<br>${l ? `<small class="mu">ATL</small> <b>${pxR(s, l.v)}</b> <small class="${l.isNew ? 'dn' : 'mu'}">${l.isNew ? 'new' : '+' + farTxt(l.p, l.v)}</small>` : '<small class="mu">ATL n/a</small>'}`;
}
function chipsInit() {
  const g = [['all', 'All']].concat(Object.entries(D.groups).map(([k, v]) => [k, v.n]));
  $('#gchips').innerHTML = g.map(([k, n]) => `<button type="button" data-g="${k}" aria-pressed="${S.grp === k}">${esc(n)}</button>`).join('');
  const f = ['contracts', 'nodebt', 'profit', 'under1', 'debt', 'loss'];
  $('#fchips').innerHTML = f.map((k) => `<button type="button" data-f="${k}" aria-pressed="${S.flt === k}">${FLAGS[k][0]}</button>`).join('');
}

function pcard(s, extra = '') {
  const m = metric(s);
  return `<div class="pcw"><button type="button" class="pc${s.feature ? ' feat' : ''}" data-s="${s.t}">${s.feature ? '<span class="fx">In focus</span>' : ''}<div class="t"><span><b>${esc(s.n)}</b><small>${esc(s.t)} · ${esc(s.x)}${s.since ? ' · ' + esc(s.since) : ''}</small></span><span class="pr"><b>${px(s)}</b><br>${dayPill(s)}${usdNote(s)}</span></div><div class="rkl">${rkBadge(s)}</div><p>${esc(s.what)}</p>${extra}<div class="ext">${extTiles(s)}</div><div>${tags(s)}</div><div class="st"><div><span>${mcLab(s)}</span><b>${big(mcUSD(s))}</b></div><div><span>${esc(sinceLab(s))}</span>${pctTxt(since(s))}</div><div><span>${esc(m.l)}</span><b>${esc(m.h)}</b></div></div>${soLine(s)}<span class="more">Full profile</span></button>${realRow(s)}</div>`;
}

/* tokenized stocks: the real share and its token side by side, live (MTG, 16 Dec 2026) */
function tokNow(s) {
  const l = s.tok.y ? live(s.tok.y) : null, p = l ? l.p : null, sp = price(s);
  return { p, ch: l ? l.ch : null, gap: p != null && sp ? (p / sp - 1) * 100 : null };
}
const gapTxt = (g) => (g == null ? 'n/a' : Math.abs(g) < 0.05 ? '0.0%' : (g > 0 ? '+' : '−') + Math.abs(g).toFixed(1) + '%');
const caBtn = (ca) => `<button type="button" class="cacode" data-copy="${esc(ca)}" data-label="${esc(ca)}" data-done="Copied ✔️" aria-label="Copy contract ${esc(ca)}">${esc(ca)}</button>`;
const caBox = (s) => s.tok.ca ? `<div class="ca"><span>Official ${esc(s.tok.t)} contract (BNB Chain)</span>${caBtn(s.tok.ca)}<div class="gl"><button type="button" class="btn gh" data-copy="${esc(s.tok.ca)}" data-label="Copy contract" data-done="Copied">Copy contract</button>${out('https://bscscan.com/token/' + s.tok.ca, 'Check on BscScan')}</div><p>Tokens with the same name made by others exist. Buy on Binance, or check this address before you buy anywhere else.</p></div>` : '';
const tokBtns = (s) => out(s.tok.trade, `Trade ${s.tok.t} on ${s.tok.on}`, 'btn') + out(s.tok.join, `Open a ${s.tok.on} account`, 'btn gh', true);
/* strongest to riskiest, like every other list (20 Dec 2026) */
const tokOrder = () => D.stocks.filter((s) => s.tok).sort(byRank);
function tokenized() {
  const el = $('#tokcards'); if (!el) return;
  const ts = tokOrder().filter((s) => s.tok.ca);
  $('#catable').innerHTML = `<h2>All official contracts (BNB Chain)</h2><p class="cap">Tap an address to copy it. Each one was checked on the blockchain: it belongs to Binance's official bStocks family. Tokens with the same name made by others exist, so paste the address in your wallet rather than searching by name.</p><div class="calist">${ts.map((s) => `<div><b>${esc(s.tok.t)}<small>${esc(s.n)}</small></b>${caBtn(s.tok.ca)}<div class="gl">${out('https://bscscan.com/token/' + s.tok.ca, 'BscScan')}</div></div>`).join('')}</div>`;
  el.innerHTML = tokOrder().map((s) => { const k = tokNow(s), sl = live(s.y);
    return `<div class="card"><h2>${esc(s.n)}: ${esc(s.tok.t)} on ${esc(s.tok.on)}</h2><div class="rkl">${rkBadge(s)}</div><p class="cap">${esc(s.focus || s.what)}</p><div class="ext" style="margin-bottom:12px">${extTiles(s)}</div>
<div class="tkw"><div><small>The real share, ${esc(s.t)} (${esc(s.x)})</small><div class="pz">${money(price(s), S.ccy, 2)}</div>${pctPill(day(s))} <small style="display:inline">${sl ? 'last trade ' + new Date(sl.t * 1000).toLocaleString('en-ZA', { dateStyle: 'medium', timeStyle: 'short' }) : 'research price'}</small></div>
<div class="gap"><span>Token vs share<b>${s.tok.y ? gapTxt(k.gap) : 'on Binance'}</b>1 token = 1 share</span></div>
<div class="tk"><small>The token, ${esc(s.tok.t)} (${esc(s.tok.on)}, 24/7)</small>${s.tok.y ? `<div class="pz">${k.p == null ? 'n/a' : money(k.p, S.ccy, 2)}</div>${pctPill(k.ch)} <small style="display:inline">on ${esc(s.tok.on)} since ${esc(s.tok.since)}</small>` : `<div class="pz" style="font-size:22px">Price on ${esc(s.tok.on)}</div><small>No reliable live feed for this token: check its price on ${esc(s.tok.on)}. 1 token follows 1 share.</small>`}</div></div>
<div class="kv"><div><span>Market value, live</span><b>${big(mcUSD(s))}</b></div>${s.ipo ? `<div><span>Vs $${s.ipo} IPO price</span><b>${sign((price(s) / s.ipo - 1) * 100)}%</b></div>` : `<div><span>Vs $${s.hi52.toLocaleString('en-US', { minimumFractionDigits: s.hi52 % 1 ? 2 : 0, maximumFractionDigits: 2 })} 52-week high</span><b>${sign((price(s) / s.hi52 - 1) * 100)}%</b></div>`}${s.cash ? `<div><span>${s.debtUsd === undefined ? 'Cash' : 'Cash and debt'}</span><b>${esc(s.cashShort || s.cash)} cash${s.debtUsd > 0 ? ', ' + big(s.debtUsd) + ' debt' : s.debtUsd === 0 ? ', no borrowing' : ''}</b></div>` : ''}<div><span>Since 11 Dec</span>${pctTxt(since(s))}</div>${s.coin ? `<div><span>Its ${s.held >= 1e6 ? (s.held / 1e6).toFixed(2) + 'm' : (s.held / 1e3).toFixed(1) + 'k'} ${esc(s.coin)}, live</span><b>${big(coinUSD(s))}</b></div><div><span>mNAV (value ÷ coins)</span><b>${esc(metric(s).h)}</b></div>` : ''}<div class="w"><span>${s.coin ? 'Latest holdings' : 'Latest results'}</span><b>${esc(s.res)}</b></div></div>
<div class="gl">${tokBtns(s)}<button type="button" class="btn gh" data-s="${s.t}">Full profile and chart</button>${s.web ? out(s.web, 'Official website') : ''}</div>${realOf(s).length ? `<div class="pbuy in"><span class="pbl">🛒 Prefer the real ${esc(s.t)} share, not the token? Buy it on</span><div class="gl">${realBtns(s, 'btn gh')}</div><p class="rnote">${esc(REALNOTE)}</p></div>` : ''}${caBox(s)}</div>`; }).join('');
}

function miners() {
  const ms = D.stocks.filter((s) => s.g === 'miners');
  const c = ms.filter((s) => s.contract).sort((a, b) => b.contract / mcUSD(b) - a.contract / mcUSD(a));
  /* each row has its own scale (17 Dec 2026): CoreWeave's $132bn backlog would shrink the small miners' bars to nothing on one shared scale */
  $('#conchart').innerHTML = `<div class="cb">${c.map((s) => { const mc = mcUSD(s), mx = Math.max(s.contract2 || s.contract, mc); return `<div><div class="lb"><span><b>${esc(s.n)}</b> <small class="mu">${s.t}</small></span><span class="mult">${(s.contract / mc).toFixed(1)}x</span></div><div class="hb"><i class="mc" style="width:${mc / mx * 100}%"></i></div><small>Market value ${big(mc)}</small><div class="hb" style="margin-top:6px">${s.contract2 ? `<i class="ex" style="width:${s.contract2 / mx * 100}%"></i>` : ''}<i class="ct" style="width:${s.contract / mx * 100}%"></i></div><small>Signed: ${big(s.contract)}${s.contract2 ? ' (up to ' + big(s.contract2) + ' if phase 2 starts)' : ''}. ${esc(s.contractNote)}</small></div>`; }).join('')}</div>`;
  const b = coinPx('BTC'), avg = 75500, lo = 0, hi = 100000, pos = (v) => Math.max(1, Math.min(99, (v - lo) / (hi - lo) * 100));
  const marks = [[42100, 'American Bitcoin', 'b'], [59204, 'Cango cash cost', 't'], [75500, 'Listed miners avg', 'b'], [90681, 'Cango all-in', 't']];
  $('#costcap').innerHTML = `Bitcoin at <b>${money(b, 'USD')}</b> is <b class="${b < avg ? 'dn' : 'up'}">${Math.abs((b / avg - 1) * 100).toFixed(0)}% ${b < avg ? 'below' : 'above'}</b> the average cash cost of listed miners (about $75,500 in Q2 2026). That is why plain mining loses money and AI rent matters.`;
  $('#costchart').innerHTML = `<div class="scale"><div class="ax"></div>${marks.map(([v, n, p]) => `<div class="mk ${p}" style="left:${pos(v)}%"><span><b>$${(v / 1000).toFixed(1)}k</b>${n}</span></div>`).join('')}<div class="mk now t" style="left:${pos(b)}%"><span><b>Live BTC $${(b / 1000).toFixed(1)}k</b></span></div></div>`;
  $('#g-miners').innerHTML = ms.sort(byRank).map((s) => pcard(s)).join('');
}

function exchanges() {
  const xs = D.stocks.filter((s) => s.g === 'exchanges');
  const ip = xs.filter((s) => s.ipo).map((s) => [s, (price(s) / s.ipo - 1) * 100]).sort((a, b) => b[1] - a[1]);
  const lo = Math.min(-100, ...ip.map((x) => x[1])), hi = Math.max(50, ...ip.map((x) => x[1])), z = -lo / (hi - lo) * 100;
  $('#ipochart').innerHTML = `<div class="bars">${ip.map(([s, v]) => { const w = Math.abs(v) / (hi - lo) * 100, l = v >= 0 ? z : z - w; return `<button type="button" class="br" data-s="${s.t}" style="background:none;border:0;padding:0;text-align:left;width:100%"><div class="lb"><span><b>${esc(s.n)}</b> <small class="mu">${s.t} · IPO ${px(s, s.ipo)}, now ${px(s)}${s.ref ? ' · reference' : ''}</small></span>${pctTxt(v)}</div><div class="dv"><div class="in"><span class="z" style="left:${z}%"></span><i class="${v >= 0 ? 'up' : 'dn'}" style="left:${l}%;width:${Math.max(w, .6)}%"></i></div></div></button>`; }).join('')}</div>`;
  $('#g-exchanges').innerHTML = xs.sort(byRank).map((s) => pcard(s, s.res ? `<p class="mu" style="font-size:13px">${esc(s.res)}</p>` : '')).join('');
}

function treasury() {
  const ts = D.stocks.filter((s) => s.g === 'treasury');
  const r = ts.map((s) => [s, metric(s).v]).filter((x) => x[1] != null).sort((a, b) => a[1] - b[1]);
  const mx = Math.max(1.4, ...r.map((x) => x[1]));
  $('#mnavchart').innerHTML = `<div class="cb mn">${r.map(([s, v]) => {
    const cv = coinUSD(s), net = s.debtUsd && cv ? (cv - s.debtUsd) : null;
    const note = s.mnavResearch ? 'research figure' : `${s.held.toLocaleString('en-US')} ${s.coin} worth ${big(cv)}${s.debtUsd ? ', debt ' + big(s.debtUsd) : ''}${net != null && net <= 0 ? ': debt exceeds the coins' : ''}`;
    return `<button type="button" data-s="${s.t}" style="background:none;border:0;padding:0;text-align:left;width:100%;color:inherit"><div class="lb"><span><b>${esc(s.n)}</b> <small>${s.t}</small>${s.feature ? ' <span class="fx">In focus</span>' : ''}</span><span class="mult">${v.toFixed(2)}</span></div><div class="hb"><span class="one" style="left:${1 / mx * 100}%"></span><i class="${net != null && net <= 0 ? 'c' : v < 1 ? 'a' : 'b'}" style="width:${Math.min(100, v / mx * 100)}%"></i></div><small>${note}</small></button>`;
  }).join('')}</div>`;
  const below = r.filter((x) => x[1] < 1).length;
  $('#mnavcap').innerHTML = `Market value divided by coins held times the live coin price. The light line marks 1.0. <b>${below} of ${r.length}</b> trade below the value of their coins right now. Red: debt is larger than the coins.`;
  $('#g-treasury').innerHTML = ts.sort(byRank).map((s) => pcard(s, `<p class="mu" style="font-size:13px">${s.held.toLocaleString('en-US')} ${esc(s.coin)} (${esc(s.heldDate)}). ${esc(s.debt)}</p>`)).join('');
}

/* robot makers (MTG, 23 Dec 2026: Agility Robotics, "Put it on my stocks radar page", then "All five" for Geek+, WeRide, AEVEX, Kraken
   Robotics and Hesai): not crypto companies, and labelled so */
function robotics() {
  $('#g-robotics').innerHTML = D.stocks.filter((s) => s.g === 'robotics').sort(byRank).map((s) => pcard(s, s.res ? `<p class="mu" style="font-size:13px">${esc(s.res)}</p>` : '')).join('');
}

function etfs() {
  const ep = (e) => { const l = live(e.t); return l ? l.p : Infinity; };
  $('#g-etfs').innerHTML = D.etfs.slice().sort((a, b) => ep(a) - ep(b)).map((e) => { const l = live(e.t); return `<div class="pc etf" style="cursor:default"><div class="t"><span><b>${esc(e.t)}</b><small>${esc(e.n)}</small></span><span class="pr"><b>${l ? '$' + l.p.toFixed(2) : 'n/a'}</b><br>${pctPill(l ? l.ch : null)}</span></div><p>${esc(e.holds)}</p><div class="st"><div><span>Yearly fee</span><b>${esc(e.fee)}</b></div><div style="grid-column:span 2"><span>2026 data point</span><b style="font-size:13.5px">${esc(e.pt)}</b></div></div><p class="shl"><span>Fund shares outstanding</span> <b>${e.so && e.so.n ? cnt(e.so.n) : 'n/a'}</b> · ${e.so && e.so.n ? `${dLong(e.so.d)}, <a href="${esc(e.so.u)}" target="_blank" rel="noopener">${esc(e.so.src)}</a>` : esc(e.so && e.so.na || 'not found')}</p><div class="eb2">${e.web ? out(e.web, 'Fund website') : ''}${out(PLAT.ee[1], 'Buy on EasyEquities')}${out(PLAT.ib[1], 'Interactive Brokers')}</div><a class="more" href="https://finance.yahoo.com/quote/${encodeURIComponent(e.t)}/" target="_blank" rel="noopener">Live quote on Yahoo Finance</a></div>`; }).join('');
}

const ROUTES = [
  ['EasyEquities USD account', 'R1,000 to R10,000 in Nasdaq and NYSE shares', 'No minimum first deposit', 'About 3.8% for a full round trip (our arithmetic); R25 a month below Thrive Level 3', 'South African platform', true, [['Open EasyEquities', 'https://www.easyequities.co.za/']]],
  ['Interactive Brokers', 'TSX Venture, Tokyo, US OTC and UK Aquis shares', '$0 for a cash account', 'US shares $0.0035 a share, minimum $0.35, plus your bank\'s fee to send money abroad', 'Foreign regulators, not the FSCA', false, [['Open Interactive Brokers', 'https://www.interactivebrokers.com/']]],
  ['FNB Global Trader', 'Larger amounts: US, Toronto, London, Tokyo', 'About $10,000', '4 cents a share, minimum $20 per US trade', 'South African bank', false, [['Open FNB Global Trader', 'https://www.fnb.co.za/share-investing/globalTrader.html']]],
  ['Absa World Trader', 'Larger amounts', '$1,000 per market', 'Varies by market', 'South African bank', false, [['Open Absa World Trader', 'https://www.absa.co.za/personal/save-invest/stockbroker-and-portfolio-management/world-trader-account/']]],
  ['Investec offshore', 'Wealthy investors', '$300,000', 'Not checked', 'South African bank', false, [['Open Investec', 'https://www.investec.com/en_za/investment/investment-management/invest-offshore/offshore-stockbroking.html']]],
  ['eToro', 'Shares and crypto in one app', '$50 to $2,000, by country (conflicting figures)', 'About 0.5% currency conversion', 'UK FCA, not the FSCA', false, [['Open eToro', 'https://www.etoro.com/']]],
  ['XTB International', 'Real US shares in one app', 'No minimum deposit', '0% commission up to €100,000 of trades a month, then 0.2%; 0.5% currency conversion (XTB, Dec 2026)', 'Belize FSC, not the FSCA', false, [['Open XTB', 'https://www.xtb.com/int']]],
  ['VALR or Luno tokenized stocks', 'Large US shares as tokens, in rand', 'Small, fractional', 'Luno charged 1% a trade in 2025', 'FSCA-licensed', false, [['Open VALR', 'https://www.valr.com/invite/VAKM6VZY', true], ['Open Luno', 'https://www.luno.com/']]],
  ['Any JSE broker', 'Africa Bitcoin Corporation in rand', 'Depends on broker', 'Example: Absa Smart Account R75 a month and 0.40% brokerage, minimum R120 a trade', 'FSCA', false, [['Open EasyEquities (ZAR)', 'https://www.easyequities.co.za/'], ['Open Absa Smart Account', 'https://www.absa.co.za/personal/save-invest/stockbroker-and-portfolio-management/smart-account/']]],
];
function buy() {
  const a = Math.max(0, Number($('#amt').value) || 0), lim = $('#lim').checked, thr = $('#thr').checked, z = fx('ZAR');
  const rt = a * (lim ? 0.046 : 0.038), fee = thr ? 300 : 0, yr = a ? (rt + fee) / a * 100 : 0, usd = a / z * (1 - 0.019);
  $('#out').innerHTML = `<div class="hl"><span>Round trip costs</span><b>R${Math.round(rt).toLocaleString('en-US')}</b></div><div><span>Shares bought, about</span><b>$${Math.round(usd).toLocaleString('en-US')}</b></div><div><span>Thrive fee a year</span><b>R${fee}</b></div><div><span>First year, all in</span><b>${yr.toFixed(1)}%</b></div>`;
  $('#presets').querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(Number(b.dataset.a) === a)));
  const s = D.stocks.find((x) => x.g === 'jse'), p = price(s), mcR = mcLocal(s), btcR = coinPx('BTC') * s.held * z;
  $('#jse').innerHTML = `<h2>The JSE option: ${esc(s.n)}</h2><p class="cap">${esc(s.x)} · ${esc(s.since)}</p><div class="big">${px(s)} ${pctPill(day(s))}</div><div class="grid3"><div><span>Market value</span><b>R${(mcR / 1e6).toFixed(1)}m</b></div><div><span>Its ~${s.held} BTC, live</span><b>R${(btcR / 1e6).toFixed(2)}m</b></div><div><span>Value vs its bitcoin</span><b>${(mcR / btcR).toFixed(0)}x</b></div><div><span>Since 11 Dec</span>${pctTxt(since(s))}</div></div><p style="font-size:14.5px">The share price is not backed by its coins in any meaningful way. The FSCA fined its co-founder R5m and debarred him for 20 years (he denies wrongdoing and is appealing), and four of six directors resigned in October 2026. There is no JSE-listed bitcoin ETF yet.</p><button type="button" class="btn" data-s="${s.t}" style="border:0">Full profile</button>`;
  $('#routes').innerHTML = ROUTES.map(([n, g, m, c, r, best, links]) => `<div class="rt${best ? ' best' : ''}">${best ? '<span class="k">Simplest for small amounts</span>' : ''}<h3>${esc(n)}</h3><div><b>Good for:</b> ${esc(g)}</div><div><b>Minimum:</b> ${esc(m)}</div><div><b>Cost:</b> ${esc(c)}</div><div class="mu">${esc(r)}</div>${links ? `<div class="rl">${links.map((l, i) => linkBtn(l, i || !best ? 'btn gh' : 'btn')).join('')}</div>` : ''}</div>`).join('');
  coins();
}

/* 24h volume of the coins, from CoinGecko (the price service has none), asked only while the Buy view is open and at most every two minutes */
const CGID = { BTC: 'bitcoin', ETH: 'ethereum', SOL: 'solana', HYPE: 'hyperliquid', BNB: 'binancecoin', CC: 'canton-network', AVAX: 'avalanche-2', ZEC: 'zcash', XRP: 'ripple', ENA: 'ethena' };
const VOL = { t: 0, q: null, off: false };
async function volumes() {
  if (S.view !== 'buy' || Date.now() - VOL.t < 115000) return;
  VOL.t = Date.now();
  try {
    const r = await fetch('https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&include_24hr_vol=true&ids=' + Object.values(CGID).join(','), { cache: 'no-store' });
    if (!r.ok) throw new Error(r.status);
    VOL.q = await r.json(); VOL.off = false;
  } catch (e) { VOL.off = true; }
  coins();
}
const volOf = (k) => { const x = VOL.q && VOL.q[CGID[k]], v = x && x.usd_24h_vol; return v > 0 ? big(v) : VOL.q || VOL.off ? 'not available right now' : 'loading'; };

function coins() {
  const el = $('#coins'); if (!el) return;
  el.innerHTML = D.coins.filter((c) => c.buy).sort((a, b) => (b.k === 'CC') - (a.k === 'CC')).map((c) => { const l = !c.noLive && live(c.y), p = coinPx(c.k);
    return `<div class="cn${c.k === 'CC' ? ' feat' : ''}"><div class="t"><span><b>${esc(c.n)}</b><small>${esc(c.k)}</small></span><span class="pr"><b>${p == null ? 'n/a' : money(p, S.ccy, p < 1 ? 4 : 2)}</b><br>${pctPill(l ? l.ch : null)}</span></div><div class="vl"><span>24h volume</span><b>${volOf(c.k)}</b></div>${window.MTGCoins ? MTGCoins.html(c.k, true) : ''}<div class="gl">${c.buy.map((b, i) => linkBtn(b, i ? 'btn gh' : 'btn')).join('')}</div></div>`; }).join('');
}

function risk() {
  $('#warns').innerHTML = WARN.map(([f, h, p]) => {
    let who;
    if (f === 'nocontract') who = D.stocks.filter((s) => s.g === 'miners' && !s.contract && /letter|terms|lease|LOI|non-binding/i.test(s.up.join(' ') + s.down.join(' ')));
    else who = D.stocks.filter((s) => s.flags.includes(f) || (f === 'highcost' && s.cost && s.cost > coinPx('BTC')) || (f === 'debt' && s.debtUsd > 0));
    who = [...new Set(who)];
    return `<div class="wn"><h3>${esc(h)}</h3><p>${esc(p)}</p><div class="who">${who.length ? who.map((s) => `<button type="button" data-s="${s.t}">${esc(s.n)}</button>`).join('') : '<em>None flagged in the radar today</em>'}</div></div>`;
  }).join('');
}

function research() {
  const b = coinPx('BTC');
  const f = [['Standard Chartered', 'End 2027', 100000, '4 Dec 2026; also $60,000 for end 2026 and $250,000 for end 2030 (halved from $500,000)'], ['CoinShares', '2027 range', '$60,000 to $90,000', '2027 outlook'], ['Bernstein', 'Mid 2027', 150000, 'August 2026, seen only through secondary sources'], ['ARK Invest', '2030', '$300,000 to $1.5m', 'January 2026 range']];
  $('#fc').innerHTML = f.map(([w, h, v, n]) => `<div><b>${w}</b><span class="v">${typeof v === 'number' ? '$' + v.toLocaleString('en-US') : v}</span><small>${h}. ${n}.${typeof v === 'number' ? ` That is ${sign((v / b - 1) * 100)}% from today's live price.` : ''}</small></div>`).join('') + `<div><b>Bitcoin now</b><span class="v">${money(b, 'USD')}</span><small>Live. Past bear markets fell 77% to 85% from peak; this one had fallen 65.5% by the 5 December low.</small></div>`;
}

/* ---------- company drawer ---------- */
let lastFocus = null;
function openStock(t, push = true) {
  const s = D.stocks.find((x) => x.t === t); if (!s) return;
  if (!S.open) lastFocus = document.activeElement;
  S.open = t; S.range = '1y';
  if (push && location.hash !== '#s-' + t) { S.back = location.hash || '#' + S.view; history.pushState(null, '', '#s-' + t); }
  $('#scrim').hidden = false; $('#drawer').hidden = false; document.body.style.overflow = 'hidden';
  fillStock(t, false); loadChart(s);
  $('#dclose').focus();
}
function closeStock(push = true) {
  if (!S.open) return;
  S.open = null; $('#scrim').hidden = true; $('#drawer').hidden = true; document.body.style.overflow = '';
  if (push) history.pushState(null, '', S.back && !S.back.startsWith('#s-') ? S.back : '#' + S.view);
  if (lastFocus && lastFocus.focus) lastFocus.focus();
}
function buyHow(s) {
  if (s.buyNote) return s.buyNote;
  if (s.tok) return `Two ways. The token: ${s.tok.t} on ${s.tok.on} with USDT, 24/7, if your country is eligible (never US persons). The real share: ${s.t} through an EasyEquities USD account (if it is missing, use the share request form) or Interactive Brokers, with the W-8BEN filled in first and a limit order.`;
  if (s.g === 'jse') return 'Any JSE broker, in rand (no offshore allowance used). Use a limit order: only a few thousand shares trade a week. Confirm the share code on SENS first.';
  if (/Hong Kong/.test(s.x)) return 'Hong Kong shares: access from South Africa was not confirmed for any route in our research. Check with Interactive Brokers inside the account.';
  if (/TSX Venture|Tokyo|London/.test(s.x)) return 'Not on EasyEquities. Interactive Brokers lists this exchange (check inside the account before sending money; Tokyo shares may trade in blocks of 100).';
  return 'US listed: EasyEquities USD account (if it is missing, use the share request form) or Interactive Brokers. Fill in the W-8BEN first and use a limit order.';
}
function fillStock(t, keepChart) {
  const s = D.stocks.find((x) => x.t === t), m = metric(s), l = live(s.y);
  $('#dn').textContent = s.n;
  $('#dx').textContent = `${s.t} · ${s.x} · ${D.groups[s.g].n}${s.since ? ' · ' + s.since : ''}`;
  const kv = [...(pending(s) ? [] : [['Market value, live', big(mcUSD(s))]]), [s.lists ? 'Value at the offer price' : `On ${base(s)} 2026`, big(toUSD(s.mc, s.cur), S.ccy)], [m.l, m.h]];
  if (s.coin && s.held) kv.push([`${s.coin} held (${s.heldDate || 'latest'})`, s.held.toLocaleString('en-US') + ' ' + s.coin], ['Coins worth, live', big(coinUSD(s))]);
  if (s.fin) { if (s.debt) kv.push(['About the debt (research)', s.debt]); } else { if (s.cash) kv.push(['Cash', s.cash]); if (s.debt) kv.push(['Debt', s.debt]); }
  if (s.so && s.so.n) {
    kv.push([s.so.avg ? 'Shares outstanding (average for the quarter)' : 'Shares outstanding', `${cnt(s.so.n)} on ${dLong(s.so.d)}`]);
    kv.push(['Change in about a year', s.so.g == null ? 'No count from a year earlier' : `${s.so.g > 0 ? '+' : s.so.g < 0 ? '−' : ''}${Math.abs(s.so.g).toFixed(1)}% (${cnt(s.so.p)} on ${dLong(s.so.pd)})`]);
    if (s.so.note || s.so.gNote) kv.push(['About the share count', [s.so.note, s.so.gNote].filter(Boolean).join('. ')]);
  }
  if (s.shares) kv.push(['Shares counted for market value', s.shares]);
  if (s.tok) { const k = tokNow(s); kv.push([`${s.tok.t} token on ${s.tok.on}${s.tok.y ? ', live' : ''}`, !s.tok.y ? `Check the price on ${s.tok.on} (no reliable live feed)` : k.p == null ? 'n/a' : `${money(k.p, S.ccy, 2)} (${gapTxt(k.gap)} vs the share)`], ['Token issuer', s.tok.issuer]); }
  if (s.res) kv.push(['Latest results', s.res]);
  if (s.target) kv.push(['Analyst average target', '$' + s.target + ' (Yahoo, stale after the sell-off)']);
  const chart = keepChart && $('#chartbox') ? $('#chartbox').outerHTML : `<div class="ch" id="chartbox"><div class="rg">${['1mo', '6mo', '1y', '5y'].map((r) => `<button type="button" data-r="${r}" aria-pressed="${S.range === r}">${r.replace('mo', 'M').replace('y', 'Y')}</button>`).join('')}</div><div class="msg">${pending(s) ? 'No chart yet: it is due to start trading on ' + listDay(s) + '.' : 'Loading the chart...'}</div></div>`;
  $('#db').innerHTML = `<div class="dp"><span class="p">${px(s)}</span>${dayPill(s)}${pending(s) ? '' : `<span class="mu" style="font-size:13.5px">${esc(sinceLab(s))} ${pctTxt(since(s))}</span>`}<small>${pending(s) ? `Offer price, about $${usdPx(s).toFixed(2)}. Due to list on ${dLong(s.lists)}; the live price takes over from its first trade` : l ? 'Live, ' + new Date(l.t * 1000).toLocaleString('en-ZA', { dateStyle: 'medium', timeStyle: 'short' }) : `Research price, ${esc(base(s))} 2026 (live price unavailable)`}</small></div>
<div class="dact"><button type="button" class="btn" data-jump="dbuy">Buy ${esc(s.tok ? s.tok.t + ' or ' + s.t : s.t)}</button>${s.web ? out(s.web, 'Official website') : ''}${s.ir ? out(s.ir, 'Investor relations') : ''}</div>
${chart}
<div class="ds"><h3>📊 ATH and ATL</h3><div class="ext">${extTiles(s, true)}</div>${eraNote(s)}</div>
${s.sc ? `<div class="ds"><h3>🏁 Radar score: ${s.sc.s}/100, ${esc(s.sc.l)} ${TEMO[s.sc.l]}</h3><p class="cap">Rank ${s.sc.n} of ${D.stocks.length}.${s.lists ? ' Worked out at the offer price, before it had traded, so treat it as provisional.' : ''} <a href="#rankh" data-close="1">How the score works</a>. Research, not financial advice.</p>${scoreBox(s)}</div>` : ''}
<div class="ds"><h3>🔑 Key facts</h3>${facts(s)}</div>
<div class="kv">${kv.map(([a, b]) => `<div${String(b).length > 34 ? ' class="w"' : ''}><span>${esc(a)}</span><b>${esc(b)}</b></div>`).join('')}</div>
<div>${tags(s)}</div>
<div class="ds"><h3>What it does</h3><p>${esc(s.what)}</p></div>
<div class="ds up2"><h3>What could lift it</h3><ul>${s.up.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></div>
<div class="ds dn2"><h3>What could sink it</h3><ul>${s.down.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></div>
<div class="ds" id="dbuy"><h3>🛒 Buy the real ${esc(s.t)} share</h3>${realOf(s).length ? `<p class="cap">${realOf(s).length === 1 ? 'This platform lists' : `These ${realOf(s).length} platforms list`} the real share (checked ${esc(realChk(s))} on each platform's own page):</p><div class="gl">${realBtns(s)}</div>` : `<p class="cap">${s.ib ? 'No direct link to this share yet: eToro and XTB have no page for it, and EasyEquities is not confirmed. Interactive Brokers does list it, see below.' : 'None of the platforms we checked (EasyEquities, eToro, XTB) lists this share yet. The route below is the one to check.'}</p>`}<p class="rnote">${esc(REALNOTE)}</p>
<h3 class="dbh">${s.tok ? `Or the ${esc(s.tok.t)} token, and every route from South Africa` : `Every route from South Africa`}</h3><p>${esc(buyHow(s))}</p><div class="gl">${s.tok ? tokBtns(s) : ''}${(s.guide || []).map((g, i) => linkBtn(g, i ? 'btn gh' : 'btn')).join('')}${plats(s).filter(([n]) => !realOf(s).some(([k]) => RP[k] === n)).map(([n, u], i) => out(u, 'Open ' + n, i || s.guide || s.tok || realOf(s).length ? 'btn gh' : 'btn')).join('')}<button type="button" class="btn gh" data-copy="${esc(s.t)}">Copy ticker ${esc(s.t)}</button><a class="btn gh" href="#buy">Costs, tax and every step</a></div>${s.tok ? caBox(s) : ''}</div>
<div class="ds"><h3>Sources</h3><div class="srcs">${s.web ? `<a href="${esc(s.web)}" target="_blank" rel="noopener">Official website</a>` : ''}${s.src.map(([n, u]) => `<a href="${esc(u)}"${/^https?:/.test(u) ? ' target="_blank" rel="noopener"' : ''}>${esc(n)}</a>`).join('')}${s.so && s.so.u ? `<a href="${esc(s.so.u)}" target="_blank" rel="noopener">Share count: ${esc(s.so.src)}</a>` : ''}<a href="https://finance.yahoo.com/quote/${encodeURIComponent(s.y)}/" target="_blank" rel="noopener">Live quote</a></div></div>
<p class="cap">General information, not a recommendation. Market value uses the ${s.lists ? 'share count expected on listing day' : esc(base(s)) + ' 2026 share count'}.</p>`;
}
async function loadChart(s) {
  const box = $('#chartbox'); if (!box || pending(s)) return;
  const want = s.t + S.range;
  try {
    const r = await fetch(`${API}/chart?s=${encodeURIComponent(s.y)}&r=${S.range}`, { cache: 'no-store' });
    if (!r.ok) throw new Error();
    const j = await r.json();
    if (S.open !== s.t || s.t + S.range !== want) return;
    S.last = j; drawChart(s, j);
  } catch (e) { const b = $('#chartbox .msg') || $('#chartbox svg'); if (b) b.outerHTML = '<div class="msg">The chart could not load right now.<br>Prices above still update.</div>'; }
}
function drawChart(s, j) {
  const box = $('#chartbox'); if (!box || !j.c || j.c.length < 2) return;
  box.querySelectorAll('.msg, svg, .ax, .rng').forEach((e) => e.remove());
  const w = Math.max(280, box.clientWidth - 24), h = 170, c = j.c, mn = Math.min(...c), mx = Math.max(...c), pad = (mx - mn) * 0.08 || 1;
  const X = (i) => i / (c.length - 1) * w, Y = (v) => h - 6 - (v - mn + pad) / (mx - mn + 2 * pad) * (h - 12);
  const pts = c.map((v, i) => `${X(i).toFixed(1)},${Y(v).toFixed(1)}`).join(' ');
  const upc = c[c.length - 1] >= c[0], col = upc ? '#46e08f' : '#ff7a6b';
  const svg = `<svg viewBox="0 0 ${w} ${h}" preserveAspectRatio="none" role="img" aria-label="${esc(s.n)} price, ${S.range}"><defs><linearGradient id="cg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="${col}" stop-opacity=".35"/><stop offset="1" stop-color="${col}" stop-opacity="0"/></linearGradient></defs><polygon points="0,${h} ${pts} ${w},${h}" fill="url(#cg)"/><polyline points="${pts}" fill="none" stroke="${col}" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>`;
  const d0 = new Date(j.t[0] * 1000), d1 = new Date(j.t[j.t.length - 1] * 1000), f = (d) => d.toLocaleDateString('en-ZA', { day: 'numeric', month: 'short', year: '2-digit' });
  const chg = (c[c.length - 1] / c[0] - 1) * 100;
  box.insertAdjacentHTML('beforeend', svg + `<div class="ax"><span>${f(d0)}</span><span>${pctTxt(chg)} over the period</span><span>${f(d1)}</span></div>` + (j.hi && j.lo ? `<div class="rng"><div class="tr"><i style="left:${Math.max(0, Math.min(100, (price(s) - j.lo) / (j.hi - j.lo) * 100))}%"></i></div><div class="ends"><span>52 week low ${px(s, j.lo)}</span><span>high ${px(s, j.hi)}</span></div></div>` : ''));
}

/* ---------- live feed ---------- */
function setLive(state, txt) { const el = $('#live'); el.className = 'live ' + state; $('#lt').textContent = txt; }
async function refresh(manual) {
  if (S.busy) return; S.busy = true; $('#rf').classList.add('spin');
  const syms = [...new Set([...D.stocks.map((s) => s.y), ...D.coins.filter((c) => !c.noLive).map((c) => c.y), ...Object.values(D.fx).filter(Boolean), ...D.etfs.map((e) => e.t), ...D.stocks.filter((s) => s.tok && s.tok.y).map((s) => s.tok.y)])];
  try {
    /* the price service takes at most 100 symbols a call (18 Dec 2026: the radar passed 100), so ask in batches */
    const ctl = new AbortController(), tm = setTimeout(() => ctl.abort(), 15000), parts = [];
    for (let i = 0; i < syms.length; i += 100) parts.push(syms.slice(i, i + 100));
    const js = await Promise.all(parts.map((b) => fetch(`${API}/quotes?s=${encodeURIComponent(b.join(','))}`, { cache: 'no-store', signal: ctl.signal }).then((r) => r.ok ? r.json() : null).catch(() => null)));
    clearTimeout(tm);
    const ok = js.filter((j) => j && j.q);
    if (!ok.length) throw new Error('no prices');
    /* on the day of a reverse split the feed keeps the last price from before it until the first new trade: put that price on the new
       basis too (US open, 14:30 UTC), or the share would look r times too cheap next to its adjusted ATH, ATL and market value */
    ok.forEach((j) => D.stocks.forEach((s) => { const l = j.q[s.y]; if (s.rsOn && l && typeof l.p === 'number' && l.t && l.t < Date.parse(s.rs.d + 'T14:30:00Z') / 1000) { l.p *= s.rs.r; if (l.pc) l.pc *= s.rs.r; } }));
    /* a share that is not listed yet can already have a placeholder quote: only a price from its first session (Hong Kong opens 01:30 UTC) counts */
    ok.forEach((j) => D.stocks.forEach((s) => { const l = s.lists && j.q[s.y]; if (l && !(l.t >= Date.parse(s.lists + 'T01:30:00Z') / 1000)) j.q[s.y] = null; }));
    S.q = Object.assign({}, S.q, ...ok.map((j) => j.q)); S.asOf = new Date(ok[0].asOf || Date.now()); S.ok = true;
    setLive('on', 'Live · ' + S.asOf.toLocaleTimeString('en-ZA', { hour: '2-digit', minute: '2-digit', second: '2-digit' }));
  } catch (e) {
    S.ok = Object.keys(S.q).length > 0;
    setLive('off', S.ok ? 'Last update ' + S.asOf.toLocaleTimeString('en-ZA', { hour: '2-digit', minute: '2-digit' }) : 'Research prices');
  }
  S.busy = false; $('#rf').classList.remove('spin'); volumes();
  renderAll(); newExt();
}
function schedule() { clearInterval(S.timer); S.timer = setInterval(() => { if (!document.hidden) refresh(); }, 60000); }

/* ---------- copying (MTG, 16 Dec 2026: contracts "can be copied easily") ---------- */
function oldCopy(t) {
  const ta = document.createElement('textarea'); ta.value = t; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
  document.body.appendChild(ta); ta.select(); ta.setSelectionRange(0, t.length); let ok = false;
  try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
  ta.remove(); return ok;
}
function copyText(cp) {
  const t = cp.dataset.copy, label = cp.dataset.label || 'Copy ticker ' + t;
  const show = (ok) => {
    if (ok) { cp.textContent = cp.dataset.done || 'Copied ' + t; }
    else { cp.textContent = t; const r = document.createRange(); r.selectNodeContents(cp); const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); }
    clearTimeout(cp._t); cp._t = setTimeout(() => { cp.textContent = label; }, ok ? 2000 : 6000);
  };
  if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(t).then(() => show(true), () => show(oldCopy(t)));
  else show(oldCopy(t));
}

/* ---------- events ---------- */
document.addEventListener('click', (e) => {
  if (e.target.closest('a[data-close]')) { e.preventDefault(); closeStock(false); history.pushState(null, '', '#overview'); route(); setTimeout(() => { const h = $('#rankh'); if (h) h.scrollIntoView({ block: 'start' }); }, 60); return; }
  if (e.target.closest('a[href]')) return;      /* links always go where they point */
  if (e.target.closest('#rkmore')) { S.rkAll = !S.rkAll; ranking(); return; }
  const j = e.target.closest('[data-jump]'); if (j) { const t = document.getElementById(j.dataset.jump); if (t) t.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }); return; }
  const cp = e.target.closest('[data-copy]'); if (cp) { copyText(cp); return; }
  const st = e.target.closest('[data-s]'); if (st) { e.preventDefault(); openStock(st.dataset.s); return; }
  const g = e.target.closest('[data-g]'); if (g) { S.grp = g.dataset.g; chipsInit(); screener(); return; }
  const f = e.target.closest('[data-f]'); if (f) { S.flt = S.flt === f.dataset.f ? '' : f.dataset.f; chipsInit(); screener(); return; }
  const k = e.target.closest('#tbl th button'); if (k) { const n = k.dataset.k; if (S.sort === n) S.dir = -S.dir; else { S.sort = n; S.dir = ['p', 'rk'].includes(n) ? 1 : -1; } $('#sort').value = n === 'p' && S.dir < 0 ? 'pd' : n === 'ath' && S.dir > 0 ? 'athl' : ['rk', 'ath', 'p', 'mc', 'ch', 'si', 'sh', 'm', 'n'].includes(n) ? n : 'rk'; screener(); return; }
  const c = e.target.closest('.ccy button'); if (c) { S.ccy = c.dataset.c; store.set('ccy', S.ccy); renderAll(); return; }
  const r = e.target.closest('#chartbox .rg button'); if (r) { S.range = r.dataset.r; $('#chartbox').querySelectorAll('.rg button').forEach((b) => b.setAttribute('aria-pressed', String(b === r))); loadChart(D.stocks.find((x) => x.t === S.open)); return; }
  const p = e.target.closest('#presets button'); if (p) { $('#amt').value = p.dataset.a; buy(); return; }
  if (e.target.closest('#dclose') || e.target === $('#scrim')) { closeStock(); return; }
  if (e.target.closest('#rf')) { refresh(true); }
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && S.open) closeStock();
  if ((e.key === 'Enter' || e.key === ' ') && e.target.matches('tr[data-s]')) { e.preventDefault(); openStock(e.target.dataset.s); }
});
$('#q').addEventListener('input', (e) => { S.search = e.target.value; screener(); });
$('#sort').addEventListener('change', (e) => { const v = e.target.value; S.sort = v === 'pd' ? 'p' : v === 'athl' ? 'ath' : v; S.dir = ['p', 'rk', 'athl'].includes(v) ? 1 : -1; screener(); });
['#amt', '#lim', '#thr'].forEach((id) => $(id).addEventListener('input', buy));
window.addEventListener('hashchange', route);
document.addEventListener('visibilitychange', () => { if (!document.hidden && S.asOf && Date.now() - S.asOf > 55000) refresh(); });
const ro = new ResizeObserver(() => { if (S.open && S.last) drawChart(D.stocks.find((x) => x.t === S.open), S.last); });
ro.observe(document.body);

/* ---------- start ---------- */
nav(); route();
fetch('/cryptostocks/data.json?v=' + Date.now().toString().slice(0, 7), { cache: 'no-cache' }).then((r) => r.json()).then((d) => {
  const today = new Date().toISOString().slice(0, 10);
  d.stocks.forEach((s) => { if (s.rs && today >= s.rs.d) { const r = s.rs.r; s.rsOn = true; s.px *= r; ['ath', 'atl'].forEach((k) => { if (s[k]) s[k].p *= r; }); if (s.hi52) s.hi52 *= r; if (s.ipo) s.ipo *= r; } });
  D = d; nav(); chipsInit(); route(); renderAll(); refresh(); schedule();
  /* the highest weekly close in 5 years, so a new peak is remembered for every visitor (coins with a Yahoo chart) */
  D.coins.filter((c) => c.peak && !c.noLive && c.y && c.src !== 'Kraken').forEach((c) => fetch(`${API}/chart?s=${encodeURIComponent(c.y)}&r=5y`).then((r) => r.ok ? r.json() : null).then((j) => {
    if (!j || !j.c || !j.c.length) return; let i = 0; j.c.forEach((v, n) => { if (v > j.c[i]) i = n; });
    S.hist[c.k] = { v: j.c[i], t: j.t[i] }; renderAll();
  }).catch(() => {}));
}).catch(() => { $('#find').textContent = 'The research data could not load. Please refresh the page.'; setLive('off', 'Offline'); });
})();
