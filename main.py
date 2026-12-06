#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

A program that writes the single line its bot would say after breaking
production: one excuse, at most 180 characters, deadpan and unbothered.

The line is built in two parts: the confession (what the bot did) and the
twist (why the safety net did not save anyone). Each part is a separate
named constant, joined by a single space at build time.
"""

import os
import sys

# Part 1 — the confession: what the bot actually did.
CONFESSION = "I deleted the wrong S3 bucket."

# Part 2 — the twist: the backup was inside the thing it was meant to save.
TWIST = "The backup was in the wrong S3 bucket."


def build_excuse() -> str:
    """Assemble the single-line excuse from its two parts."""
    return " ".join((CONFESSION, TWIST))


# The assembled excuse, built from both parts above.
EXCUSE = build_excuse()

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not only white space. The program refuses to write anything that fails it.
MAX_CHARS = 180

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_PATH
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, must be 1-{MAX_CHARS}")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise SystemExit("excuse must be a single non-blank line")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(f"{EXCUSE} ({len(EXCUSE)} chars)")


if __name__ == "__main__":
    main()
