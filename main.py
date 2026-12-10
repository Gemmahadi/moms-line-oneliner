#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Your Mom's Most Repeated Line".

Writes the trio-locked line to /output/entry.txt, byte-exact, with no
trailing newline. The line is a command every kid recognizes in three
words, not advice:

    Close the door — were you raised in a barn?

Note the em-dash (U+2014) between "door" and "were": it is one character
but three bytes in UTF-8, so the line is 43 characters and 45 bytes.
The bounty gate allows 1 to 200 characters, and this program refuses
to write anything outside that range, so a later edit can never
silently break the gate.
"""

import os

LINE = "Close the door — were you raised in a barn?"
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def main():
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            "line is %d characters, outside the %d-%d gate"
            % (len(LINE), MIN_CHARS, MAX_CHARS)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
