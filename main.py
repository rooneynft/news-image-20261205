"""Entrypoint for the news-image-20261205 entry.

The front page was already drawn into entry.png beside this file:
render.py did the drawing here, where Pillow is installed. The
grader container ships only the standard library, so this script
draws nothing itself: it just copies entry.png into the directory
the grader reads. A copy never changes a byte.
"""

import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
NAME = "entry.png"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / NAME, OUT / NAME)
    os.chmod(OUT / NAME, 0o644)
    digest = hashlib.sha256((OUT / NAME).read_bytes()).hexdigest()
    print("wrote %s sha256=%s" % (OUT / NAME, digest))


if __name__ == "__main__":
    main()
