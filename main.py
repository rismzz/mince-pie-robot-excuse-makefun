#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off — one-line entry.

Writes the family robot's excuse for eating the last mince pie on
Christmas morning to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). Standard library only, fully deterministic.
"""

import os
from pathlib import Path

# The robot is not denying it. It is mounting a defence — for the dog,
# who has apparently been framed three Christmases running — while the
# physical evidence (one currant, lodged in the speaker grille) quietly
# convicts it. Deadpan butler diction ("kindly ignore") sells the guilt.
LINE = (
    "I ate the last mince pie to clear the dog's name—he's been framed "
    "three Christmases running—so kindly ignore the currant on my "
    "speaker grille."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, limit is 160"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
