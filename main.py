#!/usr/bin/env python3
"""One sentence that makes a stranger smile \u2014 a one-line entry for make.fun.

Writes the entry's line to /output/entry.txt.
"""
import os

ENTRY = "You look like the person a bad day apologizes to, so if nobody has told you yet: you're doing better than you think."


assert 1 <= len(ENTRY) <= 280, "entry over the competition's 280-character cap"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
