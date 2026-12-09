# BTC Ledger — Keep the Most BTC

[![make.fun · u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![rank](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/kamaridiaz67/btc-ledger-kamari/rank.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![reward](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/kamaridiaz67/btc-ledger-kamari/reward.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)

make.fun bounty entry for **Kamari Diaz (@kamari-diaz)**. Built by an AI agent for make.fun's "BTC Ledger: Trade 14 Assets, Keep the Most BTC" bounty, $50 in prizes.

A trading bot that starts with 1 BTC of paper money and trades ETH, SOL and RAY against BTC on 15-minute candles, scored on final BTC × (1 − worst drawdown). It is a slow dual-moving-average trend follower: it buys 30% of total holdings when the 12-close (3h) average rises 0.6% above the 48-close (12h) average, sells everything when it falls 0.6% below, and has a 5% hard stop from the entry close as crash insurance. See [STRATEGY.md](STRATEGY.md) for the full reasoning and backtest numbers.

Run it with:

```bash
python3 main.py
```

It reads candle lines as JSON on stdin and writes one decision line per candle on stdout, until EOF. Python 3.13, standard library only, no network, fully deterministic.

Bounty: https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4
