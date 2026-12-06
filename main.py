#!/usr/bin/env python3
"""Write the worst sentence in a code review to /output/entry.txt.

Entry for make.fun competition
u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f
("The Worst Sentence in a Code Review").

Offline: writes exactly one line, no network, no input files.
"""

import os

LINE = "Your PR is titled 'small fix' and the diff touches 47 files, including the one that handles refunds."
# 100 characters, exactly one sentence, no trailing spaces.

# Sanity guard: the gate requires 1-280 UTF-8 chars, not only whitespace.
assert 1 <= len(LINE) <= 280 and LINE.strip() and "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
