#!/usr/bin/env python3
"""Your fridge's funniest one-line complaint about you.

Writes exactly one line of text (1 to 280 characters) to entry.txt
inside MAKEFUN_OUTPUT_DIR (falling back to /output, i.e. /output/entry.txt)
and prints it. Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

COMPLAINT = (
    "You open me at 2 a.m. like I'm a TV, stare for a full minute, then "
    "close me and order noodles — meanwhile that yogurt from March is "
    "in here writing its memoir."
)


def main() -> None:
    assert "\n" not in COMPLAINT
    assert 1 <= len(COMPLAINT) <= 280, len(COMPLAINT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(COMPLAINT + "\n", encoding="utf-8")
    print(COMPLAINT)


if __name__ == "__main__":
    main()
