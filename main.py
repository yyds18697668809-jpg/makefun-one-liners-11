#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "BTC pushes to $49,200 by the Dec 9 close as shorts cover into Wednesday's Fed decision after the $40,833 capitulation low; dead on a daily close below $45,800."


assert 1 <= len(ENTRY) <= 250, "entry over the competition's 250-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
