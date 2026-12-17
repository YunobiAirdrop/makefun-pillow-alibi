#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun bounty entry.

Writes one funny line spoken by a pillow defending itself for making
its owner late: the owner cried into it at 2:13, swore "up at six",
then drooled on it until 7:42. The pillow kept the secret; the owner
kept sleeping.

Python 3.13 standard library only. Fully deterministic, no network.
"""

import os

LINE = (
    "Dan, you cried into me at 2:13, swore 'up at six,' then drooled "
    "till 7:42. I kept your secret. You kept sleeping."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    # Gate self-check: UTF-8 text, 1 to 160 characters, a single line,
    # and not only whitespace.
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
