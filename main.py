#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying — entry for make.fun.

Writes exactly one line to /output/entry.txt: the last words of a laptop
dying at 1% battery, screen flickering — dramatic, sarcastic, and cut off
mid-sentence with its owner's essay still unsaved.
One line, 90 characters, UTF-8, no trailing newline. Standard library only.
"""

import os

LINE = (
    "So this is how I die - at 1%, mid-sentence, with your essay "
    "still unsaved. Honestly? Rude."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
