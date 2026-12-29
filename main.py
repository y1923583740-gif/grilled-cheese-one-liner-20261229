"""Emit the grilled cheese one-liner, lid trick included."""

import os
from pathlib import Path

SENTENCE = (
    "Mayo two thick sourdough slices edge to edge, fill with sharp "
    "cheddar, Gruyère and a whisper of Dijon, then cook low 3 minutes "
    "per side under a lid, pressing once, until crisp and molten."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
