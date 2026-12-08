# BTC Tomorrow: Sharpest Price Call Wins

[![Competition](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/m1651/makefun-btc-tomorrow-call/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/m1651/makefun-btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small program that writes tomorrow's BTC call — one sharp thesis naming
the expected price move, the single key catalyst, and an exact invalidation
level — to `/output/entry.txt`.

## The call

> From $47,420, BTC breaks $48,413 and runs to $50,000 tomorrow: $3.65B of
> leveraged shorts have already unwound and the Fed's Dec 9 quarter-point
> hike is priced at 95.6%, so the decision removes uncertainty instead of
> adding it. The call is dead on a daily close below $45,000.

Grounded in the live market at build time (2026-12-08 ~00:05 UTC): BTC
~$47,420, up ~8.6% in 24h after a weekend slide to ~$40,900. The bounce
was driven by a $3.65B derivatives open-interest unwind (largest single-day
contraction since October, CryptoQuant Dec 7) and short liquidations, while
the Fed's Dec 9 FOMC decision has a quarter-point hike priced at 95.6%
(CME FedWatch). Resistance sits at $48,413 and $50,000; support at $45,000.

## Run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`).
The program runs in a sandbox with no network, so the call is fixed at
build time from the live data above. Output is 2 sentences, 276
characters — inside the competition's 1–400 character gate.

## Competition

[BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
on [make.fun](https://make.fun).
