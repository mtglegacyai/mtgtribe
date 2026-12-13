# Canton Weekly tracker

## Weekly log (newest first)

| Date | CC price | 7d | CNTN | Key event | Web page |
|---|---|---|---|---|---|
| 2026-12-13 | $0.0696 | -0.3% | $1.16 (11 Dec) | Flat week in a $0.066 to $0.074 box while BTC bounced 9%; Goldman Sachs SV weight approved (CIP-0134, 8 Dec); Fairmint NFT standard approved (CIP-0133) with 4.5M CC dev fund; CCIL picks Canton; LSEG and Broadridge deposit cash plan; post-quantum ML-DSA on MainNet 19 Dec; REX-Osprey ETF amendment moved to 8 Jan 2027; CNTN new 52w low $1.055 (8 Dec) | Published automatically |
| 2026-12-06 | $0.0700 | -3.5% | $1.20 (4 Dec) | Crypto crash (BTC -25%, ETH -15%, Fear and Greed 6) after a quantum-safe encryption warning; CC broke $0.071, wick to $0.0612 on 5 Dec (lowest since Dec 2025), bought back to $0.070 in a day; 15M CC universal burn build grant to a vote (2 Dec); CC live on Solana via LayerZero; DA signs Sharegain and NRI; Broadridge repo record $397B a day | Published automatically |
| 2026-11-29 | $0.0726 | -2% | $1.29 (27 Nov) | Quiet sideways week, $0.071 held, bounces capped near $0.078; CIP-0132 universal burn Phase 1 approved (24 Nov); ABN AMRO Clearing, Deloitte, IBM among 10 validator applicants; DTC-tokenized assets move on Saturdays; CNTN president bought 50,000 shares | Published automatically |
| 2026-11-22 | $0.0736 | -8% | $1.21 (20 Nov) | $0.075 support broke 20 Nov, low $0.071 (lowest since Dec 2025); CapConnect+ approved as Super Validator (CIP-0131, 18 Nov); CIP-0132 universal burn Phase 1 proposed; Talos, Marex, Broadridge tokenized Treasury plan; CNTN Q3 first positive adj. EBITDA | Published after MTG said put it live |
| 2026-11-15 | $0.0801 | -14% | $1.71 (13 Nov) | Market-wide sell-off (BTC -14%, Fear and Greed 10), CC lowest since Dec 2025; Nomura approved as Super Validator (CIP-0130); DA and Progmat tokenized JGB MOU | Published automatically |
| 2026-11-08 | $0.0927 | -5% | $2.06 (6 Nov) | SEC staff no-action letter on CC (3 Nov), DTCC live on Canton, first tokenized CNTN trades on TSV (4 Nov) | Live |
| 2026-11-01 | $0.0962 | -5% | $1.98 (30 Oct) | CIP-0129 universal burn approved, tokenized CNTN announced | Live (first report) |

## Current levels (13 Dec 2026)

- Resistance: $0.074 (7 Dec high, top of the box; 20 day average $0.0725 just below), $0.079 (1 Dec high), then $0.083 (50 day area)
- Support: $0.066 (8 Dec low, floor of the box), $0.061 (5 Dec wick low), $0.059 (all-time low, 6 Dec 2025)
- Indicators (Kraken daily): RSI(14) about 41 (up from 37), MACD below zero but crossed above its signal, histogram widening; 20d $0.0725, 50d $0.083, 200d $0.114. Volume cooler ($8 to 11M a day on CoinGecko)
- Futures: about $18.9M open interest across 5 venues (Binance $9.8M, Bybit $4.7M, OKX $2.6M, Hyperliquid $1.6M, Bitget $0.3M); funding slightly negative on all.
  Use CoinGecko /derivatives/exchanges/<id>?include_tickers=unexpired (binance_futures, bybit, okex_swap, hyperliquid, bitget_futures)
- Burn vs mint: supply 40.17B to 40.21B CC in a week; cumulative burn 6.49B CC (13 Dec, cantonnews.org/network) vs 6.41B on 1 Dec; rewards minted about 15.4M CC a day
- Market: Fear and Greed 5 to 7 all week (7 on 13 Dec); BTC $48.1K (+9% 7d, above $50K briefly 9 Dec), ETH $1,474 (+9% 7d)

## Open questions

- Does CC break out of the $0.066 to $0.074 box? It lagged the BTC bounce this week.
- Universal burn build grant (DA and Outer Sunset, 15M CC, dev fund PR 1107): vote from 2 Dec, ends about 23 Dec (tally not verified). Then a MainNet date for CIP-0129 Phase 1.
- Post-quantum ML-DSA activation on MainNet 19 Dec (Splice 0.10.6): did it go smoothly? DA's 30.35M CC post-quantum grant request (PR 1357).
- Staking draft (Saraniecki, 7 Dec): stakers 50% of SV reward budget, 100% at next halving. Watch for a CIP number.
- REX-Osprey Canton Coin ETF: amendment effective date now 8 Jan 2027 (not an approval). Grayscale S-1 from June.
- Nine validator applicants (Fujitsu, Cyfrin, BLOSAFE named), concerns due 16 Dec. Earlier list (ABN AMRO Clearing, Deloitte, IBM) and Zenith swap: no update found.
- CCIL integration timeline; LSEG DiSH link to Broadridge DLR; DTCC proxy voting H1 2027.
- CNTN: shares outstanding 81.64M (10-Q cover, 13 Nov). The Crypto Stocks Radar uses 218.4M shares for CNTN: check which is right. 52 week low $1.055 (8 Dec).
- Any CC spot listing on Binance or VALR? (None 13 Dec.) Digital Asset IPO: nothing found.

## Notes for the next run

- 13 Dec: prepare.py now drops the PRENET 🏆 span from the stream names (it was being read into the spoken script). CCIL is named unlinked (its site refused automated checks); LSEG and HQLAx added to official_links.py.

- build.py needs Python 3.12 or newer (f-string syntax): run it with python3.12. check_og.py also needs python3.12 (PIL).
- Pages to update: none this week (no new listing).
- 6 Dec: CC also trades as a bridged token on Solana and BNB Chain (LayerZero); fake CC tokens exist on Solana. Consider a short safety note on /cc/ if MTG wants it.
- 29 Nov: video 3:38 (fixed scenes about 2 min with 7 streams); keep the week's own scenes very short. Per CLAUDE.md (27 Nov) MTG never says "Let's Get This Crypto!" in his voice: the outro narration ends at "See you on the next one." (on screen only).
