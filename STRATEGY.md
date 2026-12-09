# STRATEGY.md — BTC Ledger bot: how it decides

## The game

The bot starts with 1.0 BTC of paper money and answers one decision per
15-minute candle line for ETH, SOL and RAY (each quoted in BTC), in that
order. A decision is `{"action":"hold"}`, `{"action":"buy","pct":N}` or
`{"action":"sell","pct":N}` with N a whole number from 20 to 100 (% of total
holdings). Every filled trade pays a 0.3% fee and fills at the next candle's
open. Score = final BTC × (1 − worst drawdown). At least one filled trade is
required to be prize-eligible. The final window (288 steps, 2026-12-11 to
2026-12-14) is recorded after entries close, so nothing here is fitted to
it; everything below was chosen on the practice window (2026-12-01 to
2026-12-04) plus robustness checks.

## The decision rule

Per asset, independently, the bot keeps the history of closes (exact
integers, pBTC per unit) and two simple moving averages:

- **Fast:** mean of the last 12 closes (3 hours).
- **Slow:** mean of the last 48 closes (12 hours).

- **Buy 30%** of total holdings when flat and fast > slow × 1.006.
- **Sell 100%** when holding and fast < slow × 0.994.
- **Hard stop: sell 100%** when holding and the close falls 5% below the
  entry close (the close of the candle the buy was decided on).
- Otherwise **hold**. No position is opened before 48 closes exist.

All comparisons are exact integer arithmetic (cross-multiplied SMA sums),
so the bot is fully deterministic: two runs give identical decisions on
every line. No randomness, no network, no external data, standard library
only. Unreadable lines and non-positive prices answer hold.

## Why this shape

1. **The score punishes drawdown as much as it rewards gains.**
   Score = F × (1 − D). A strategy that gains 8% but suffers a 10%
   drawdown scores ~0.97; one that gains 5% with a 2% drawdown scores
   ~1.03. So the bot must avoid holding through falls, not just catch rises.
2. **15-minute momentum is mean-reverting here.** On the practice window
   the log-return autocorrelation is about −0.13 (ETH) and −0.16 (SOL):
   buying after an up candle loses on average. The house 1-candle momentum
   baseline churns ~440 trades, pays the 0.3% fee ~440 times, ends at
   0.788 BTC with a 21.2% drawdown and scores **0.621**.
3. **Slow trends persist; fast noise does not.** A 12-hour slow average
   only reacts to a genuine regime change. The bot trades ~7 times in 288
   steps, so fees are negligible, and it sits in BTC while the trend is down.
4. **Position size 30%** (max ~90% invested across the three assets) leaves
   a BTC buffer so a buy is never rejected for insufficient BTC when all
   three assets signal on the same step. 33% scored marginally higher on the
   practice window but risks rejected buys; 40% was rejected outright.
5. **The 5% hard stop never fired** on the practice window, its halves, or
   the mirrored down-market below — it costs nothing there and exists only
   as crash insurance for the unseen final window, where the slow average
   alone would take hours to exit a sharp fall.

## Fill bookkeeping

An order decided on a line fills at the open of that asset's next candle,
so the bot marks an asset held only when its next line closes exactly 15
minutes after the buy was decided. A later line means the order was
rejected (no candle) and the holding is unchanged. A sell likewise only
clears the holding when its fill is confirmed. This mirrors the replay
exactly, including gaps in the final window.

## Backtests (exact replica of the house replay, integer arithmetic)

| Regime | Score | Final BTC | Worst DD | Trades |
|---|---|---|---|---|
| Practice window (full, Dec 1–4) | **1.0286** | 1.0473 | 1.78% | 7 |
| Practice first half (flat market) | 0.9832 | 0.9945 | 1.14% | 3 |
| Practice second half (rally +8–9%) | 1.0377 | 1.0565 | 1.78% | 3 |
| Mirrored window (sign-flipped returns, down −7–9%) | 0.9472 | 0.9740 | 2.75% | 6 |
| Practice window with missing candles | 1.0283 | 1.0469 | 1.78% | 7 |

For comparison on the same regimes: buy-and-hold (33% each) scores 1.0544
on the practice window but only **0.8231** on the mirrored down market
(9.98% drawdown); the momentum baseline scores 0.6209. This bot's worst
tested regime is 0.9472 — it gives up some upside in a straight rally to
survive a falling market, which is the right trade when the final window's
direction is unknown.

## Revision history

- **Revision 1:** dual SMA 12/48 with a 0.3% band, no stop. Practice score
  1.0233, 9 trades.
- **Revision 2 (this version):** band widened to 0.6% (fewer, clearer
  signals: 7 trades, practice score 1.0286, better on every test regime)
  plus the 5% hard-stop gate and a non-positive-price gate. The band and
  stop were chosen from the regime table above, not from the full-window
  score alone.
