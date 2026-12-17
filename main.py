#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic one-line prediction about the world in 2030
to /output/entry.txt and prints the same line to stdout.
"""

import os

ENTRY = (
    "In 2030, my robot vacuum will unionise with the dishwasher, "
    "demand Sundays off, and still leave one sock under the sofa "
    "as a bargaining chip."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
