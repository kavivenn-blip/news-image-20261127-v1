#!/usr/bin/env python3
"""Entry program for news-image-20261127.

Copies the pre-rendered image (entry.png, held in this repository) to
/output/entry.png. The image was drawn fresh in the build session that
produced this repository (see RESEARCH.md); the program itself only
copies bytes, so every run writes identical output.

Usage (run by the grader with no network):
    python3 main.py
The output directory is taken from $MAKEFUN_OUTPUT_DIR, falling back
to /output, the path the competition rules name.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT = OUT_DIR / "entry.png"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
