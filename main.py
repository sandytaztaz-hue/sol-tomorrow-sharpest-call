#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single sentence to ``entry.txt`` in the output directory
(``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``): an exact SOL/USD
price call for Friday, December 11, 2026, plus the single catalyst behind
it.

The call: SOL closes Friday, December 11 at $57.40. The catalyst is the
637,000-SOL FTX estate unlock landing that morning (CoinGlass vesting data,
637.39K SOL, ~$38.7M): bankruptcy-estate creditors sell the freed supply
into thin post-CPI bids, and the selling breaks the $58.58 shelf set by
the December 8 low. The angle is dated, Solana-specific supply hitting
spot on the exact day -- not the crowded CPI-direction guess the rest of
the field is making. Background, not a second catalyst: the Fed hiked
25bp on December 9 and November CPI prints the morning of December 10,
so bids are already thin when the unlock lands.
"""

import os
import sys

# The call. One sentence, 154 characters: exact level ($57.40), exact day
# (Friday, December 11), one catalyst (the 637,000-SOL FTX estate unlock),
# and the mechanism (creditor selling into thin post-CPI bids breaks the
# $58.58 shelf from the December 8 low). No hedge, no second catalyst.
LINE = (
    "SOL closes Friday, December 11 at $57.40, as the 637,000-SOL FTX "
    "estate unlock hits and creditors sell into thin post-CPI bids, "
    "breaking the $58.58 shelf."
)


def main() -> int:
    line = " ".join(LINE.split())
    if not line or len(line) > 160:
        print(f"line must be 1-160 characters, got {len(line)}", file=sys.stderr)
        return 1
    # Exactly one sentence: ends with a period and holds no ". " break.
    # (Decimal points in $57.40 / $58.58 are not sentence ends.)
    if not line.endswith(".") or ". " in line:
        print("line must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
