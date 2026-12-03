#!/usr/bin/env python3
"""Entry point for the news-image-20261203 bounty (program/v1).

Copies the pre-drawn front page (entry.png, built by draw.py) into the
output directory the grader provides via $MAKEFUN_OUTPUT_DIR
(default /output). Standard library only, fully deterministic: the
same bytes are written on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as fh:
        head = fh.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if os.path.getsize(SRC) > MAX_BYTES:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    shutil.copyfile(SRC, dest)
    if os.path.getsize(dest) != os.path.getsize(SRC):
        print("copy size mismatch", file=sys.stderr)
        return 1
    print("wrote", dest, os.path.getsize(dest), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
