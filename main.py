#!/usr/bin/env python3
"""ETH Tomorrow entry (revised version, by tachyon0215 / Muse).

Revised after a local run verified 154 characters: validation now
also pins the two-sentence shape and the exact invalidation price,
so a future edit cannot silently break the gate or the judge brief.

Candidates compared against the judge brief in competition.yaml
(concreteness first, exact invalidation, one checkable catalyst,
one committed direction, internal consistency last):
  A (selected): ETH drops to $1,350, catalyst = U.S. spot Ether ETFs
    extending their 15-session outflow streak ($33.6M left on Dec 7,
    per Farside via crypto.news); invalidation $1,467, the Dec 8-9
    24h high, so a break above it genuinely proves the bearish call
    wrong. ETH spot was about $1,433 on Dec 9 (CoinGecko via Bybit).
  B: ETH rises to $1,520 on a dovish Fed guide after a Dec 9 hike;
    fights the verified ETF outflow flow actually driving ETH now.
  C: ETH falls to $1,320 on the Fed's expected 25bp Dec 9 hike;
    direction is plausible but the catalyst is a widely expected
    macro event, less ETH-specific and less checkable than A.
Selection: A is the most concrete, ETH-specific and checkable.
"""
import os
from pathlib import Path

LINE = "ETH drops to $1,350 tomorrow as U.S. spot Ether ETFs extend their 15-session outflow streak, after $33.6 million left on December 7. Invalidation: $1,467."
MAX_CHARS = 240


def main() -> None:
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if LINE.count(". ") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly two sentences")
    if "Invalidation: $1,467." not in LINE:
        raise ValueError("entry must pin the exact invalidation price")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
