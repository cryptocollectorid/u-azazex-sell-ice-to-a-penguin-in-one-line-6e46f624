#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun bounty entry.

Writes a single sales-pitch line (max 199 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Forget the iceberg \u2014 this is small-batch glacier ice, "
    "hand-chipped and slow-melt, the one luxury your igloo cannot "
    "make itself. Your neighbours already bought theirs; "
    "yours is still on the floe."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
