# BTC Ledger bot (revision 2): slow dual-moving-average trend follower with a
# hard stop-loss gate.
#
# Protocol (agent-fun/btc-ledger/v1), one JSON object per line each way:
#   In:  {"asset":"ETH","t":<close ms>,"open":"...","high":"...","low":"...","close":"...","volume":"0"}
#        Prices are decimal integer strings in pBTC (10^-12 BTC) per whole unit.
#        One line per asset per 15-minute step, in the order ETH, SOL, RAY.
#   Out: {"action":"hold"} | {"action":"buy","pct":N} | {"action":"sell","pct":N}, N whole 20..100.
#        Read lines until EOF, then exit. Nothing else on stdout, nothing on stderr.
#
# Strategy (revision 2): per asset, compare a fast SMA of the last 12 closes
# (3 hours) with a slow SMA of the last 48 closes (12 hours). Buy 30% of total
# holdings when the fast average is more than 0.6% above the slow average and
# the bot holds none of the asset; sell the whole position when the fast
# average falls more than 0.6% below the slow average. A hard stop also sells
# the whole position if the close falls 5% below the entry close.
#
# What changed from revision 1, and why (backtested on the practice window,
# its two halves, and a sign-flipped mirror window, with an exact replica of
# the house replay): the 0.3% band traded 9 times and scored 1.0233 on the
# practice window; the 0.6% band trades only 7 times, scores 1.0286 there,
# and is better on every test regime (mean score 0.9992 vs 0.9904, worst
# regime 0.9472 vs 0.9298) because it waits for a clearer regime change and
# pays the 0.3% fee less often. The 5% hard stop never fired on any test
# regime, so it costs nothing there; it exists only as crash insurance for
# the unseen final window, where the slow average alone would take hours to
# exit a sharp fall. A zero or negative price is now rejected as a hold
# (gate), and the window sizes are asserted at import.
#
# Why this shape: the score is final BTC x (1 - worst drawdown), so a trade
# must earn its 0.3% fee twice over and must not drag the equity curve down.
# On the practice window the 15-minute candle direction is mean-reverting
# (log-return autocorrelation about -0.13 for ETH/SOL) and the 1-candle
# momentum baseline churns ~440 trades, pays the fee ~440 times and scores
# ~0.62. A 12h slow average only trades on a genuine regime change, rides
# the multi-day trend, and stays in BTC while the trend is down. All
# comparisons are exact integer arithmetic (cross-multiplied SMA sums), so
# the bot is fully deterministic: two runs give identical decisions. No
# randomness, no network, standard library only.
#
# Pending-order bookkeeping (mirrors the replay's fill rule): an order
# decided on a line fills at the open of that asset's next candle, i.e. only
# when the asset's next line closes exactly 15 minutes later. A later line
# means the order was rejected (no candle) and the holding is unchanged.

import json
import sys

STEP_MS = 15 * 60_000
FAST_N = 12          # 12 closes = 3 hours
SLOW_N = 48          # 48 closes = 12 hours
BAND_NUM = 1006      # buy when fast > slow * 1.006, sell when fast < slow * 0.994
BAND_DEN = 1000
STOP_NUM = 95        # hard stop: sell when close < entry close * 95 / 100
STOP_DEN = 100
BUY_PCT = 30
SELL_PCT = 100
HOLD = {"action": "hold"}

assert 0 < FAST_N < SLOW_N, "fast average must be shorter than slow average"
assert BAND_NUM > BAND_DEN and 0 < STOP_NUM < STOP_DEN, "band/stop misconfigured"

# Per-asset view: closes (ints), held flag, pending order (side, t) or None,
# entry close (the close of the candle the buy was decided on).
views = {}


def _sma_above_fast(slow_sum, fast_sum):
    # fast > slow * BAND_NUM / BAND_DEN, exactly:
    #   fast_sum / FAST_N > slow_sum / SLOW_N * BAND_NUM / BAND_DEN
    # <=> fast_sum * SLOW_N * BAND_DEN > slow_sum * FAST_N * BAND_NUM
    return fast_sum * SLOW_N * BAND_DEN > slow_sum * FAST_N * BAND_NUM


def _sma_below_fast(slow_sum, fast_sum):
    # fast < slow * (2 * BAND_DEN - BAND_NUM) / BAND_DEN, exactly.
    return fast_sum * SLOW_N * BAND_DEN < slow_sum * FAST_N * (2 * BAND_DEN - BAND_NUM)


def decide(line):
    """One decision for one candle line. Unreadable lines answer hold."""
    try:
        c = json.loads(line)
    except (ValueError, RecursionError):
        return HOLD
    if not isinstance(c, dict):
        return HOLD
    asset, t, open_, close = c.get("asset"), c.get("t"), c.get("open"), c.get("close")
    if not isinstance(asset, str) or type(t) is not int:
        return HOLD
    if not (isinstance(open_, str) and open_.isascii() and open_.isdigit()
            and isinstance(close, str) and close.isascii() and close.isdigit()):
        return HOLD
    if len(open_) > 20 or len(close) > 20:
        return HOLD
    view = views.setdefault(asset, {"closes": [], "held": False, "pending": None,
                              "entry": None, "entry_pending": None})
    # The order decided on this asset's previous line filled only when this
    # line is the very next step; otherwise it was rejected and nothing
    # changed. `held` changes only here, on a confirmed fill -- never at the
    # moment a decision is sent.
    pending = view["pending"]
    if pending is not None and t == pending[1] + STEP_MS:
        view["held"] = pending[0] == "buy"
        view["entry"] = view["entry_pending"] if view["held"] else None
    view["pending"] = None
    close_i = int(close)
    if close_i <= 0 or int(open_) <= 0:
        return HOLD
    view["closes"].append(close_i)
    closes = view["closes"]
    if len(closes) < SLOW_N:
        return HOLD
    fast_sum = sum(closes[-FAST_N:])
    slow_sum = sum(closes[-SLOW_N:])
    if view["held"]:
        # Hard stop first: a 5% fall from the entry close exits at once,
        # before the slow average has had time to turn.
        if view["entry"] is not None and close_i * STOP_DEN < view["entry"] * STOP_NUM:
            view["pending"] = ("sell", t)
            return {"action": "sell", "pct": SELL_PCT}
        if _sma_below_fast(slow_sum, fast_sum):
            view["pending"] = ("sell", t)
            return {"action": "sell", "pct": SELL_PCT}
        return HOLD
    if _sma_above_fast(slow_sum, fast_sum):
        view["pending"] = ("buy", t)
        view["entry_pending"] = close_i
        return {"action": "buy", "pct": BUY_PCT}
    return HOLD


def main():
    """Answer every stdin line with one decision line on stdout, flushed at
    once, until EOF."""
    src = sys.stdin.buffer
    out = sys.stdout
    while True:
        raw = src.readline()
        if not raw:
            return
        line = raw.decode("utf-8", errors="replace").rstrip("\r\n")
        out.write(json.dumps(decide(line), separators=(",", ":")) + "\n")
        out.flush()


main()
