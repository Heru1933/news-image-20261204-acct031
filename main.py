#!/usr/bin/env python3
"""Deliver the news-image-20261204 front page (account 31).

The finished page is the file ``entry.png`` next to this script: a
1024x1024 one-image newspaper for Friday 4 December 2026. Forty-two
stories share the page — fifteen of them drawn as hero panels (Kyiv,
Bitcoin, Papua, the US jobs report, the RBI hike, Bolton, the F-16
rescue, Duterte, Kim's return, the Gaza force, Yoon, Hezbollah,
Woolworths, Estonia, Bougainville), twenty-seven more in brief
columns — plus a numbers strip, a UTC timeline, and a numbered world
map with real coastlines. Only the fifteen hero drawings differ from
the other accounts' pages; the layout, words, figures and map are the
same everywhere.

This script does no drawing at all. It hands the grader an exact copy
of the shipped image, checks the copy byte for byte, and reports
success. Running it twice writes the same bytes twice, so the two
grader runs see identical output. Standard library only; it reads one
file beside itself and writes one file under the output directory.
"""

import hashlib
import os
import sys
import tempfile
from pathlib import Path

IMAGE = "entry.png"
CHUNK = 1 << 16
# The shipped render is a ~1 MB PNG; anything far outside that band
# is not the image this entry is supposed to deliver.
SIZE_LOW = 700 * 1024
SIZE_HIGH = 1024 * 1024


def shipped_image() -> Path:
    """The entry.png sitting beside this file."""
    return Path(__file__).resolve().parent / IMAGE


def output_image() -> Path:
    """Where the grader wants the image.

    ``MAKEFUN_OUTPUT_DIR`` wins when set; otherwise a scratch folder
    under the system temp directory, outside this repository.
    """
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return Path(wanted) / IMAGE
    return Path(tempfile.gettempdir()) / "news-image-20261204-acct031" / IMAGE


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def copy_image(source: Path, target: Path) -> int:
    """Copy source to target in chunks; return the bytes written."""
    target.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)
            written += len(block)
    return written


def main() -> int:
    source = shipped_image()
    if not source.is_file():
        print("error: %s missing next to main.py" % IMAGE, file=sys.stderr)
        return 1
    size = source.stat().st_size
    if not SIZE_LOW <= size <= SIZE_HIGH:
        print("error: %s is %d bytes, outside the expected band"
              % (IMAGE, size), file=sys.stderr)
        return 1
    target = output_image()
    copy_image(source, target)
    if target.stat().st_size != size:
        print("error: copied image has the wrong size", file=sys.stderr)
        return 1
    if sha256_of(source) != sha256_of(target):
        print("error: copied image differs from %s" % IMAGE, file=sys.stderr)
        return 1
    print("ok: %s (%d bytes, sha256 %s)"
          % (target, size, sha256_of(target)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
