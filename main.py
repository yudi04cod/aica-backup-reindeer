#!/usr/bin/env python3
"""Entry for make.fun competition u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce."""
import os
from pathlib import Path

TEXT = "Meet Debit, Santa's backup reindeer: he only flies when the others are overdrawn, and he charges one carrot per chimney."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
