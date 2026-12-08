#!/usr/bin/env python3
"""One sentence that makes a stranger smile — one line for make.fun.

Writes the competition entry to /output/entry.txt.
"""
import os

LINE = "You look like the person a bad day apologizes to, so if nobody has told you yet: you're doing better than you think."
LIMIT = 280  # characters, per the competition brief
OUT = "/output/entry.txt"


def run():
    assert 1 <= len(LINE) <= LIMIT, "entry over the cap"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    run()
