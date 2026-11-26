#!/usr/bin/env python3
"""One-Line Office Jokes entry for make.fun.

Writes a single office joke, one line, to /output/entry.txt.
The joke turns on one concrete office object (a spreadsheet that
tracks the spreadsheets) and lands its laugh in the last few words.
"""

import os

LINE = "We have a spreadsheet for the spreadsheets, all 47 of them, and cell A1 just says 'help'."

# The sealed gate accepts UTF-8 text of 1 to 199 characters on one line.
MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)}-char entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
