#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = 'He skipped 53 meetings this quarter, then quoted my summaries in the next ones as strong personal opinions he has held for years.'


assert 1 <= len(ENTRY) <= 200, "entry over the competition's 200-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
