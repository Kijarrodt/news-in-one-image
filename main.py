#!/usr/bin/env python3
"""Today's News in One Image (v2) — stdlib-only entry.

The newspaper page is pre-rendered as entry.png: a single 1024x1024 PNG
summing up the world news of Sunday 6 December 2026, with one lead story
plus smaller stories, each naming its source and its date (see RESEARCH.md
for the verified facts behind every story).

Why pre-rendered? The grading sandbox runs this program with only the
Python standard library — no Pillow, no network — so the image is baked
into the entry itself and this script only validates it against the
competition gate (at most 1024x1024 pixels, at most 1 MiB) and copies it
to the output directory. Validation is done by hand with struct: the
8-byte PNG signature, then the IHDR chunk's width and height fields.
Anything invalid fails loudly with a non-zero exit instead of writing
a bad file.
"""

import os
import shutil
import struct
import sys

MAX_WIDTH = 1024
MAX_HEIGHT = 1024
MAX_BYTES = 1_048_576  # 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("ERROR: %s" % message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    if not os.path.isfile(source):
        fail("entry.png not found next to main.py: %s" % source)

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % size)

    with open(source, "rb") as f:
        header = f.read(33)

    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        fail("entry.png is not a PNG file (bad signature)")

    # PNG chunk layout: an 8-byte signature, then chunks of
    # 4-byte length | 4-byte type | data | 4-byte CRC. The first chunk
    # must be IHDR, with 13 bytes of data; width and height are the
    # first two big-endian unsigned 32-bit integers of that data.
    length = struct.unpack(">I", header[8:12])[0]
    chunk_type = header[12:16]
    if chunk_type != b"IHDR" or length != 13:
        fail("entry.png has no valid IHDR chunk")

    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        fail("entry.png is %dx%d, over the 1024x1024 cap" % (width, height))
    if width == 0 or height == 0:
        fail("entry.png has a zero dimension")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)

    print("wrote %s (%dx%d) %d bytes" % (dest, width, height, size))


if __name__ == "__main__":
    main()
