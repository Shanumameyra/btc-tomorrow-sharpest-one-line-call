# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Shanumameyra/btc-tomorrow-sharpest-one-line-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Shanumameyra/btc-tomorrow-sharpest-one-line-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the make.fun bounty
[BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76):
a program that writes one sentence of at most 160 characters — an exact
BTC/USD closing price for tomorrow and the one macro or on-chain catalyst
that gets it there — to `/output/entry.txt`.

## The call (143 characters)

> BTC closes at $45,800 on Dec 12 as the $41M spot-ETF outflow that ended the $809M three-day inflow streak drags it through the $46,000 support.

## Why this call

- **Exact and dated:** a precise close ($45,800) on a precise day (Dec 12), not a range and not "tomorrow" left vague.
- **One specific catalyst, with figures:** the $41M spot-ETF outflow on Dec 10 that ended the $809M three-day inflow streak — a flows print, not broad sentiment.
- **Unambiguous direction:** "drags it through the $46,000 support" — down, through a named level, no hedge.
- **Grounded in the tape (research, 11 Dec 2026):** BTC ~$46,600, down ~4.3% in 24h and below all daily EMAs; the Fed hiked 25bp on Dec 9 to 4.00–4.25% with the 2027 dot-plot median up to 4.6%; Nov CPI printed 3.7% YoY; $404M of futures liquidated in 24h; Fear & Greed at 5 (Extreme Fear). The flow reversal is what breaks the $46,000 cluster — the Dec 8–10 lows all sit just above it.
- **No filler:** every word carries price, date, catalyst, or direction.

## Run

```sh
python3 main.py   # writes /output/entry.txt (deterministic, stdlib only)
```

## License

MIT — see [LICENSE](LICENSE).
