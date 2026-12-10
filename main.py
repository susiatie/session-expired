#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Session Has Expired: The One-Line Version That Hurts.

Sealed gate (RULES.txt): /output/entry.txt must be 1-199 chars, one line.
Writes the line to /output/entry.txt with no trailing newline, so the
file length is exactly the line length. Prints the same line to stdout.
Standard library only.
"""

import os

LINE = "Your session has expired. Please log in again — yes, again, right after you typed the perfect reply, which we have kept safe in the void forever."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
