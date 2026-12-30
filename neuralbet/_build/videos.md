# What the videos and calls say (transcribed in full, 26 Dec 2026)

Machine transcripts of all eight recordings MTG sent, read in full. Minutes are [min:sec] in the recording. Nobody on the calls is named on the site or here.
Where a recording and Neural Bet's own documents disagree, `/neuralbet/numbers/` shows both (`DIFFER` in neural.py). In writing, its terms and the loan's Market Terms bind.

| Fact | Short video (2:05) | 18 Nov 2026 call (58:31) | 3 Dec 2026 call (38:22) | Guide, terms, tutorials |
|---|---|---|---|---|
| Smallest deposit | $100 | $100 for everyone [8:19 to 8:53, 9:57] | $100 crypto, $200 card [7:31 to 8:14] | Guide $3,000. Tutorial: depends on your region. Card overview video: $200 |
| Largest deposit | | No maximum [9:58] | | No maximum |
| Withdrawal fee, deposit fee | None | None [12:28] | | 0% crypto, 3% card |
| Smallest withdrawal | None [1:21] | Leave $100 in [19:46] | $5, no maximum [10:02 to 10:12] | $5 |
| Time to withdraw | Any time | Minutes, could be hours, 48 h on the slide [12:28 to 13:28] | Minutes to a couple of hours, 48 h in the PDF [9:15] | No time named; Market Terms decide |
| Withdraw as | | USDC on Polygon only, for now [10:12] | Polygon only [10:17] | |
| Networks in | Polygon, Ethereum | Polygon, ERC20, BEP20 works [9:16 to 10:07] | BEP20 tested | Polygon, BNB Smart Chain, Ethereum |
| Card money | | | 30 days hold [12:00] | 30 days hold |
| Gain a month | 13% to 20%, not guaranteed | Average 14 to 15, range 13 to 20, best 22, October 13.9 [14:24] | 13 to 20, best 22, November 12.9 [6:00, 13:42] | Varies, can be zero. Calculator opens at 10% |
| Example pair | 42c + 55c = 97c | | At least a 3% gap before it trades [5:00] | 48c + 49c, 300 pairs |
| Speed | 108 ms | | | 92 ms |
| Split | 50 / 35 / 15, 10 levels | 5% x 5 levels, 2% x 5 levels, on earnings [26:41 to 30:08] | $100 earned pays the inviter $5 [35:30]; inviting is optional [36:09] | 35% of the whole gain. Telegram PDF: 4 levels in Europe |
| Capacity | | $80M at most, about $10M in it [48:23 to 50:43] | | $50M |
| Proof | | Trading shown twice a month after signing an NDA [31:59] | Trade history is not live, so nobody copies it [34:01] | |
| Insurance | | None that the host knows of [41:12] | | No guarantee |

Never used on the site: the calls' advice about country limits, the names of hosts and callers, and any earnings claim as a promise.

## The app walkthrough on the site (27 Dec 2026)

Neural Bet's own film "NeuralBet App Walkthrough" (4:35, 9:16, sample data only), from MTG's Drive. MTG: "Add to the attached video where it will be useful,
where it will help someone understand how to navigate the neural pet app, and publish." Whole on `/neuralbet/the-app/#watch` with 12 moments (`MOMENTS`), and since
the facelift (27 Dec 2026) as a play button on the pages listed in `VIDS_ON`. `/neuralbet/the-app/?t=66` opens it at 1:06.
To swap it: put the new MP4 and its light cut (480p, about 300 kbps) in `neuralbet/media/` (ignored by git), run `python3 tools/media/r2media.py sync`, put
the first 8 characters of each MD5 in `VID`, check the times in `MOMENTS`, run `cover.py <mp4>`, put the first 6 characters of the new cover's MD5 in `pv`, run `build.py`. To take it off: remove `tour`
from `ABOVE` and 'app' from `VIDS_ON` in neural.py, `VOBJ` in build.py and the video entry in sitemap-home.xml, then delete the two files from the bucket.

## The deposit and withdrawal tutorials (27 Dec 2026)

MTG, on Neural Bet's own 3:58 tutorial: "I want you to create a proper, proper, step by step tutorial video based on this one. And make sure that my one is much better and much clearer. I
don't like the accent of the presenter on this one. So, on my one, make sure that you use a clear voice, a male voice." His is `TUT` in neural.py (4:09, 9:16, his own V3 voice, our own drawings
of the screens, example amounts; kit and words: `tools/neuralbet-tutorial/`). It plays on `/neuralbet/deposits-and-withdrawals/#tutorial` with 12 moments (`TUTM`); the company's own film
came off the site on 27 Dec 2026 (MTG, the facelift). A new cut: put the files in `neuralbet/media/` (ignored by git), run `python3 tools/media/r2media.py sync`, then change `v` and `lv`.

**After uploading a new film, wait a minute before opening its new address** (27 Dec 2026): the first check came seconds after the upload, Cloudflare still handed out the old file and kept it under the
new address for 4 hours. The way out: a longer fingerprint in `TUT['v']` (10 characters instead of 8), so the address is new again.

## BNB Chain, for deposits and withdrawals (30 December 2026)

Neural Bet's announcement to its members, sent by MTG with his own Receive screen: "The Binance Smart Chain (BNB Chain) is now available in your Neural Wallet." The wallet lists 5 networks: USDT and USDC on BNB Chain, Polygon, Ethereum and
Arbitrum, USDC only on Base. On the site: `NETS` in neural.py (the list on the deposits page, `NEW_NET` is the New badge), FACTS, DEP, WDR and two answers, topics.py `io`, the scene `io` in stage.js, llms.txt. MTG's tutorial shows Polygon as its
example, which still works: the page says so.
