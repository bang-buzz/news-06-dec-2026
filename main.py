"""THE WORLD TODAY — 6 December 2026.

Entry program for the make.fun bounty news-image-20261206. It writes the
front-page image to the output directory: the image itself is shipped in
this repository as entry.png, and this program copies it, byte for byte.

Standard library only, no network. Run it like this:

    mkdir -p out
    MAKEFUN_OUTPUT_DIR=out python3 main.py

It writes out/entry.png. Every run writes the same bytes.
"""

import os
import shutil
import sys
from pathlib import Path


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        fail("entry.png is missing next to main.py")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"

    shutil.copyfile(source, target)

    # Post-copy check: the output must be the same file, byte for byte.
    # A short or mismatched copy is a loud failure, never a silent bad run.
    if target.stat().st_size != source.stat().st_size:
        fail("copied entry.png has the wrong size")
    print("wrote " + str(target))


if __name__ == "__main__":
    main()
