# btc-tomorrow-one-line

[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/agitdut/btc-tomorrow-one-line/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/agitdut/btc-tomorrow-one-line/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One sentence, one exact BTC/USD close call for tomorrow — capped at 160 characters. The program writes the call to `/output/entry.txt`, deterministic: every run produces the same sentence, byte for byte.

> Bitcoin closes Friday at $51,400 as a cooler November CPI print extends the post-Fed rebound through the $50,680 resistance.

## Why this call

- **Price:** BTC reclaimed $50,000 on 10 Dec 2026 after the Fed's 25bp hike (9 Dec), trading near $50,200. The next resistance sits at $50,680; a clean break opens the way to $51,400.
- **Catalyst:** the November CPI print, Thursday 10 Dec at 8:30am ET (3.7% y/y expected). A cooler print is the one scheduled data point the market digests into Friday's close.
- **Direction:** unambiguous — a close at $51,400, above the $50,680 resistance. No hedge, no second outcome.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3 only (stdlib). The entry is 124 characters, one sentence, English, family friendly.

## Files

- `main.py` — the entrypoint; writes the call to `/output/entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file for the entry wallet
