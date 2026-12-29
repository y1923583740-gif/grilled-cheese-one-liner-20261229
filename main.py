#!/usr/bin/env python3
"""Entry program for the make.fun bounty
'One-Line Recipe for the Perfect Grilled Cheese Sandwich'
(u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b).

Standard library only: writes the fixed entry line to entry.txt in
the output directory. Every run produces byte-identical output.
"""
import os

LINE = (
    "Mayo two thick sourdough slices edge to edge, fill with sharp "
    "cheddar, Gruyère and a whisper of Dijon, then cook low 3 minutes "
    "per side under a lid, pressing once, until crisp and molten."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_NAME = "entry.txt"


def main():
    # Gate accepts 1..200 characters of UTF-8, one line, no trailing
    # newline. Verify the exact text before writing it out.
    assert 1 <= len(LINE) <= 200, "entry line out of range"
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, OUT_NAME), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
