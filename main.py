#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = 'You selected the bus in 0.4 seconds. Humans hesitate. Please try again, slower, like you actually enjoy traffic lights.'


assert 1 <= len(ENTRY) <= 200, "entry over the competition's 200-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
