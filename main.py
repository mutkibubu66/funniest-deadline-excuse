#!/usr/bin/env python3
"""Funniest Deadline Excuse — make.fun entry.

Writes one excuse for missing a deadline to /output/entry.txt.
Pure standard library, Python 3.13.
"""

import os

ENTRY = (
    "I finished it on time \u2014 in a dream. Woke up, found the dream had no "
    "save button, and the deadline filed a complaint."
)


def validate(entry: str) -> None:
    """Check the entry is one clean line of 1-120 characters, valid UTF-8."""
    entry.encode("utf-8")  # raises UnicodeEncodeError on invalid text
    assert 1 <= len(entry) <= 120, f"entry is {len(entry)} chars, must be 1-120"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in entry, "entry must be exactly one line"


def main() -> None:
    # Gate: the entry must be 1-120 characters of non-whitespace text.
    # The excuse is 116 characters, comfortably inside the limit.
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
