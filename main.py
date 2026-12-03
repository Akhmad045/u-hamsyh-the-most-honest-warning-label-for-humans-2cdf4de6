#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry (re-entry).

Writes one warning label for the box of a human being to
/output/entry.txt: a single line of plain text, at most 25 words.

Re-entry: the first entry ("Pretend It Was a Stretch") scored 0.6373 in
round 1 (rank 105/1,667). This line keeps the same premise-plus-turn
shape but with a broader, more instantly recognised truth — the
"just quickly check one thing" that swallows three quarters of an
hour — and a more specific, quotable twist: videos of strangers
organising drawers.
"""

import os

LABEL = (
    # Kept short on purpose: an exact tie on Judge win rate goes to the
    # smaller text (fewer bytes), so the label says everything in 125 bytes.
    "WARNING: May say \"let me just quickly check one thing\" and lose "
    "forty-five minutes to videos of strangers organising drawers."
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
