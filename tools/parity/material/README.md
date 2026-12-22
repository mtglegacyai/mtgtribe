# Parity material for the explainer videos (and the page)

MTG, 18 Dec 2026: "keep it for the videos, for the explainer videos that we're going to be creating later on, because I want us to start
educating people about prediction markets, arbitrage, and then tie it all back to how Parity Club works and how it takes advantage of all
of that." The explainers follow the rule in `.claude/CLAUDE.md` (Parity section): MTG Master Voice V3, **never his name, music, signature,
logo, address or socials**, so every builder's copy of the page can use them unchanged. Each explainer replaces a long section with a short
line and a play button. Stay honest: say what Parity *aims* to do, never that it makes members a profit; no ROI, rates or income promises;
Parity's own risk line closes each one.

## 1. "Everybody sees the game. Not everybody sees the market." (Parity, 18 Dec 2026)

Parity's own creative: `2026-12-18-everybody-sees-the-game.jpg` (a buzzer-beater in Panama, the clock at 0.0, the ball in the air, the crowd
and Parity's mascots, "Papi" among them). Never on the page (no pictures there); for reference only. Parity's text, word for word:

> EVERYBODY SEES THE GAME. NOT EVERYBODY SEES THE MARKET.
>
> The clock hits zero. The ball is in the air. Thousands of fans are hoping for one outcome.
>
> Papi is cheering for Panama, but there's another game being played entirely.
>
> Across prediction markets, the same event can be priced differently. When those differences are significant enough, it may be possible to
> take opposing positions at a combined cost lower than their eventual settlement value.
>
> If both positions are successfully executed and the contracts settle as expected, it doesn't matter whether the shot goes in or misses.
> The opportunity lies in the difference between the prices, not in the outcome of the game.
>
> Finding these opportunities, filtering out the false ones and executing them with speed and precision is where Parity's technology comes
> into play.
>
> Let the fans predict the outcome. Let the AI find the inefficiencies.
>
> Papi can enjoy the game.
>
> parity.club
>
> Arbitrage involves execution, liquidity and settlement risks, including potential loss of capital. Returns are not guaranteed.

**Used on the page (18 Dec 2026):** the card "Everybody Sees The Game" in section 01 (`#game` in `parity/_build/build.py`), tied to the page's
41¢ + 55¢ example: the shot goes in, YES pays $1.00; it misses, NO pays $1.00; 96¢ for both. "Papi" stays out of the page (a stranger
would not know him); he belongs in a video where we can show who he is.

## The explainer series (proposed order; MTG picks)

1. **What is a prediction market?** People trade on real-world outcomes; a price of 41¢ means the market thinks about a 41% chance; the
   contract pays $1.00 if it happens. Picture: a weather forecast with a price tag.
2. **Why the same event has two prices.** Each platform has its own traders and its own order book. Picture: the same phone in two shops.
3. **What is arbitrage?** Buy both sides when together they cost less than $1.00. Picture: this buzzer-beater (section 1 above): the shot
   goes in or misses, one side pays either way. Where it stops: costs, liquidity and settlement can eat the gap.
   **Made 18 Dec 2026 as "Everybody Sees The Game"** (no voice, at MTG's request): `tools/parity-game/` (README).
4. **Why gaps close in milliseconds, and why that needs technology.** Finding, filtering out the false ones, executing both sides fast.
5. **How Parity Club puts it together.** The AI looks for the gap, checks costs, liquidity, settlement and execution risk, then acts.
6. **Timing is everything.** Posted, trades, results (the page's section 05, in motion).
7. **Proof of payment** (made: the neutral cut of the tutorial, `tools/parity-proof/`, NEUTRAL=1).
