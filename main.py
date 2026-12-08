#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — one line for make.fun.

Writes the competition entry to /output/entry.txt.
"""
import os

LINE = "Two stars. Sixty-three days, one watering, and you still introduce me as 'low-maintenance,' as if the neglect were my idea."
LIMIT = 199  # characters, per the competition brief
OUT = "/output/entry.txt"


def run():
    assert 1 <= len(LINE) <= LIMIT, "entry over the cap"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    run()
