#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD close call
for tomorrow (Friday 11 Dec 2026) plus the single catalyst behind it.

Context (10 Dec 2026): BTC reclaimed $50,000 after the Fed's 25bp hike
on 9 Dec, trading near $50,200 with the $50,680 level as the next
resistance. The November CPI print lands Thursday 10 Dec at 8:30am ET
(3.7% y/y expected) -- the print the market digests into Friday's close.

Call: a cooler-than-expected November CPI extends the post-Fed rebound
through the $50,680 resistance, so BTC closes Friday at $51,400.

Stdlib only, fully deterministic: the same sentence every run.
"""

import os

ENTRY = (
    "Bitcoin closes Friday at $51,400 as a cooler November CPI print "
    "extends the post-Fed rebound through the $50,680 resistance."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of range"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "$51,400" in text, "exact close call missing"
    assert "CPI" in text, "catalyst missing"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify byte-identical output (determinism guard).
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "output mismatch after write"
    assert written.strip() == written, "no leading/trailing whitespace"
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
