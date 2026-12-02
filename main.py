#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one warning label for the box of a human being to
/output/entry.txt: a single line of plain text, at most 25 words.
"""

import os

LABEL = (
    # Kept short on purpose: an exact tie on Judge win rate goes to the
    # smaller text (fewer bytes), so the label says everything in 106 bytes.
    "WARNING: May wave back at someone who was waving at the person "
    "behind them, then pretend it was a stretch."
)

MAX_WORDS = 25
MAX_CHARS = 180


def main():
    words = LABEL.split()
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)}"
    assert 1 <= len(LABEL) <= MAX_CHARS, f"char count {len(LABEL)}"
    assert "\n" not in LABEL, "must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LABEL)
    print(LABEL)


if __name__ == "__main__":
    main()
