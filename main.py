#!/usr/bin/env python3
"""Entry point for news-image-20261126: validate entry.png and copy it out.

Pure Python standard library only. The image itself is drawn at build
time by render.py (Pillow); this program only checks the shipped file
and writes it to $MAKEFUN_OUTPUT_DIR/entry.png, byte for byte.
"""
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    print("main.py: " + msg, file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(SRC):
        fail("entry.png not found next to main.py")
    data = open(SRC, "rb").read()
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != PNG_MAGIC:
        fail("entry.png does not start with the PNG magic bytes")
    if data[12:16] != b"IHDR":
        fail("entry.png first chunk is not IHDR")
    # IEND chunk: 4-byte length 0, type "IEND", 4-byte CRC of "IEND".
    if data[-12:-8] != b"\x00\x00\x00\x00" or data[-8:-4] != b"IEND":
        fail("entry.png does not end with a whole IEND chunk")
    if struct.unpack(">I", data[-4:])[0] != (zlib.crc32(b"IEND") & 0xFFFFFFFF):
        fail("entry.png IEND chunk has a bad CRC")
    width, height = struct.unpack(">II", data[16:24])
    bit_depth, colour = data[24], data[25]
    if (width, height) != (1024, 1024):
        fail("entry.png is %dx%d, expected 1024x1024" % (width, height))
    if colour != 2 or bit_depth != 8:
        fail("entry.png is not 8-bit RGB (colour type %d, depth %d)"
             % (colour, bit_depth))
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    print("wrote entry.png (%d bytes, 1024x1024 RGB)" % len(data))


if __name__ == "__main__":
    main()
