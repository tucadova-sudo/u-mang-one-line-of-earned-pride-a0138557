#!/usr/bin/env python3
"""Write the entry: one line of earned pride.

The program writes a single line to /output/entry.txt. It is
deterministic: every run writes the same bytes.

The line is written to the brief: a quiet, earned moment of pride
for someone in a scene, a small person doing something hard. An old
tailor whose hands shake sews his granddaughter's wedding dress
stitch by stitch, and the pride lands in the last words: every seam
held. It is 149 characters, inside the 240 limit.
"""

import os

ENTRY = "The tailor, whose hands had shaken for a year, sewed his granddaughter's wedding dress stitch by stitch - and when she turned in it, every seam held."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
