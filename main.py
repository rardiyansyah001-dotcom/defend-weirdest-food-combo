#!/usr/bin/env python3
"""Defend a weird food combo in one line.

Writes a single defended line to /output/entry.txt: peanut butter,
pickles and honey on toast, argued on flavour and texture contrast.
"""

import os

ENTRY = (
    "Peanut butter, pickles and honey on toast: the sour crunch cuts "
    "the cream, the honey sweet-talks the brine, and one bite turns "
    "the dare into a habit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
