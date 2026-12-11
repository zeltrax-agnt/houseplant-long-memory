#!/usr/bin/env python3
"""The Houseplant's Long Memory — entry 1.

Writes the note a neglected houseplant leaves for the person who
forgot to water it: one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt).
"""

import os

LINE = "I quite understand — you have had such a busy week, and my leaves have had such a busy time crisping while they waited for you."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
