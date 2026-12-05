#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun bounty entry.

Writes one BTC/USD price call to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR). Deterministic: the same bytes on every run, no input,
no randomness, no network. Standard library only.

The call: BTC retests $42,000 by 20:50 WIB tonight (the bounty deadline,
13:50 UTC, 5 December 2026).

Why this call — the reasoning, grounded in the market as of 5 Dec 2026
~01:10 UTC (BTC ~$44,100, CoinGecko; Binance $44,059):
- The crash kept cascading overnight: BTC broke $46,000 for the first
  time since 2024, printed an intraday low of exactly $42,000 on Binance
  at 23:05 UTC on 4 Dec, and bounced only to ~$45,250 before fading back
  toward $44,100 — the bounce failed, sellers still own the tape.
- The trigger is a security scare, not a macro dip: the NSA, CISA and
  the White House warned on 2 Dec that systems must move urgently to
  post-quantum cryptography, and big tech endorsed the call within
  hours. That fear does not clear in a day.
- Forced selling is doing the work: ~$3.62B of crypto positions
  liquidated in 24h (CoinGlass), $2.08B of it BTC longs; holders
  realised ~$4B of losses on 3 Dec, the largest single-day figure on
  record; US spot BTC ETFs saw record $715.6M outflows on 3 Dec.
- BTC fell below its estimated realised price (~$52,500–$53,000) for
  the first time in nearly three years, and the Crypto Fear & Greed
  index printed 6 — extreme fear. Dip buyers who caught the first
  legs were liquidated; there is no fresh bid underneath.
- So the next leg retests the $42,000 low before tonight's deadline,
  with $40,000 — the level analysts are now naming (Altcoin Sherpa,
  Jesse Olson $39,400) — as the aim if $42,000 gives way. A $40,000
  print is a ~9% further slide from $44,100: steep, but the tape just
  did -17% in 24 hours, so it stays believable.
"""

import os
from pathlib import Path

ENTRY = (
    "BTC retests $42,000 by 20:50 WIB tonight: $46,000 break flushed "
    "$3.6B of longs and record ETF outflows, wiping dip buyers and "
    "aiming the next leg at $40,000."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space. Refuse to write anything that would fail it.
assert 1 <= len(ENTRY.strip()) <= 160, "entry must be 1-160 characters"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back and verify: what the grader scores must be byte-identical
    # to the call above — a silent truncation or encoding slip here
    # would fail the gate (1-160 UTF-8 chars) with no second chance.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt differs from the call"
    assert 1 <= len(written.strip()) <= 160, "entry must be 1-160 characters"


if __name__ == "__main__":
    main()
