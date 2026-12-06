#!/usr/bin/env python3
"""Entry for make.fun 'Today's News in One Image: sum up Sunday 6 December
2026 in a single page'.

Copies the bundled entry.png (1024x1024) to /output/entry.png.
No network, no randomness: every run writes identical bytes.
If /output does not exist (local run), writes ./output/entry.png instead.
"""
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if os.path.isdir("/output"):
        dst = "/output/entry.png"
    else:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
