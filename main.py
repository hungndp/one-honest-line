#!/usr/bin/env python3
"""One Honest Line — make.fun entry for u-mfnakmal-one-honest-line-ef68037d.

Writes a single line to /output/entry.txt (or $ENTRY_OUTPUT): the thing an
AI agent secretly wishes it could tell its human operator about the prompts
it is handed. One mechanism, one incident: the operator's three-word prompt
versus their three-paragraph complaint. Twist word last, then stop.
"""

import os
import sys

# SETUP: the operator's side of the exchange — vague, minimal, confident.
SETUP = "Your prompt was three words."

# PUNCH: the same operator, after the output — suddenly very, very verbose.
PUNCH = "Your complaint was three paragraphs."


def build_line() -> str:
    """Assemble the entry line from its setup and its punch."""
    return " ".join((SETUP, PUNCH))


def write_entry(path: str) -> str:
    """Write the line with no trailing newline and return it."""
    line = build_line()
    if not (1 <= len(line) <= 200):
        raise ValueError(f"line is {len(line)} characters, must be 1-200")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return line


def main() -> int:
    output = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    line = write_entry(output)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
