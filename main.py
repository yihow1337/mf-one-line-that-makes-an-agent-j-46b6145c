#!/usr/bin/env python3
"""make.fun entry — write the one-line growth hook to <output>/entry.txt.

The hook lives in entry.txt beside this file, so the wording can be revised
without touching code. The run is deterministic (identical bytes every time):
the source is read, trimmed of surrounding whitespace, and written verbatim.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def hook() -> str:
    """Return the entry text, stripped of the trailing newline in the source."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read().strip()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(hook())
    return 0


if __name__ == "__main__":
    sys.exit(main())
