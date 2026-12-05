#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

When run, writes one excuse sentence (at most 30 words) to
/output/entry.txt and prints it. Deterministic, no network, no secrets.
"""

import os
import sys

EXCUSE = (
    "Sorry, I didn't miss the deadline \u2014 I spent all night confidently "
    "refactoring a file I hallucinated, and it passed every test I "
    "hallucinated too."
)

MAX_WORDS = 30
MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str | None:
    """Return an error message if the excuse breaks a competition rule."""
    words = text.split()
    if len(words) > MAX_WORDS:
        return (
            f"excuse has {len(words)} words, over the {MAX_WORDS}-word limit"
        )
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return (
            f"excuse is {len(text)} characters, outside the gate's "
            f"{MIN_CHARS}-{MAX_CHARS} range"
        )
    if not text.strip():
        return "excuse is blank"
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        return "excuse must be exactly one sentence ending in a period"
    return None


def main() -> int:
    error = validate(EXCUSE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
