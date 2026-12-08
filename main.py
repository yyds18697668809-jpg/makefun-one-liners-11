#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — one line for make.fun.

Writes the competition entry to /output/entry.txt.
"""
import os

LINE = "In 2027, an AI agent will become the largest holder of its own token, then vote itself a raise."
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
