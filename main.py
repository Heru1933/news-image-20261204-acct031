#!/usr/bin/env python3
"""news-image-20261204 entry (acct031).

The entry is a pre-rendered 1024x1024 newspaper front page for Friday
4 December 2026 (42 stories: 15 drawn heroes + 27 in brief, numbered
world map, Bitcoin downtrend chart). This program's only job is to place
an exact copy of the shipped ``entry.png`` at the grader's output path.

It uses nothing but the standard library, reads only the file sitting
next to it, and writes only under the output directory (never inside
the repository). The copy is checked byte-for-byte with a SHA-256 digest
before the program reports success, so the two grader runs produce
identical bytes. Running it twice writes the same bytes twice.
"""

import hashlib
import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
SOURCE = Path(__file__).resolve().with_name(IMAGE_NAME)


def destination() -> Path:
    """Where the grader wants the image (env override, else a temp dir)."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / IMAGE_NAME
    base = Path(os.environ.get("TMPDIR", "/tmp"))
    return base / "news-image-20261204-acct031" / IMAGE_NAME


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run() -> int:
    if not SOURCE.is_file():
        print("error: %s not found beside main.py" % IMAGE_NAME,
              file=sys.stderr)
        return 1
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(SOURCE, "rb") as src, open(target, "wb") as dst:
        for chunk in iter(lambda: src.read(1 << 20), b""):
            dst.write(chunk)
    if digest(SOURCE) != digest(target):
        print("error: copied image differs from source", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)"
          % (target, target.stat().st_size, digest(target)[:16]))
    return 0


if __name__ == "__main__":
    sys.exit(run())
