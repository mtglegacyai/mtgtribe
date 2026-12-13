/* Path to $1 Radar (mtgtribe.com/path-to-1). Research facts: 13 Dec 2026 (fixed supply coins only). Live prices: CoinGecko public API, read in the visitor's browser every 60 seconds.
   If CoinGecko cannot be reached, the page shows the dated research snapshot below and says so. */
'use strict';
const CG = 'https://api.coingecko.com/api/v3';
const RESEARCH = '13 Dec 2026';

// Research snapshot (CoinGecko, 12 to 13 Dec 2026). p = price in USD, circ = coins circulating, sup = coins counted for the $1 size.
const PICKS = [
 { id: 'midnight-3', sym: 'NIGHT', name: 'Midnight', tag: 'Privacy chain from the founder of Cardano (launched Dec 2025)', cap: 'max',
   snap: { p: 0.03846, circ: 16.607e9, sup: 24e9, rank: 84 },
   lift: ['Apps launching on its privacy tech, where data stays private but can still be proven', 'Most of the airdrop selling is behind it: the thaw ended on 4 Dec 2026', 'Wider exchange listings and the Cardano community behind it'],
   hold: ['7.4 billion NIGHT are still not circulating, so more coins can reach the market', 'About 2.5 billion airdrop coins were still unclaimed in mid September'],
   cg: 'https://www.coingecko.com/en/coins/midnight-3' },
 { id: 'plume', sym: 'PLUME', name: 'Plume', tag: 'Real world assets chain for loans, credit and funds (launched Jan 2025)', cap: 'max',
   snap: { p: 0.00817, circ: 7.03e9, sup: 10e9 },
   lift: ['Money in its vaults reached $159.7M, 2.4 times more than in October 2025', 'Partners such as a Figure credit vault and a Jupiter link bring in new users', 'Tokenised real world assets are one of the fastest growing parts of crypto'],
   hold: ['It needs the biggest jump of the seven, about 120 times', 'Its own dollar coin, pUSD, briefly fell to 89.5 cents'],
   cg: 'https://www.coingecko.com/en/coins/plume' },
 { id: 'hyperlane', sym: 'HYPER', name: 'Hyperlane', tag: 'Links 170+ blockchains together (launched Apr 2025)', cap: 'max',
   snap: { p: 0.0327, circ: 338.17e6, sup: 1e9, ath: 0.6641, rank: 984 },
   lift: ['Connects more than 170 blockchains so apps can move tokens and messages between them', 'Anyone can plug in a new chain without asking, so it grows as new chains launch', 'Only 1 billion coins, so $1 means a $1 billion network, tiny next to XRP'],
   hold: ['Very small today, about $11 million, so prices can swing hard', 'About 660 million HYPER are still to come out'],
   cg: 'https://www.coingecko.com/en/coins/hyperlane' },
 { id: 'walrus-2', sym: 'WAL', name: 'Walrus', tag: 'Data storage for AI, built by the makers of Sui (launched Mar 2025)', cap: 'max',
   snap: { p: 0.0195, circ: 2.724e9, sup: 5e9, ath: 0.7592, rank: 357 },
   lift: ['Built by Mysten Labs, the team that made the Sui blockchain', 'Stores big files and AI data on chain; Lighthouse expanded its Walrus link in November 2026', 'A hard limit of 5 billion coins, so no new WAL beyond that'],
   hold: ['About 2.3 billion of its 5 billion WAL are still to come out', 'It is 97% below its peak of $0.76'],
   cg: 'https://www.coingecko.com/en/coins/walrus-2' },
 { id: 'falcon-finance-ff', sym: 'FF', name: 'Falcon Finance', tag: 'Synthetic dollar USDf, backed by crypto and tokenised assets (launched Sep 2025)', cap: 'max',
   snap: { p: 0.0430, circ: 3.749e9, sup: 10e9, ath: 0.7708, rank: 162 },
   lift: ['Runs USDf, a dollar coin people mint against crypto and tokenised real world assets', 'Already a top 200 coin, worth about $161 million today', 'A fixed top limit of 10 billion FF, so no new coins beyond that'],
   hold: ['A trader reported about 203 million FF unlocking on 29 Dec 2026 (not confirmed)', 'It fell about 54% in the week to 11 Dec 2026, and Upbit put it on a short term caution list on 9 Dec'],
   cg: 'https://www.coingecko.com/en/coins/falcon-finance-ff' },
 { id: 'zerobase', sym: 'ZBT', name: 'ZEROBASE', tag: 'Network that makes zero knowledge proofs (launched Oct 2025)', cap: 'max',
   snap: { p: 0.04761, circ: 331.237e6, sup: 1e9, ath: 1.03, rank: 814 },
   lift: ['Its provers make zero knowledge proofs, so results can be checked without showing private data', 'Only 1 billion ZBT, so $1 means a $1 billion network', 'It traded at $1.03 at its peak, so $1 has happened before'],
   hold: ['Very small today, about $16 million, and about two thirds of ZBT are still to come out', 'Top wallets were reported to hold about 44%, and the Ourbit exchange removed ZBT in late October 2026'],
   cg: 'https://www.coingecko.com/en/coins/zerobase' },
 { id: 'solayer', sym: 'LAYER', name: 'Solayer', tag: 'Fast chain plus the Solayer Pay app and Visa card (launched Feb 2025)', cap: 'max',
   snap: { p: 0.03497, circ: 210e6, sup: 1e9, ath: 3.39, rank: 1230 },
   lift: ['Solayer Pay and its Visa card let people spend dollar stablecoins in shops and online', 'Since October 2026 the app takes stablecoin deposits from five chains into one balance', 'Only 1 billion LAYER, and it traded at $3.39 at its peak'],
   hold: ['Very small today, about $7 million, and about 790 million LAYER are still to come out', 'It is about 99% below its peak price'],
   cg: 'https://www.coingecko.com/en/coins/solayer' }
];
const OUT = [
 { id: 'plasma', sym: 'XPL', name: 'Plasma', why: 'No top limit on coins: new XPL keep being created', snap: { p: 0.02554, sup: 10e9 } },
 { id: 'nillion', sym: 'NIL', name: 'Nillion', why: 'No top limit on coins: new NIL can be created', snap: { p: 0.03626, sup: 1.012e9 } },
 { id: 'lagrange', sym: 'LA', name: 'Lagrange', why: 'No top limit on coins: about 4% new LA are created every year', snap: { p: 0.0285, sup: 1e9 } },
 { id: 'starknet', sym: 'STRK', name: 'Starknet', why: 'Launched Feb 2024, before the April 2024 halving', snap: { p: 0.03771, sup: 10.199e9 } },
 { id: 'sei', sym: 'SEI', name: 'Sei', why: 'Launched 2023, before the April 2024 halving', snap: { p: 0.03011, sup: 10e9 } },
 { id: 'sonic', sym: 'S', name: 'Sonic', why: 'The old Fantom coin (2018) under a new name', snap: { p: 0.02461, sup: 4.706e9 } },
 { id: 'zksync', sym: 'ZK', name: 'ZKsync', why: '21 billion coins: about 175 times needed', snap: { p: 0.005723, sup: 21e9 } },
 { id: 'drift-protocol', sym: 'DRIFT', name: 'Drift', why: 'Stopped deposits and withdrawals during a security attack', snap: { p: 0.007138, sup: 1e9 } },
 { id: 'taiko', sym: 'TAIKO', name: 'Taiko', why: 'Hit by a $1.7 million exploit, and its chain checks were compromised', snap: { p: 0.04395, sup: 1e9 } },
 { id: 'babylon', sym: 'BABY', name: 'Babylon', why: 'No top limit, and deposits fell 92% in December 2026 after Kraken left', snap: { p: 0.005146, sup: 11.114e9 } },
 { id: 'sahara-ai', sym: 'SAHARA', name: 'Sahara AI', why: '10 billion coins at under half a cent: about 270 times needed', snap: { p: 0.003728, sup: 10e9 } },
 { id: 'movement', sym: 'MOVE', name: 'Movement', why: '10 billion coins at under half a cent: about 275 times needed', snap: { p: 0.00363, sup: 10e9 } },
 { id: 'stable-2', sym: 'STABLE', name: 'Stable', why: '100 billion coins', snap: { p: 0.01433, sup: 100e9 } },
 { id: 'monad', sym: 'MON', name: 'Monad', why: 'About 100 billion coins, and a big app on its chain is shutting down', snap: { p: 0.00626, sup: 102e9 } },
 { id: 'huma-finance', sym: 'HUMA', name: 'Huma Finance', why: 'Only about 1.7 billion of 10 billion coins circulate, so many are still to come', snap: { p: 0.005, sup: 10e9 } },
 { id: 'aethir', sym: 'ATH', name: 'Aethir', why: '42 billion coins', snap: { p: 0.002662, sup: 42e9 } },
 { id: 'rain', sym: 'RAIN', name: 'Rain', why: 'About 1.15 trillion coins', snap: { p: 0.001831, sup: 1.15e12 } },
 { id: 'linea', sym: 'LINEA', name: 'Linea', why: '72 billion coins', snap: { p: 0.001689, sup: 72e9 } }
];
const REF = [
 { id: 'ripple', sym: 'XRP', name: 'XRP today', snap: { p: 0.7923, mc: 50.5e9 } },
 { id: 'solana', sym: 'SOL', name: 'Solana today', snap: { p: 58.14, mc: 34.6e9 } },
 { id: 'bitcoin', sym: 'BTC', name: 'Bitcoin', snap: { p: 48547.29 } }
];
const DATES = [
 { d: '2026-12-29', sym: 'FF', t: 'Falcon Finance unlock: about 203 million FF', s: 'Reported by a trader, not confirmed by Falcon. About 5.4% more FF could reach the market. Unlocks often bring selling.' },
 { d: '2027-03-01', sym: 'NIGHT', approx: true, t: 'Midnight airdrop claims close (early March)', s: 'About 2.5 billion NIGHT were still unclaimed in mid September. What happens to coins nobody claims matters for supply.' }
];

const S = { live: null, glob: null, zar: null, ccy: 'USD', t: null, busy: false };
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function rate() { return S.ccy === 'ZAR' && S.zar ? S.zar : 1; }
function sign() { return S.ccy === 'ZAR' && S.zar ? 'R' : '$'; }
function money(usd) {
 if (usd == null || !isFinite(usd)) return 'not known';
 const v = usd * rate(), a = Math.abs(v), s = sign();
 if (a >= 1e12) return s + (v / 1e12).toFixed(2) + 'T';
 if (a >= 1e9) return s + (v / 1e9).toFixed(a >= 1e11 ? 0 : 1) + 'B';
 if (a >= 1e6) return s + (v / 1e6).toFixed(1) + 'M';
 if (a >= 1000) return s + Math.round(v).toLocaleString('en-US');
 if (a >= 1) return s + v.toFixed(2);
 if (a >= 0.01) return s + v.toFixed(4);
 return s + v.toFixed(5);
}
function count(n) { return n >= 1e12 ? (n / 1e12).toFixed(2) + ' trillion' : n >= 1e9 ? (n / 1e9).toFixed(n >= 1e11 ? 0 : 1) + ' billion' : (n / 1e6).toFixed(0) + ' million'; }
function pct(v) { if (v == null || !isFinite(v)) return ''; return `<span class="${v >= 0 ? 'up' : 'dn'}">${v >= 0 ? '▲' : '▼'} ${Math.abs(v).toFixed(1)}%</span>`; }
function times(p) { const x = 1 / p; return x >= 100 ? Math.round(x).toLocaleString('en-US') : x >= 10 ? Math.round(x) : x.toFixed(1); }

// merge live data over the snapshot
function coin(c) {
 const l = S.live && S.live[c.id];
 if (!l || !l.current_price) return { ...c, p: c.snap.p, circ: c.snap.circ, sup: c.snap.sup, mc: c.snap.mc || (c.snap.circ ? c.snap.p * c.snap.circ : null), rank: c.snap.rank, ath: c.snap.ath, live: false };
 const sup = l.max_supply || l.total_supply || c.snap.sup;
 return { ...c, p: l.current_price, circ: l.circulating_supply || c.snap.circ, sup, mc: l.market_cap || null, rank: l.market_cap_rank, ath: l.ath, img: l.image,
  d24: l.price_change_percentage_24h_in_currency, d7: l.price_change_percentage_7d_in_currency, spark: l.sparkline_in_7d && l.sparkline_in_7d.price, live: true };
}
function logo(c, cls) { return c.img ? `<img class="${cls || ''}" src="${esc(c.img)}" alt="" loading="lazy" width="44" height="44">` : `<span class="${cls || ''}" style="display:grid;place-items:center;border-radius:50%;background:#2a2014;color:#ffd98e;font-weight:800;width:28px;height:28px;flex:none">${esc(c.sym[0])}</span>`; }
function spark(arr) {
 if (!arr || arr.length < 5) return '';
 const w = 300, h = 64, mn = Math.min(...arr), mx = Math.max(...arr), r = mx - mn || 1;
 const pts = arr.map((v, i) => [(i / (arr.length - 1)) * w, h - 4 - ((v - mn) / r) * (h - 8)]);
 const d = pts.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('');
 const up = arr[arr.length - 1] >= arr[0], col = up ? '#46e08f' : '#ff7a6b', id = 'g' + Math.random().toString(36).slice(2, 7);
 return `<svg class="spark" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none" role="img" aria-label="Price over the last 7 days, ${up ? 'up' : 'down'}"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${col}" stop-opacity=".28"/><stop offset="1" stop-color="${col}" stop-opacity="0"/></linearGradient></defs><path d="${d}L${w} ${h}L0 ${h}Z" fill="url(#${id})" stroke="none"/><path class="ln" d="${d}" stroke="${col}"/></svg>`;
}
function daysTo(iso) { const t = new Date(iso + 'T00:00:00+02:00').getTime(); return Math.ceil((t - Date.now()) / 864e5); }

function render() {
 const picks = PICKS.map(coin).sort((a, b) => b.p - a.p), outs = OUT.map(coin).sort((a, b) => b.p - a.p), refs = REF.map(coin);
 const btc = refs[2], xrp = refs[0], sol = refs[1];
 const g = S.glob;
 // KPIs
 const closest = picks.slice().sort((a, b) => b.p - a.p)[0];
 const next = DATES.map((x) => ({ ...x, n: daysTo(x.d) })).filter((x) => x.n >= 0)[0];
 $('#kpis').innerHTML = [
  ['Whole crypto market', g ? money(g.total_market_cap.usd) : money(1.828e12), g ? pct(g.market_cap_change_percentage_24h_usd) + ' <span class="mu">24h</span>' : '<span class="mu">research figure</span>'],
  ['Bitcoin', money(btc.p), btc.live ? pct(btc.d24) + ' <span class="mu">24h</span>' : '<span class="mu">research figure</span>'],
  ['Closest to $1', closest.sym + ' · ' + times(closest.p) + 'x', `<span class="mu">${esc(closest.name)} at ${money(closest.p)}</span>`],
  ['Next date to watch', next ? next.n + (next.n === 1 ? ' day' : ' days') : 'None set', next ? `<span class="mu">${esc(next.sym)}: ${esc(next.t.split(':')[0])}</span>` : '']
 ].map(([l, v, s]) => `<div class="kpi"><div class="l">${l}</div><div class="v">${v}</div><div class="s">${s}</div></div>`).join('');
 // ladder (log scale $0.001 to $1)
 $('#ladder').innerHTML = picks.map((c) => {
  const pos = Math.max(0, Math.min(100, ((Math.log10(c.p) + 3) / 3) * 100));
  return `<div class="rung"><div class="who">${logo(c)}${esc(c.sym)}</div><div class="track" role="img" aria-label="${esc(c.name)} at ${money(c.p)}, needs ${times(c.p)} times to reach $1"><div class="fill" style="width:${pos}%"></div><div class="dot" style="left:${pos}%"></div><span class="goal" aria-hidden="true">👑</span></div><div class="x">${times(c.p)}x<small>to $1</small></div><div class="pr">${money(c.p)} today ${c.d24 != null ? pct(c.d24) : ''}</div></div>`;
 }).join('');
 // cards
 $('#cards').innerHTML = picks.map((c) => {
  const atOne = c.sup, inPct = c.circ && c.sup ? Math.min(100, (c.circ / c.sup) * 100) : null;
  const vsXrp = xrp.mc ? atOne / (xrp.live ? xrp.mc : xrp.snap.mc) : null;
  const athLine = c.ath ? `${money(c.ath)} <small class="mu">(${c.p < c.ath ? Math.round((1 - c.p / c.ath) * 100) + '% below' : 'new high'})</small>` : '<small class="mu">not shown</small>';
  return `<article class="card" aria-labelledby="h-${c.sym}">
   <div class="ct">${logo(c)}<div><h3 id="h-${c.sym}">${esc(c.name)} <span class="mu" style="font-family:var(--b);font-size:15px;font-weight:800">${esc(c.sym)}</span></h3><div class="tag">${esc(c.tag)}</div></div>${c.rank ? `<span class="rank">#${c.rank}</span>` : ''}</div>
   <div class="pricerow"><div class="price">${money(c.p)}</div><div class="chips">${c.d24 != null ? `<span class="chip">${pct(c.d24)} 24h</span>` : ''}${c.d7 != null ? `<span class="chip">${pct(c.d7)} 7d</span>` : ''}</div></div>
   ${spark(c.spark)}
   <div class="need"><div class="n">${times(c.p)}x</div><p>The price would need to grow about <b>${times(c.p)} times</b> to reach $1.</p></div>
   <div class="stats">
    <div class="stat"><div class="l">Value today</div><div class="v">${money(c.mc)}</div></div>
    <div class="stat"><div class="l">Value at $1</div><div class="v">${money(atOne)}</div></div>
    <div class="stat"><div class="l">Max supply (fixed)</div><div class="v">${count(c.sup)}</div>${inPct != null ? `<div class="supbar" aria-hidden="true"><i style="width:${inPct.toFixed(0)}%"></i></div><small class="mu out">${count(c.circ)} out now</small>` : ''}</div>
    <div class="stat"><div class="l">Highest price ever</div><div class="v">${athLine}</div></div>
   </div>
   ${vsXrp ? `<p style="margin:0;font-size:14px">At $1, ${esc(c.name)} would be worth about <b>${vsXrp >= 0.95 ? (vsXrp).toFixed(1) + ' times' : Math.round(vsXrp * 100) + '%'}</b> of XRP's size today.</p>` : ''}
   <div class="blk"><h4>What could lift it</h4><ul>${c.lift.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></div>
   <div class="blk r"><h4>What could hold it back</h4><ul>${c.hold.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></div>
   <a class="more" href="${c.cg}" rel="nofollow noopener" target="_blank">See ${esc(c.sym)} on CoinGecko</a>
  </article>`;
 }).join('');
 // size check
 const rows = picks.map((c) => ({ nm: c.name, sub: 'at $1', v: c.sup, ref: false })).concat([xrp, sol].map((c) => ({ nm: c.name, sub: 'value today', v: c.live ? c.mc : c.snap.mc, ref: true })));
 const mx = Math.max(...rows.map((r) => r.v || 0));
 $('#sizes').innerHTML = rows.map((r) => `<div class="srow"><div class="nm">${esc(r.nm)}<small>${r.sub}</small></div><div class="sb${r.ref ? ' ref' : ''}"><i style="width:${((r.v / mx) * 100).toFixed(1)}%"></i><span>${money(r.v)}</span></div></div>`).join('');
 const night = picks.find((c) => c.sym === 'NIGHT');
 const solMc = sol.live ? sol.mc : sol.snap.mc;
 $('#sizenote').textContent = `Reading it: at $1, ${night.name} would be worth about ${Math.round((night.sup / solMc) * 100)}% of what Solana is worth today. A coin does not have to be the biggest to reach $1, but it has to grow into a size like these.`;
 // dates
 $('#datelist').innerHTML = DATES.map((x) => {
  const dt = new Date(x.d + 'T12:00:00+02:00'), n = daysTo(x.d);
  const mon = dt.toLocaleString('en-ZA', { month: 'short', timeZone: 'Africa/Johannesburg' }).toUpperCase();
  return `<div class="date"><div class="cal"><b>${mon}</b><span>${x.approx ? '~' : dt.getDate()}</span></div><div><h3>${esc(x.t)}</h3><p>${esc(x.s)}</p><span class="left">${n > 0 ? (x.approx ? 'About ' : '') + n + ' days left' : n === 0 ? 'Today' : 'Passed'}</span></div></div>`;
 }).join('');
 // ruled out
 $('#outtbl tbody').innerHTML = outs.map((c) => `<tr><td data-l="Coin"><b>${esc(c.name)} <span class="mu">${esc(c.sym)}</span></b><small>${esc(c.why)}</small></td><td data-l="Price">${money(c.p)} ${c.d24 != null ? pct(c.d24) : ''}</td><td data-l="Coins">${count(c.sup)}</td><td data-l="Value at $1">${money(c.sup)}</td><td data-l="Needs"><span class="xx">${times(c.p)}x</span></td></tr>`).join('');
}

function setLive(state, text) { const el = $('#live'); el.className = 'live ' + state; $('#lt').textContent = text; }
function clock() { return new Date().toLocaleTimeString('en-ZA', { hour: '2-digit', minute: '2-digit', timeZone: 'Africa/Johannesburg' }); }

async function load() {
 if (S.busy) return; S.busy = true; $('#rf').classList.add('spin');
 const ids = PICKS.concat(OUT, REF).map((c) => c.id).join(',');
 const ctl = new AbortController(); const to = setTimeout(() => ctl.abort(), 12000);
 try {
  const [m, g] = await Promise.all([
   fetch(`${CG}/coins/markets?vs_currency=usd&ids=${ids}&sparkline=true&price_change_percentage=24h,7d&per_page=50`, { signal: ctl.signal, cache: 'no-store' }),
   fetch(`${CG}/global`, { signal: ctl.signal, cache: 'no-store' })
  ]);
  if (!m.ok) throw new Error('markets ' + m.status);
  const arr = await m.json(); const live = {}; arr.forEach((c) => { live[c.id] = c; }); S.live = live;
  if (g.ok) { const j = await g.json(); if (j && j.data) { S.glob = j.data; const t = j.data.total_market_cap; if (t && t.usd && t.zar) S.zar = t.zar / t.usd; } }
  S.t = Date.now(); setLive('on', 'Live · ' + clock());
 } catch (e) {
  if (!S.live) setLive('off', 'Research figures, ' + RESEARCH);
  else setLive('off', 'Last live ' + new Date(S.t).toLocaleTimeString('en-ZA', { hour: '2-digit', minute: '2-digit', timeZone: 'Africa/Johannesburg' }));
 } finally { clearTimeout(to); S.busy = false; setTimeout(() => $('#rf').classList.remove('spin'), 400); }
 if (!S.zar) { // backup rand rate from MTG's own price service
  try { const r = await fetch('https://quotes.mtgtribe.com/quotes?s=ZAR=X', { cache: 'no-store' }); const j = await r.json(); const z = j.q && j.q['ZAR=X']; if (z && z.p) S.zar = z.p; } catch (e) { /* stays USD only */ }
 }
 document.querySelectorAll('.ccy button[data-c=ZAR]').forEach((b) => { b.disabled = !S.zar; b.title = S.zar ? '' : 'Rand rate not available right now'; });
 render();
}

// currency toggle
document.querySelectorAll('.ccy button').forEach((b) => b.addEventListener('click', () => {
 if (b.disabled) return; S.ccy = b.dataset.c;
 document.querySelectorAll('.ccy button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
 try { localStorage.setItem('p1ccy', S.ccy); } catch (e) { /* private mode */ }
 render();
}));
try { const c = localStorage.getItem('p1ccy'); if (c === 'ZAR') { S.ccy = 'ZAR'; document.querySelectorAll('.ccy button').forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.c === 'ZAR'))); } } catch (e) { /* ignore */ }
$('#rf').addEventListener('click', load);

// highlight the section in view
const tabs = [...document.querySelectorAll('.tabs a')];
if ('IntersectionObserver' in window) {
 const nav = document.querySelector('.tabs');
 const io = new IntersectionObserver((es) => es.forEach((e) => {
  if (!e.isIntersecting) return;
  tabs.forEach((a) => {
   const on = a.getAttribute('href') === '#' + e.target.id;
   a.classList.toggle('on', on);
   if (on) {
    a.setAttribute('aria-current', 'true');
    // keep the lit tab in view inside the bar on a phone, without moving the page
    const left = a.offsetLeft - (nav.clientWidth - a.offsetWidth) / 2;
    nav.scrollTo({ left: Math.max(0, left), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
   } else a.removeAttribute('aria-current');
  });
 }), { rootMargin: '-45% 0px -50% 0px' });
 document.querySelectorAll('main > section').forEach((s) => io.observe(s));
}

render();
load();
setInterval(() => { if (!document.hidden) load(); }, 60000);
document.addEventListener('visibilitychange', () => { if (!document.hidden && (!S.t || Date.now() - S.t > 55000)) load(); });
