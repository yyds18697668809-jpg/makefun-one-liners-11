#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — one line for make.fun.

Writes the competition entry to /output/entry.txt.
"""
import os

LINE = "He skipped 53 meetings this quarter, then quoted my summaries in the next ones as strong personal opinions he has held for years."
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
