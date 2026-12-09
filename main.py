#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes a single-line joke, in the phone's own voice, to /output/entry.txt.
Python 3.13 standard library only, no network.
"""

import os

ENTRY = (
    "I have 14,000 photos of your ceiling. "
    "Either you're an artist or you keep dropping me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
