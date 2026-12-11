#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single original one-line excuse for being late to
/output/entry.txt. Python 3 standard library only, no network access,
fully deterministic: every run writes the exact same bytes.
"""

import os

ENTRY = "I got stuck behind a funeral procession for a stranger, and overtaking the dead felt rude."

OUTPUT_PATH = "/output/entry.txt"

MAX_LEN = 200


def validate_entry(entry: str) -> None:
    """One line, 1-200 chars, no stray whitespace, ends on a full stop."""
    if not (1 <= len(entry) <= MAX_LEN):
        raise ValueError("entry must be 1-200 characters")
    if entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be a single non-blank line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
