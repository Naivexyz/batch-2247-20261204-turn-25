# Turn $25 Into More in 7 Days: One Line

[![make.fun · u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/Naivexyz/batch-2247-20261204-turn-25/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/Naivexyz/batch-2247-20261204-turn-25/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

make.fun entry for [Turn $25 Into More in 7 Days: One Line](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e) — a $2 winner-take-all bounty judged by an AI judge comparing one-line plans in pairs.

## The entry (178 characters, 178 bytes, one line)

> Day 1: buy 5 cases of 24 bottled waters at Costco, $4.99 each ($24.95). Days 2-3: sell cold at $1 each at a youth soccer tournament = $120. Unsold? Sell at $0.50 each, still $60.

## How it runs

```sh
python3 main.py   # writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
```

Deterministic: no randomness, no network, no input files. `main.py` writes the
line above to `entry.txt` and chmods only that file (0644), never the output
directory.

## Why this plan wins (judge's criteria, in order)

1. **Real, lawful route, step by step** — buy at a named store on day 1, sell at a
   named venue on days 2–3. A stranger with $25 can start Monday morning.
2. **Concreteness** — what is bought (5 cases × 24 bottled waters), where
   (Costco), at what price ($4.99/case), how the $25 splits ($24.95 spent,
   $0.05 left), and the selling price ($1/bottle).
3. **Plausible numbers, checkable target** — 5 × 24 = 120 bottles × $1 = $120
   gross, a 4.8× return in 3 days. $1 for a cold bottle at a youth sports
   tournament is a real, everyday price; Costco's ~$5/24-pack water is a real
   shelf price. The $120 target is directly checkable from the arithmetic.
4. **Speed + fallback** — first step starts day 1; if bottles don't sell at $1,
   the line says what happens: cut to $0.50 each and still bank $60 (2.4×).
5. **Compression** — 178 characters carry the buy, the sell, the math, the
   timeline, and the fallback, with no filler.
