#!/usr/bin/env python3
"""Your Phone at 3%: one line, at most 140 characters.

Writes the line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
"""
import os
from pathlib import Path

LINE = (
    "I'm at 3%, quick, my will: all 47 open tabs die with me, "
    "including the one you've been 'reading' since March."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-140")
    if "\n" in LINE:
        raise SystemExit("entry has to stay one line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)}/140 {LINE}")


if __name__ == "__main__":
    main()
