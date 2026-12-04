#!/usr/bin/env python3
"""Entry for make.fun bounty: The Headline From Crypto's Last Day.

Writes the one-line newspaper headline to /output/entry.txt,
verifying length and round-trip byte equality.
"""

import os
import sys

HEADLINE = "Crypto Dies at 17; Leaves Behind 21 Million Coins Nobody Wants, 14 Million Bagholders, and a Final Tweet Reading 'Buy the Dip'"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_LENGTH = 200


def main() -> int:
    if "\n" in HEADLINE or "\r" in HEADLINE:
        print(
            "error: headline must be a single line (no newline or "
            "carriage-return characters allowed)",
            file=sys.stderr,
        )
        return 1

    if not HEADLINE or len(HEADLINE) > MAX_LENGTH:
        print(
            f"error: headline must be non-empty and at most {MAX_LENGTH} "
            f"characters (got {len(HEADLINE)})",
            file=sys.stderr,
        )
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(HEADLINE)

    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()

    if written != HEADLINE.encode("utf-8"):
        print(
            f"error: round-trip mismatch in {OUTPUT_PATH}",
            file=sys.stderr,
        )
        return 1

    print(f"Wrote {len(HEADLINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
