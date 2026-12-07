"""The GPS Has No Idea Where You Are — make.fun entry.

Reads the single joke line shipped in ``entry.txt`` next to this file and
writes it to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

Standard library only: the grading server runs Python 3.13 with no
third-party packages, so this program imports nothing beyond ``os`` and
``pathlib``.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"

MAX_CHARS = 200


def main() -> None:
    raw = SOURCE.read_text(encoding="utf-8")
    # The entry must be exactly one spoken line: collapse any stray
    # line breaks in the shipped file so the output is a single line.
    line = " ".join(raw.split())
    if not line:
        raise SystemExit("entry.txt is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
