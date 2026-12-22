# Canton Weekly tracker

## Weekly log (newest first)

| Date | CC price | 7d | CNTN | Key event | Web page |
|---|---|---|---|---|---|
| 2026-12-20 | $0.0772 | +10% | $1.18 (18 Dec) | Broke out of the $0.066 to $0.074 box (first close above $0.074 on 18 Dec, high $0.0795 on 19 Dec) while BTC fell 3%; post-quantum ML-DSA-65 live on MainNet 19 Dec; Goldman Sachs plan cleared second vote 13 to 0 (17 Dec); native USDC via Circle Mint; universal burn Phase 1 grant (15M CC) and PQC grant (15.25M CC) merged; CIP-0135 proposed; CNTN CEO and COO bought shares | Published automatically |
| 2026-12-13 | $0.0696 | -0.3% | $1.16 (11 Dec) | Flat week in a $0.066 to $0.074 box while BTC bounced 9%; Goldman Sachs SV weight approved (CIP-0134, 8 Dec); Fairmint NFT standard approved (CIP-0133) with 4.5M CC dev fund; CCIL picks Canton; LSEG and Broadridge deposit cash plan; post-quantum ML-DSA on MainNet 19 Dec; REX-Osprey ETF amendment moved to 8 Jan 2027; CNTN new 52w low $1.055 (8 Dec) | Published automatically |
| 2026-12-06 | $0.0700 | -3.5% | $1.20 (4 Dec) | Crypto crash (BTC -25%, ETH -15%, Fear and Greed 6) after a quantum-safe encryption warning; CC broke $0.071, wick to $0.0612 on 5 Dec (lowest since Dec 2025), bought back to $0.070 in a day; 15M CC universal burn build grant to a vote (2 Dec); CC live on Solana via LayerZero; DA signs Sharegain and NRI; Broadridge repo record $397B a day | Published automatically |
| 2026-11-29 | $0.0726 | -2% | $1.29 (27 Nov) | Quiet sideways week, $0.071 held, bounces capped near $0.078; CIP-0132 universal burn Phase 1 approved (24 Nov); ABN AMRO Clearing, Deloitte, IBM among 10 validator applicants; DTC-tokenized assets move on Saturdays; CNTN president bought 50,000 shares | Published automatically |
| 2026-11-22 | $0.0736 | -8% | $1.21 (20 Nov) | $0.075 support broke 20 Nov, low $0.071 (lowest since Dec 2025); CapConnect+ approved as Super Validator (CIP-0131, 18 Nov); CIP-0132 universal burn Phase 1 proposed; Talos, Marex, Broadridge tokenized Treasury plan; CNTN Q3 first positive adj. EBITDA | Published after MTG said put it live |
| 2026-11-15 | $0.0801 | -14% | $1.71 (13 Nov) | Market-wide sell-off (BTC -14%, Fear and Greed 10), CC lowest since Dec 2025; Nomura approved as Super Validator (CIP-0130); DA and Progmat tokenized JGB MOU | Published automatically |
| 2026-11-08 | $0.0927 | -5% | $2.06 (6 Nov) | SEC staff no-action letter on CC (3 Nov), DTCC live on Canton, first tokenized CNTN trades on TSV (4 Nov) | Live |
| 2026-11-01 | $0.0962 | -5% | $1.98 (30 Oct) | CIP-0129 universal burn approved, tokenized CNTN announced | Live (first report) |

## Current levels (20 Dec 2026)

- Resistance: $0.0795 (19 Dec high, 1 Dec high and the 50 day average $0.079), then $0.085 (mid November closes)
- Support: $0.074 (old box lid; 20 day average $0.072 just below), $0.069 (15 Dec low), $0.061 (5 Dec wick), $0.059 (all-time low)
- Indicators (Kraken daily): RSI(14) about 55 (up from 41), MACD just below zero, above its signal and rising; 20d $0.072, 50d $0.079, 200d $0.111. Volume $11 to $14M a day midweek (CoinGecko)
- Futures: about $21.4M open interest across 5 venues (Binance $11.5M, Bybit $5.1M, OKX $2.7M, Hyperliquid $1.9M, Bitget $0.3M); funding slightly negative on all.
  Use CoinGecko /derivatives/exchanges/<id>?include_tickers=unexpired (binance_futures, bybit, okex_swap, hyperliquid, bitget_futures)
- Burn vs mint: supply 40.21B to 40.25B CC in a week; cumulative burn 6.60B CC (20 Dec, cantonnews.org/network) vs 6.49B; rewards about 15.5M CC a day
- Market: Fear and Greed 13 (up from 7); BTC $46.4K (-3% 7d), ETH $1,545 (+5% 7d)

## Open questions

- Does CC clear $0.0795 (50 day average)? Holding $0.072 to $0.074 keeps the breakout alive.
- Universal burn: Phase 1 build grant merged 15 Dec (file still says Submitted). Next: the Dedicated Synchronizer Paymaster Model CIP number and a MainNet date for CIP-0129 Phase 1.
- CIP-0135 (lower the free traffic rate to about $10 a month per validator): proposed 14 Dec, watch the vote.
- USD1 Featured Asset vote closes 23 Dec (effective 24 Dec if passed). Applicants Cadwynbloc, Kedge, The Apeing Power, ZTDXLtd: concerns until 23 Dec.
- SV lock deadline: committee recommends moving 31 Dec to 15 Jan 2027.
- tZERO and Marex US Treasury trade on Canton: late Dec or early Jan. Fairmint and Lombard Systems loan pilot early 2027.
- PQC: about 40 validators not on 0.10.6 on 19 Dec; root key rotation fix targeted 31 Mar 2027; new schemes at the 8 May 2027 LSU.
- Staking draft (Saraniecki, 7 Dec): no CIP number yet.
- REX-Osprey Canton Coin ETF: amendment effective date 8 Jan 2027 (not an approval). Grayscale S-1 from June.
- CNTN: shares outstanding 81.64M (10-Q cover, 13 Nov) vs 218.4M on the Crypto Stocks Radar: still to settle. Insider buys 14 and 15 Dec near $1.20.
- Any CC spot listing on Binance or VALR? (None 20 Dec, CoinGecko tickers.) Digital Asset IPO: nothing found.

## Notes for the next run

- 20 Dec: tZERO, Temple Digital Group, World Liberty Financial, Fujitsu added to official_links.py; Lombard Systems named unlinked (no verified address). Binance's API refuses this region: check spot listings through CoinGecko tickers.
- 13 Dec: prepare.py now drops the PRENET 🏆 span from the stream names (it was being read into the spoken script). CCIL is named unlinked (its site refused automated checks); LSEG and HQLAx added to official_links.py.

- build.py needs Python 3.12 or newer (f-string syntax): run it with python3.12. check_og.py also needs python3.12 (PIL).
- Pages to update: none this week (no new listing).
- 6 Dec: CC also trades as a bridged token on Solana and BNB Chain (LayerZero); fake CC tokens exist on Solana. Consider a short safety note on /cc/ if MTG wants it.
- 29 Nov: video 3:38 (fixed scenes about 2 min with 7 streams); keep the week's own scenes very short. Per CLAUDE.md (27 Nov) MTG never says "Let's Get This Crypto!" in his voice: the outro narration ends at "See you on the next one." (on screen only).
