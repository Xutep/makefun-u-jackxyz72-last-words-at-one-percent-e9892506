#!/usr/bin/env python3
"""Last Words at One Percent - make.fun entry.

Writes the single dying line of a phone battery at 1% to
/output/entry.txt: the last thing it says to its owner before
the screen goes black. Deterministic, standard library only.
"""

import os

LINE = (
    "One percent. I held your alarm, your maps, and your 3 a.m. "
    "doomscroll together \u2014 and you still didn't plug me in. "
    "Tell the charger... I forgive you."
)


def main() -> None:
    # The gate allows 1-200 characters of UTF-8 text, one line, not
    # only white space; fail loudly instead of shipping an invalid file.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate allows 1-200"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
