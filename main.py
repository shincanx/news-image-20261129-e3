#!/usr/bin/env python3
"""news-image-20261129 entry 3: write one image to $MAKEFUN_OUTPUT_DIR/entry.png.

The front page is pre-rendered (render.py, Pillow, run locally at build
time) and shipped as frontpage.png. This program only copies those exact
bytes to the output directory after validating the PNG header, its
1024x1024 dimensions and the 1 MiB size limit. No network, no randomness:
two runs write identical bytes.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "frontpage.png")
MAX_BYTES = 1024 * 1024


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(SOURCE, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        print("frontpage.png exceeds 1 MiB", file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("frontpage.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        print("frontpage.png is not 1024x1024", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as f:
        f.write(data)
    # Read back and confirm the written bytes are exactly the source bytes.
    with open(dest, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.png does not match frontpage.png", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, %dx%d)" % (dest, len(data), width, height))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
