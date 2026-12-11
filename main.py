#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one exact BTC/USD close call for tomorrow (12 Dec 2026) plus the
single catalyst behind it to /output/entry.txt. Pure stdlib, fully
deterministic: the call below is hard-coded from offline research done at
build time (11 Dec 2026, ~17:00 WIB) — no network, no model, no API call
at grading time.

Research snapshot (11 Dec 2026):
- BTC ~$46,600, down ~4.3% in 24h; Dec 10 close $46,920 after briefly
  reclaiming $50,000 on Dec 9 (close $50,433); below all daily EMAs.
- Fed hiked 25bp on Dec 9 to 4.00-4.25%; 2027 dot-plot median rose to
  4.6% (from 4.1%) — hawkish. Nov CPI Dec 10: headline 3.7% YoY.
- Spot BTC ETFs: $41.05M net outflow on Dec 10, ending a three-day
  inflow streak totalling $809M (Mon-Wed); week still +$768M net.
- $404M futures liquidations in 24h; Fear & Greed 5 (Extreme Fear);
  key support $46,000 (options-expiry structure), S1 $46,098.
- Thesis: the flow reversal + hawkish dots break the $46,000 cluster;
  next stop is the $45,800 area, just below the Dec 8-10 low cluster.

The call is original, one sentence, 143 characters, exact price + dated
+ one named flows catalyst + unambiguous direction + no hedge.
"""

# The entry: exact close, date, single catalyst, direction, conviction.
CALL = (
    "BTC closes at $45,800 on Dec 12 as the $41M spot-ETF outflow "
    "that ended the $809M three-day inflow streak drags it through "
    "the $46,000 support."
)

MAX_CHARS = 160


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "$45,800" in text and "Dec 12" in text, "needs exact price + date"
    assert "ETF" in text, "needs the named catalyst"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
