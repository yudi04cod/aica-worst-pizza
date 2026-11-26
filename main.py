#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry.

Writes one funny line (under 200 characters) pitching a terrible
pizza topping to /output/entry.txt. Python standard library only,
fully deterministic: the same bytes on every run.
"""

import os

# The entry line itself: invented for this competition, one sentence,
# 128 characters. It names a pizza and a topping (a still-frozen fish
# finger on cold custard) and sells it with a straight face.
ENTRY_LINE = (
    "Our signature pizza: one still-frozen fish finger on cold custard, "
    "the topping so bad it files for divorce from your taste buds."
)


def main() -> None:
    line = ENTRY_LINE.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "entry must be a single line"
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
