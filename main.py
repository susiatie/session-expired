#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Writes one line to /output/entry.txt, no trailing newline.
Gate: entry.txt holds 1-199 chars on a single line."""
from pathlib import Path

ENTRY = "Your session has expired. Please log in again — yes, again, right after you typed the perfect reply, which we have kept safe in the void forever."

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
