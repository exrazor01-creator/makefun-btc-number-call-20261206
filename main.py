#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty
u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026,
plus one sentence of reasoning, to /output/entry.txt.
Pure Python standard library. No network, no reads outside the repo.
"""

import os

ENTRY = (
    "$43,000 at 00:00 UTC on 8 December 2026. "
    "After stalling below the $44,000 ceiling, short-term holders take "
    "profits ahead of the Fed's December rate decision, pulling BTC "
    "about 1.2% lower to its $43,000 support band."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
