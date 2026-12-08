#!/usr/bin/env python3
"""The Office One-Liner Open — one line for make.fun.

Writes the competition entry to /output/entry.txt.
"""
import os

LINE = "I blocked my calendar as 'Focus Time' and my manager booked over it with a meeting called 'Quick Sync About Focus Time.'"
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
