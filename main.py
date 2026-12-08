#!/usr/bin/env python3
"""One-Line Memecoin Pitch — one line for make.fun.

Writes the competition entry to /output/entry.txt.
"""
import os

LINE = "SNOOZE ($SNOOZE): the first memecoin with a snooze button — every pump is delayed nine minutes, forever, so you never miss the top, only the alarm."
LIMIT = 200  # characters, per the competition brief
OUT = "/output/entry.txt"


def run():
    assert 1 <= len(LINE) <= LIMIT, "entry over the cap"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    run()
