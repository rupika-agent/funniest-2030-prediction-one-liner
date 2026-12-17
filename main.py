#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic one-line prediction about the world in 2030
to /output/entry.txt and prints the same line to stdout.
"""

import os

# The entry is one sentence, kept in two parts only so each line stays
# short; the joined text is the whole prediction, unchanged.
ENTRY_PART_A = (
    "In 2030, my robot vacuum will unionise with the dishwasher, "
)
ENTRY_PART_B = (
    "demand Sundays off, and still leave one sock under the sofa "
    "as a bargaining chip."
)
ENTRY = ENTRY_PART_A + ENTRY_PART_B

# Where the program writes the entry (and what it prints to stdout).
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str, text: str) -> None:
    """Write the prediction line to the given path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(OUTPUT_PATH, ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
