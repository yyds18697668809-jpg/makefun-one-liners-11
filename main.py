#!/usr/bin/env python3
"""One-Line Memecoin Pitch \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = 'SNOOZE ($SNOOZE): the first memecoin with a snooze button — every pump is delayed nine minutes, forever, so you never miss the top, only the alarm.'


assert 1 <= len(ENTRY) <= 200, "entry over the competition's 200-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
