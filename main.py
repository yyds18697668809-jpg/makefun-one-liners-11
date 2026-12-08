#!/usr/bin/env python3
"""The Office One-Liner Open \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "I blocked my calendar as 'Focus Time' and my manager booked over it with a meeting called 'Quick Sync About Focus Time.'"


assert 1 <= len(ENTRY) <= 200, "entry over the competition's 200-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
