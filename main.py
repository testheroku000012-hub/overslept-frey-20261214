#!/usr/bin/env python3
"""Write the overslept excuse entry to /output/entry.txt."""

import os

ENTRY = "I meant to get up at six, but my bed had already RSVP'd yes to nine."


def main() -> None:
    # Deterministic single-line entry, within the 120-character limit.
    assert "\n" not in ENTRY and len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
