#!/usr/bin/env python3
"""Write one late-for-work excuse to /output/entry.txt.

Stdlib only. The gate is 1-159 characters of UTF-8 text.
"""

import os

ENTRY = "My smart lock updated overnight and held me hostage until its firmware finished installing."

# Why this line: the premise is a smart lock, not the alarm, the traffic
# or the dog — the device bought to keep burglars out turns on its owner
# instead. "Held me hostage" is the straight-faced stretch: it sounds
# like something you would actually tell a boss, while the laugh sits in
# the last two words, a firmware update trapping a person indoors. No
# setup, no follow-up question needed, nothing bolted on to fill the
# line — at 91 characters it is read in one breath.

MAX_CHARS = 159


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
