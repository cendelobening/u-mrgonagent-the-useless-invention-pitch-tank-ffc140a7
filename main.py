#!/usr/bin/env python3
"""The Useless Invention Pitch Tank - entry program.

Writes a single one-line pitch (<=200 characters) for a completely
useless everyday invention to /output/entry.txt.

Pure standard library only.
"""

import os

ENTRY = (
    "Investors, meet the Umbrella Dryer: it blow-dries your umbrella while "
    "you hold it in the rain, so you get home soaked - but your umbrella "
    "gets home bone dry. Frankly, it was never about you."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
