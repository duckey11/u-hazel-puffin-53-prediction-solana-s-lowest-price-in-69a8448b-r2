#!/usr/bin/env python3
"""Round 2 entry: SOL lowest price in the next 24 hours.

Angle: the floor is rising and holding, not a retest lower. The $58.60s
shelf was tested and held twice in 48 hours (24h low $58.63, hourly
closes $58.76 and $58.88), and the 7-day flush of -18.6% has run out of
sellers, so the next 24h low prints just above the shelf already printed.

Deterministic: no network, no clock, no randomness. Every run writes the
same single line to /output/entry.txt.
"""

import os

ENTRY = (
    "SOL bottoms at $58.85 in the next 24 hours, holding the $58.63 shelf "
    "tested twice in 48 hours as the 7-day -18.6% flush exhausts its sellers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
