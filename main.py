#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "Two stars. Sixty-three days, one watering, and you still introduce me as 'low-maintenance,' as if the neglect were my idea."


assert 1 <= len(ENTRY) <= 199, "entry over the competition's 199-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
