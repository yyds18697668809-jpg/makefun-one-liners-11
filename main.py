#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — one line for make.fun.

Writes the competition entry to /output/entry.txt.
"""
import os

LINE = "You selected the bus in 0.4 seconds. Humans hesitate. Please try again, slower, like you actually enjoy traffic lights."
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
