#!/usr/bin/env python3
"""One-day world news image -- Thursday 26 November 2026.

Copies the bundled entry.png to the output directory make.fun grades:
one image summing up 26 November 2026 -- Washington's new tariffs, the
postponed Macy's Thanksgiving parade, missile strikes on Kyiv, strikes in
Gaza, the Cairo tanker blast, and Pyongyang's nuclear build-up -- told as
one story around a globe joined by a single red thread.

Standard library only, no network. After writing, the copy is re-read and
its sha256 is verified, so both graded runs write identical bytes.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "14d65fac2f1b4d527d8a78c6ec5e6779d4777324bcc649716c839854af181aa4"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(SRC, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG file")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        sys.exit("entry.png is larger than 1024x1024")
    if len(data) > 1048576:
        sys.exit("entry.png is larger than 1 MiB")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        sys.exit("entry.png sha256 mismatch")
    out = os.path.join(out_dir, "entry.png")
    with open(out, "wb") as f:
        f.write(data)
    with open(out, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        sys.exit("written entry.png sha256 mismatch")
    print("wrote", out, len(written), "bytes")


if __name__ == "__main__":
    main()
