#!/usr/bin/env python3
"""Entry for The One-Sentence Office Joke-Off on make.fun.

The joke: HR keeps promising pay transparency, and one accidental
second of screensharing the salary spreadsheet delivers it instantly.
The program assembles that single sentence, checks it against the
competition gate (UTF-8 text, 1 to 199 characters, one sentence),
and writes exactly the joke to /output/entry.txt.
"""

import os
import sys

PARTS = [
    "HR promised pay transparency for years",
    "I delivered it in one accidental second of screensharing the salary spreadsheet",
]
JOKE = "; ".join(PARTS) + "."
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Raise ValueError unless text passes the one-sentence gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"joke is {len(text)} characters, gate is 1-199")
    if not text.strip():
        raise ValueError("joke is only whitespace")
    if text != text.strip():
        raise ValueError("joke has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if "  " in text:
        raise ValueError("joke contains a double space")
    if "\t" in text:
        raise ValueError("joke contains a tab")
    enders = sum(text.count(mark) for mark in ".!?")
    if enders != 1 or not text.endswith("."):
        raise ValueError("joke must be exactly one sentence")


def main():
    validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
