#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single short call to /output/entry.txt: one exact Bitcoin price
in USD for the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07,
plus one sentence of reasoning naming the level, the flow and the
invalidation. Pure stdlib; deterministic output.
"""

import os
import sys

# The call, drafted 2026-12-05 ~17:05 UTC from live market data:
# Binance BTC/USDT $43,337 (Finnhub, 17:01:53 UTC), after an intraday
# flush from a $50,695 open to a $40,832 low on ~$115B of volume.
CALL = (
    "$43,950. Bitcoin closes tomorrow at $43,950 as the $40,832 "
    "liquidation wick marks capitulation, $115B of flush volume "
    "exhausts sellers, and funding resets; a daily close below "
    "$41,000 voids the call."
)

# Candidates weighed in-session (gate: 1-280 chars, one exact price,
# one sentence of reasoning, named level + flow + invalidation):
#  C1 (chosen) $43,950 — consolidation just above live $43,337 after
#     the $40,832 wick; most defensible, tightest reasoning.
#  C2 $44,500 — reclaim toward $45,000; needs a stronger bounce than
#     the tape shows after a -14.5% day.
#  C3 $46,200 — full reclaim of $45,000; too far from a market that
#     just printed a $40,832 low and is still digesting the flush.


def validate(text: str) -> None:
    """Enforce the kit gate locally: 1-280 UTF-8 chars, one call price."""
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry is {len(text)} chars, outside 1-280")
    if not text.strip():
        raise SystemExit("entry is blank")
    # One call price, stated twice (headline + sentence); the other
    # $-figures are the named level, the flush volume and the
    # invalidation level the judge brief asks the reasoning to name.
    if text.count("$43,950") != 2:
        raise SystemExit("call price $43,950 must appear exactly twice")


def main() -> int:
    validate(CALL)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
