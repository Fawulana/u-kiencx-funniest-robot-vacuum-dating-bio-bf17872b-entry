#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes a single one-line dating-app bio, as the robot vacuum itself
would post it, to /output/entry.txt.

The bio is a fixed, hand-written line: deterministic, offline, and
stdlib-only. No randomness, no network, no input files.
"""

import os

BIO = (
    "I eat crumbs for a living. Looking for someone who won't leave "
    "socks on the floor \u2014 I ate the last one, and it tasted like "
    "commitment issues."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-160 UTF-8 characters.
    assert 1 <= len(BIO) <= 160, f"bio is {len(BIO)} chars, outside 1-160"
    assert BIO.strip(), "bio must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
