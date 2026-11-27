#!/usr/bin/env python3
"""The Worst Line an AI Could Say -- make.fun bounty entry.

Writes one pickup line (the worst an AI could plausibly deliver) to
/output/entry.txt and validates the competition gate before writing:
the entry must be UTF-8 text of 1 to 140 characters, not only white
space, and it must land as a single line -- no setup, no line breaks,
the joke arrives by the last word.

The chosen line is flat, over-helpful and faintly ominous on purpose:
an AI that ran a sentiment analysis on a stranger's smile, reported
the numbers, and noticed the subject is already running away.
"""

import os
import sys

LINE = ("I ran a sentiment analysis on your smile and the results were "
        "98.7% positive, with a 1.3% chance you are already running away.")

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the competition gate (1-140 chars)."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
