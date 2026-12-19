/* Path to $1 Radar (mtgtribe.com/path-to-1). Research facts: 13 to 14 Dec 2026 (fixed supply coins, full check 13 to 14 Dec 2026). Canton Coin added 18 Dec 2026 at MTG's request: it has no max supply, so its card says so. HandlPay (HANDL) added 19 Dec 2026 at MTG's request (fixed 1 billion supply, very small). Live prices: CoinGecko public API, read in the visitor's browser every 60 seconds.
   If CoinGecko cannot be reached, the page shows the dated research snapshot below and says so. */
'use strict';
const CG = 'https://api.coingecko.com/api/v3';
const RESEARCH = '19 Dec 2026';

// Research snapshot (CoinGecko, 12 to 13 Dec 2026). p = price in USD, circ = coins circulating, sup = coins counted for the $1 size.
const PICKS = [
 { id: 'midnight-3', sym: 'NIGHT', name: 'Midnight', pin: 1, tag: 'Privacy chain from the founder of Cardano (launched Dec 2025)', cap: 'max',
   warn: 'Keep with care: insiders control most of the coins, and a big reserve starts paying out in 2027.',
   snap: { p: 0.03846, circ: 16.607e9, sup: 24e9, ath: 0.1185, atl: 0.01524, rank: 84 },
   lift: ['Main network live since March 2026, with Google and Vodafone among the computers running it', 'Built by the Cardano team, and listed on Binance, OKX and Kraken', 'All 24 billion NIGHT were made at the start, and no new ones can be created'],
   hold: ['The Midnight Foundation and insiders control about 80% of all NIGHT', 'A large reserve is expected to start paying out around January 2027', 'An outside bridge was hacked in July 2026 and 515 million NIGHT were taken (Midnight itself was not hit)'],
   cg: 'https://www.coingecko.com/en/coins/midnight-3' },
 { id: 'walrus-2', sym: 'WAL', name: 'Walrus', tag: 'Data storage for AI, built by the makers of Sui (launched Mar 2025)', cap: 'max',
   warn: 'Keep with care: new coins come out every month until 2033, and it earns very little in fees so far.',
   snap: { p: 0.0195, circ: 2.724e9, sup: 5e9, ath: 0.7592, atl: 0.0172, rank: 357 },
   lift: ['Built by Mysten Labs, the team that made the Sui blockchain', 'Raised $140 million from a16z, Standard Crypto, Franklin Templeton and others', 'Listed on Binance, Coinbase, Upbit and Kraken, with a hard limit of 5 billion WAL'],
   hold: ['About 60 million WAL (2.2% more) come out every month until 2033', 'Fees were only about $112 thousand over the last year', 'It is 97% below its peak of $0.76'],
   cg: 'https://www.coingecko.com/en/coins/walrus-2' },
 { id: 'falcon-finance-ff', sym: 'FF', name: 'Falcon Finance', tag: 'Synthetic dollar USDf, backed by crypto and tokenised assets (launched Sep 2025)', cap: 'max',
   warn: 'Watch only for now: it hit an all time low this week, and 209 million FF unlock on 29 Dec.',
   snap: { p: 0.0430, circ: 3.749e9, sup: 10e9, ath: 0.7708, atl: 0.03477, rank: 162 },
   lift: ['Runs USDf, a dollar coin with about $1.5 billion in circulation', 'Already a top 200 coin, listed on Binance, Upbit, Bybit and Kraken', 'A fixed top limit of 10 billion FF, so no new coins beyond that'],
   hold: ['About 209 million FF (5.6% more) unlock on 29 Dec 2026, and unlocks come every month', 'Fell about 54% in the week to 11 Dec 2026', 'Run by people from DWF Labs, and USDf briefly lost its dollar link in July 2025'],
   cg: 'https://www.coingecko.com/en/coins/falcon-finance-ff' },
 { id: 'kamino', sym: 'KMNO', name: 'Kamino', tag: 'Lending and trading app on Solana (launched 30 Apr 2024, ten days after the halving)', cap: 'max',
   warn: 'Strongest business here, but 10 billion coins make $1 a big ask.',
   snap: { p: 0.01844, circ: 6.203e9, sup: 10e9, ath: 0.2478, atl: 0.01343, rank: 209 },
   lift: ['About $963 million sits in its app, earning about $59 million a year in fees', 'Listed on Binance, Coinbase and OKX', 'Team rewards are tied to the coin reaching a total value of $1 billion to $10 billion'],
   hold: ['At $1 it would be a $10 billion network, so it needs about 54 times', 'About 229 million KMNO (3.7% more) unlock on 30 Dec 2026, and unlocks come every month', 'Coin holders get none of the fees today'],
   cg: 'https://www.coingecko.com/en/coins/kamino' },
 { id: 'bubblemaps', sym: 'BMT', name: 'Bubblemaps', tag: 'Tool that maps who holds a coin and spots insider wallets (launched Mar 2025)', cap: 'max',
   warn: 'The most speculative pick: a well used tool, but a very small coin.',
   snap: { p: 0.01368, circ: 785.63e6, sup: 1e9, ath: 0.3173, atl: 0.01087, rank: 1005 },
   lift: ['Widely used to expose insider wallets in crypto investigations', 'About 79% of its coins are already out, so unlocks are small', 'Only 1 billion BMT, so $1 means a $1 billion network'],
   hold: ['Very small today, about $11 million, so prices can swing hard', 'No big product update since May 2025'],
   cg: 'https://www.coingecko.com/en/coins/bubblemaps' },
 { id: 'spark-2', sym: 'SPK', name: 'Spark', pin: 3, tag: 'Big lending and savings platform in the Sky family, the makers of the DAI dollar coin (launched Jun 2025)', cap: 'max',
   warn: 'Real business with buybacks, but only about a third of its coins are out so far.',
   snap: { p: 0.0130, circ: 3.586e9, sup: 10e9, ath: 0.1845, atl: 0.01032, rank: 394 },
   lift: ['Billions of dollars are deposited with it, earning about $172 million a year in fees', 'Part of its revenue buys back SPK, and a vote has proposed burning about 204 million coins', 'Listed on Binance, Coinbase, OKX and Bybit'],
   hold: ['Only about 36% of SPK are out, and farming rewards and team unlocks keep adding more', 'At $1 it would be a $10 billion network, so it needs about 77 times', 'Deposits fell about 42% in the month to mid December 2026'],
   cg: 'https://www.coingecko.com/en/coins/spark' },
 { id: 'sign-global', sym: 'SIGN', name: 'Sign', pin: 10, tag: 'Digital ID and signing tools used by governments, backed by Sequoia and YZi Labs (launched Apr 2025)', cap: 'max',
   warn: 'Strong backers and real customers, but a big unlock of backer and team coins lands on 15 Jan 2027.',
   snap: { p: 0.00882, circ: 2.843e9, sup: 10e9, ath: 0.1311, atl: 0.00622, rank: 604 },
   lift: ['The company says it earned about $15 million in 2024, and it spent $12 million buying back SIGN in Aug 2025', 'Building a national digital ID with Sierra Leone and Bhutan, and works with Thailand and Abu Dhabi', 'Backed by Sequoia and YZi Labs (formerly Binance Labs), and listed on Binance, Coinbase and Bybit'],
   hold: ['About 667 million SIGN for backers and the team unlock on 15 Jan 2027, about 23% more coins on the market', 'Its revenue is reported by the company only, and no buyback has been confirmed in 2026', 'At $1 it would be a $10 billion network, so it needs about 113 times'],
   cg: 'https://www.coingecko.com/en/coins/sign' },
 { id: 'kgen', sym: 'KGEN', name: 'KGeN', pin: 11, tag: 'Verified human network that supplies people made data to AI labs, backed by Accel and Jump (launched Oct 2025)', cap: 'max',
   warn: 'High risk: strong backers, but its big revenue claim does not show up on outside trackers.',
   snap: { p: 0.06152, circ: 265.659e6, sup: 978e6, ath: 0.6499, atl: 0.05407, rank: 795 },
   lift: ['About $50 million raised from Accel, Jump Crypto, Aptos and Polygon, with Prosus Ventures also named', 'The company says its yearly revenue reached $85.8 million in March 2026, and part of its AI lab income buys back KGEN', 'Only 978 million KGEN can ever exist, after 22 million were burned in June 2026'],
   hold: ['Outside trackers show almost no revenue since March 2026, and the revenue has not been checked by an independent auditor', 'Team and investor coins started unlocking in October 2026 and keep coming for 4 years', 'The price is close to its lowest ever, about 90% below its peak'],
   cg: 'https://www.coingecko.com/en/coins/kgen' },
 { id: 'lista', sym: 'LISTA', name: 'Lista DAO', pin: 12, tag: 'BNB staking and lisUSD lending on BNB Chain, backed by Binance Labs (launched Jun 2024)', cap: 'max',
   warn: 'High risk: real fees, but money held in it is down 67% from its peak and it has only one backer.',
   snap: { p: 0.08132, circ: 430.044e6, sup: 1e9, ath: 0.8428, atl: 0.04363, rank: 465 },
   lift: ['Earns real fees of about $13.7 million a year, shown on DefiLlama, and part of its BNB staking income buys back LISTA', 'No more than 1 billion LISTA can exist, and about 20% were burned in Aug 2025', 'Very little selling waiting: the next unlock, on 20 Dec 2026, is under 1% of the coins out'],
   hold: ['Money held in it fell from $2.5 billion in Oct 2025 to about $840 million in Dec 2026', 'Only one known backer, Binance Labs ($10 million), and holders get only a small share of the fees', 'Hit by problems with outside coins it accepts as security in Oct 2025, Nov 2025 and Mar 2026 (most of the Mar 2026 loans were repaid)'],
   cg: 'https://www.coingecko.com/en/coins/lista-dao' },
 { id: 'canton-network', sym: 'CC', name: 'Canton Coin', pin: 13, tag: 'Coin of the Canton Network, the blockchain big banks use for tokenised assets (launched Jul 2024)', cap: 'none',
   warn: 'Breaks this page\'s supply rule: there is no top limit, and new CC are created every day. On the list at MTG\'s request.',
   snap: { p: 0.07268, circ: 40.242e9, sup: 40.242e9, ath: 0.1942, atl: 0.059, rank: 28 },
   lift: ['Big finance is building on it: Goldman Sachs was approved to help run the network (8 Dec 2026), and India\'s clearing house CCIL chose Canton for settlement (10 Dec 2026)', 'Every network fee burns CC, so more use removes more coins', 'A Canton Coin ETF from REX-Osprey has a filing date of 8 Jan 2027, and Nasdaq listed CNTN holds CC'],
   hold: ['No top limit: about 40.2 billion CC today, and new CC are created every day as rewards', 'At $1 it would be worth over $40 billion with today\'s supply, about 14 times today\'s price', 'About 63% below its Feb 2026 peak of $0.19, and down about 20% in the month to 13 Dec 2026'],
   cg: 'https://www.coingecko.com/en/coins/canton-network', more: { href: '/canton-weekly/', t: 'Read MTG\'s Canton weekly report' } },
 { id: 'handlpay', alt: 'handl-pay', sym: 'HANDL', name: 'HandlPay', pin: 14, tag: 'Payments app that sends dollar coins to a WhatsApp number, email or social media name (launched Jun 2026)', cap: 'max',
   warn: 'High risk: the smallest coin on this list, worth only about $1 million, so the price can swing hard.',
   snap: { p: 0.00195, circ: 695.1e6, sup: 1e9, ath: 0.01164, atl: 0.0002929, rank: 2487 },
   lift: ['Send dollar coins to a WhatsApp number, email or social media name, with no wallet address needed', 'HANDL pays the app\'s fees and unlocks premium features, and the app works with the Canton Network for private payments', 'Only 1 billion HANDL can ever exist, and about 70% are already out'],
   hold: ['Very small today, about $1 million in value, with little daily trading', 'More than 80% below its June 2026 peak of about 1.2 cents', 'At $1 it would be a $1 billion network, hundreds of times today\'s price'],
   cg: 'https://www.coingecko.com/en/coins/handlpay' },
 { id: 'space-and-time', sym: 'SXT', name: 'Space and Time', pin: 2, tag: 'Proven data and database answers, backed by Microsoft (launched May 2025)', cap: 'max',
   warn: 'Little selling waiting, but it needs one of the biggest jumps on this list.',
   snap: { p: 0.007022, circ: 4.647e9, sup: 5e9, ath: 0.1621, atl: 0.005788, rank: 493 },
   lift: ['About 93% of its coins are already out, so little selling is waiting', 'Launched a product for big companies in November 2026, with Maple Finance among the first users', 'Listed on Binance, Coinbase, Kraken and Upbit'],
   hold: ['It needs one of the biggest jumps on this list, well over 100 times', 'Companies can use its product without buying SXT'],
   cg: 'https://www.coingecko.com/en/coins/space-and-time' }
];
const OUT = [
 { id: 'solv-protocol', sym: 'SOLV', name: 'Solv Protocol', why: 'Two security problems in 2026, money in it down about 90%, and holders get none of the fees', snap: { p: 0.0034, sup: 9.66e9 } },
 { id: 'renzo', sym: 'REZ', name: 'Renzo', why: 'Business shrank about 98% from its peak, and buybacks stopped in March 2026', snap: { p: 0.0025, sup: 10e9 } },
 { id: 'treehouse', sym: 'TREE', name: 'Treehouse', why: 'Money in it fell 94% and its buyback was suspended in May 2026', snap: { p: 0.0215, sup: 1e9 } },
 { id: 'magic-eden', sym: 'ME', name: 'Magic Eden', why: 'Removed at the owner\'s request, replaced by Spark', snap: { p: 0.02755, sup: 1e9 } },
 { id: 'plume', sym: 'PLUME', name: 'Plume', why: 'About 20% more coins every year, and its chain is barely used', snap: { p: 0.00817, sup: 10e9 } },
 { id: 'hyperlane', sym: 'HYPER', name: 'Hyperlane', why: 'Big monthly unlocks on a tiny coin, and holders get none of the fees', snap: { p: 0.0327, sup: 1e9 } },
 { id: 'zerobase', sym: 'ZBT', name: 'ZEROBASE', why: 'Money in its product fell 89%, and its website was hacked in Dec 2025', snap: { p: 0.04761, sup: 1e9 } },
 { id: 'solayer', sym: 'LAYER', name: 'Solayer', why: 'Money in it fell 98%, and insiders unlock coins every week until 2029', snap: { p: 0.03497, sup: 1e9 } },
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
 { id: 'aethir', sym: 'ATH', name: 'Aethir', why: '42 billion coins, so $1 would mean a $42 billion network. Its ticker ATH is its name, not an all-time high', snap: { p: 0.002629, sup: 42e9 } },
 { id: 'ethena', sym: 'ENA', name: 'Ethena', why: 'Launched 2 Apr 2024, before the April 2024 halving, and already above 10 cents', snap: { p: 0.12, sup: 15e9 } },
 { id: 'rain', sym: 'RAIN', name: 'Rain', why: 'About 1.15 trillion coins', snap: { p: 0.001831, sup: 1.15e12 } },
 { id: 'linea', sym: 'LINEA', name: 'Linea', why: '72 billion coins', snap: { p: 0.001689, sup: 72e9 } }
];
const REF = [
 { id: 'ripple', sym: 'XRP', name: 'XRP today', snap: { p: 0.7923, mc: 50.5e9 } },
 { id: 'solana', sym: 'SOL', name: 'Solana today', snap: { p: 58.14, mc: 34.6e9 } },
 { id: 'bitcoin', sym: 'BTC', name: 'Bitcoin', snap: { p: 48547.29 } }
];
const DATES = [
 { d: '2026-12-18', sym: 'BMT', t: 'Bubblemaps unlock: about 10 million BMT', s: 'About 1.2% more BMT for early investors. Small, because most BMT are already out.' },
 { d: '2026-12-19', sym: 'CC', t: 'Canton upgrade: post-quantum signing goes live', s: 'Canton\'s main network adds signing that is built to resist future quantum computers. A network upgrade, not an unlock.' },
 { d: '2026-12-20', sym: 'LISTA', t: 'Lista DAO unlock: about 3 million LISTA', s: 'Under 1% more LISTA. Small.' },
 { d: '2026-12-27', sym: 'WAL', t: 'Walrus unlock: about 60 million WAL', s: 'About 2.2% more WAL reach the market. This repeats on the 27th of every month until 2033.' },
 { d: '2026-12-28', sym: 'SIGN', t: 'Sign unlock: about 50 million SIGN', s: 'About 1.8% more SIGN for community rewards. Small.' },
 { d: '2026-12-29', sym: 'FF', t: 'Falcon Finance unlock: about 209 million FF', s: 'About 5.6% more FF can reach the market. Unlocks often bring selling, and FF unlocks every month.' },
 { d: '2026-12-30', sym: 'KMNO', t: 'Kamino unlock: about 229 million KMNO', s: 'About 3.7% more KMNO can reach the market. Kamino unlocks every month.' },
 { d: '2027-01-07', sym: 'KGEN', t: 'KGeN unlock: about 4.6 million KGEN', s: 'About 1.7% more KGEN. Small, but team and investor coins now unlock every month.' },
 { d: '2027-01-08', sym: 'SXT', t: 'Space and Time unlock: about 82 million SXT', s: 'About 1.8% more SXT. Small, because most SXT are already out.' },
 { d: '2027-01-08', sym: 'CC', t: 'Canton Coin ETF: REX-Osprey filing date', s: 'The date REX-Osprey set for its Canton Coin ETF filing to take effect. It has moved before and can move again.' },
 { d: '2027-01-15', sym: 'SIGN', t: 'Sign unlock: about 667 million SIGN', s: 'About 23% more SIGN for backers and the team. A big unlock, so watch for selling around this date.' },
 { d: '2027-01-31', sym: 'NIGHT', approx: true, t: 'Midnight reserve may start paying out (around January)', s: 'Expected when anyone can start running the network. The reserve is a large share of all NIGHT, so watch how fast it pays out.' },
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
 if (a > 0 && a < 0.001) return s + v.toPrecision(3);
 return s + v.toFixed(5);
}
function count(n) { return n >= 1e12 ? (n / 1e12).toFixed(2) + ' trillion' : n >= 1e9 ? (n / 1e9).toFixed(n >= 1e11 ? 0 : 1) + ' billion' : (n / 1e6).toFixed(0) + ' million'; }
function pct(v) { if (v == null || !isFinite(v)) return ''; return `<span class="${v >= 0 ? 'up' : 'dn'}">${v >= 0 ? '▲' : '▼'} ${Math.abs(v).toFixed(1)}%</span>`; }
function times(p) { const x = 1 / p; return x >= 100 ? Math.round(x).toLocaleString('en-US') : x >= 10 ? Math.round(x) : x.toFixed(1); }

// merge live data over the snapshot
function coin(c) {
 const l = S.live && (S.live[c.id] || (c.alt && S.live[c.alt]));
 if (!l || !l.current_price) return { ...c, p: c.snap.p, circ: c.snap.circ, sup: c.snap.sup, mc: c.snap.mc || (c.snap.circ ? c.snap.p * c.snap.circ : null), rank: c.snap.rank, ath: c.snap.ath, atl: c.snap.atl, live: false };
 const sup = l.max_supply || l.total_supply || c.snap.sup;
 return { ...c, p: l.current_price, circ: l.circulating_supply || c.snap.circ, sup, mc: l.market_cap || null, rank: l.market_cap_rank, ath: l.ath || c.snap.ath, atl: l.atl || c.snap.atl, athD: l.ath_date, atlD: l.atl_date, img: l.image,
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
function day(iso) { if (!iso) return ''; const d = new Date(iso); return isNaN(d) ? '' : d.toLocaleDateString('en-ZA', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'Africa/Johannesburg' }); }
function far(p, ref) { const v = (p / ref - 1) * 100; return Math.abs(v) >= 100 ? Math.round(Math.abs(v)).toLocaleString('en-US') + '%' : Math.abs(v).toFixed(0) + '%'; }
function daysTo(iso) { const t = new Date(iso + 'T00:00:00+02:00').getTime(); return Math.ceil((t - Date.now()) / 864e5); }

function render() {
 const picks = PICKS.map(coin).sort((a, b) => ((a.pin || 9) - (b.pin || 9)) || (b.p - a.p)), outs = OUT.map(coin).sort((a, b) => b.p - a.p), refs = REF.map(coin);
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
  const athLine = c.ath ? `${money(c.ath)}<small class="mu ext-s">${c.p < c.ath ? far(c.p, c.ath) + ' below it now' : 'New high today'}${day(c.athD) ? ' · ' + day(c.athD) : ''}</small>` : '<small class="mu">not shown</small>';
  const atlLine = c.atl ? `${money(c.atl)}<small class="mu ext-s">${c.p > c.atl ? far(c.p, c.atl) + ' above it now' : 'New low today'}${day(c.atlD) ? ' · ' + day(c.atlD) : ''}</small>` : '<small class="mu">not shown</small>';
  return `<article class="card" aria-labelledby="h-${c.sym}">
   <div class="ct">${logo(c)}<div><h3 id="h-${c.sym}">${esc(c.name)} <span class="mu" style="font-family:var(--b);font-size:15px;font-weight:800">${esc(c.sym)}</span></h3><div class="tag">${esc(c.tag)}</div></div>${c.rank ? `<span class="rank">#${c.rank}</span>` : ''}</div>
   <div class="pricerow"><div class="price">${money(c.p)}</div><div class="chips">${c.d24 != null ? `<span class="chip">${pct(c.d24)} 24h</span>` : ''}${c.d7 != null ? `<span class="chip">${pct(c.d7)} 7d</span>` : ''}</div></div>
   ${spark(c.spark)}
   ${c.warn ? `<p class="warn">${esc(c.warn)}</p>` : ''}
   <div class="need"><div class="n">${times(c.p)}x</div><p>The price would need to grow about <b>${times(c.p)} times</b> to reach $1.</p></div>
   <div class="stats">
    <div class="stat"><div class="l">Value today</div><div class="v">${money(c.mc)}</div></div>
    <div class="stat"><div class="l">${c.cap === 'none' ? 'Value at $1 (today\'s coins)' : 'Value at $1'}</div><div class="v">${money(atOne)}</div></div>
    <div class="stat ext"><div class="l">ATH - All-time high</div><div class="v">${athLine}</div></div>
    <div class="stat ext"><div class="l">ATL - All-time low</div><div class="v">${atlLine}</div></div>
    <div class="stat full"><div class="l">${c.cap === 'none' ? 'Coins today (no top limit)' : 'Max supply (fixed)'}</div><div class="v">${count(c.sup)}</div>${inPct != null && c.cap !== 'none' ? `<div class="supbar" aria-hidden="true"><i style="width:${inPct.toFixed(0)}%"></i></div><small class="mu out">${count(c.circ)} out now</small>` : ''}</div>
   </div>
   ${vsXrp ? `<p style="margin:0;font-size:14px">At $1, ${esc(c.name)} would be worth about <b>${vsXrp >= 0.95 ? (vsXrp).toFixed(1) + ' times' : Math.round(vsXrp * 100) + '%'}</b> of XRP's size today.</p>` : ''}
   <div class="blk"><h4>What could lift it</h4><ul>${c.lift.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></div>
   <div class="blk r"><h4>What could hold it back</h4><ul>${c.hold.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></div>
   ${c.more ? `<a class="more" href="${c.more.href}">${esc(c.more.t)}</a>` : ''}
   <a class="more" href="${c.cg}" rel="nofollow noopener" target="_blank">See ${esc(c.sym)} on CoinGecko</a>
  </article>`;
 }).join('');
 // size check
 const rows = picks.map((c) => ({ nm: c.name, sub: c.cap === 'none' ? 'at $1, today\'s coins' : 'at $1', v: c.sup, ref: false })).concat([xrp, sol].map((c) => ({ nm: c.name, sub: 'value today', v: c.live ? c.mc : c.snap.mc, ref: true })));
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
 const ids = PICKS.concat(OUT, REF).flatMap((c) => c.alt ? [c.id, c.alt] : [c.id]).join(',');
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
