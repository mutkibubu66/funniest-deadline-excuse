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


def main() -> None:
    # Gate: the entry must be 1-120 characters of non-whitespace text.
    # The excuse is 116 characters, comfortably inside the limit.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
