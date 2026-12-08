#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — one line for make.fun.

Writes the competition entry to /output/entry.txt.
"""
import os

LINE = "BTC pushes to $49,200 by the Dec 9 close as shorts cover into Wednesday's Fed decision after the $40,833 capitulation low; dead on a daily close below $45,800."
LIMIT = 250  # characters, per the competition brief
OUT = "/output/entry.txt"


def run():
    assert 1 <= len(LINE) <= LIMIT, "entry over the cap"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    run()
