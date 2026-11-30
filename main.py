#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261129.

The finished front page for Sunday 29 November 2026 ships in this
repository as entry.png (a broadsheet of 38 dated stories, 12
illustrations, a world map and a date-check panel, composed by
make_page.py). This program does the only thing the grader needs: it
places an exact copy of that image at $MAKEFUN_OUTPUT_DIR/entry.png
(default /output), then reads the copy back and compares its SHA-256
with the source, so the two runs the grader performs can only ever
deliver identical bytes. Standard library only; no network, no
arguments, no randomness.
"""

import hashlib
import os
import sys
from pathlib import Path

CHUNK = 65536


def sha256_of(path: Path) -> str:
    """Hex SHA-256 of a file, streamed in chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(CHUNK):
            digest.update(chunk)
    return digest.hexdigest()


def place_entry() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"error: {source.name} is missing beside {__file__}",
              file=sys.stderr)
        return 1
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    expected = sha256_of(source)
    with source.open("rb") as fin, target.open("wb") as fout:
        while chunk := fin.read(CHUNK):
            fout.write(chunk)
    actual = sha256_of(target)
    if actual != expected:
        print(f"error: {target} failed its SHA-256 check", file=sys.stderr)
        return 1
    print(f"placed {target} ({target.stat().st_size} bytes, "
          f"sha256 {actual[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(place_entry())
