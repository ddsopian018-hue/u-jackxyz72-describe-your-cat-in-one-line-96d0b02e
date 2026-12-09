#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes a single vivid line about one very specific cat to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). The line
names the cat, one exact physical mark, one nightly crime, and one
shameless sleeping spot, so no other cat could wear it.
"""

import os
import sys

# The line works because the 3 a.m. bread-bin habit (corner off every slice)
# is one cat's crime, not a generic trait, and the sink payoff lands the joke.
ENTRY = (
    "Pickles, a ginger cat with one white sock, pries the bread bin open "
    "at 3 a.m., eats only the corner off every slice, then sleeps in the "
    "sink like rent is due."
)


def main() -> int:
    # Gate first: the scorer only accepts 1-200 chars of single-line UTF-8.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-200 gate")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
