#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single one-line pitch to /output/entry.txt.

The pitch: the penguin is not standing on a floe, it is standing on a
portfolio. Ice is up 400% this year, so the only sensible move is to
diversify before the ocean does it for you.
"""

import os

LINE = (
    "Ice is up 400% this year. You're not standing on a floe, "
    "you're standing on a portfolio. "
    "Diversify before the ocean does it for you."
)


def main() -> None:
    # The gate reads the file as one line of 1-199 UTF-8 characters:
    # enforce single-line and length here so a bad edit fails loudly
    # locally instead of silently failing the sealed scorer.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line with no newline")
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-199")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if len(LINE.encode("utf-8")) > 199:
        raise ValueError("line is over 199 bytes as UTF-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
