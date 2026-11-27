#!/usr/bin/env python3
"""Entry point for the news-image-20261126 front page (b237).

The image itself is rendered at build time by gen.py (Pillow) and stored
in this repository as entry.png.  This program does only one thing: copy
that pre-rendered image into the grader's output directory.

Why a plain copy, and why this exact shape:
  * The grader runs with the standard library only.  Importing Pillow,
    numpy or any third-party package here fails the run with exit 1,
    so this file imports nothing but os, shutil and hashlib.
  * The output file must be readable by the scorer, which runs as a
    different user.  shutil.copyfile preserves a normal readable mode
    (0644) on the destination; creating the file through tempfile and
    renaming it would leave mode 0600 and break the grader.
  * The destination is MAKEFUN_OUTPUT_DIR when the harness sets it,
    and a local "out" directory otherwise, so the program also works
    when run by hand for a quick local check.  Any failure exits
    non-zero, so a bad source can never silently produce an entry.

The program verifies the source before copying (it must exist, be a
real PNG, and fit inside the competition limits of 1024x1024 pixels
and 1 MiB), then verifies the copy afterwards by comparing SHA-256
digests, and exits non-zero with a clear message on any failure.
"""

import hashlib
import os
import shutil

# The pre-rendered front page, committed next to this file.
SOURCE_NAME = "entry.png"

# Competition limits from RULES.txt: at most 1024 by 1024 pixels and
# at most 1 MiB (1048576 bytes).  The image is 1024x1024, so the pixel
# check below reads the PNG header instead of decoding pixels.
MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

# PNG signature: the first eight bytes of every PNG file.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_path():
    """Absolute path of entry.png next to this program file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def output_path():
    """Destination path inside the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, SOURCE_NAME)


def sha256_file(path):
    """SHA-256 hex digest of a file, read in small blocks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(65536)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def png_dimensions(path):
    """Width and height from the PNG IHDR chunk, without decoding."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("source is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("source PNG has no IHDR chunk")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def check_source(path):
    """Refuse to copy a source that breaks the competition limits.

    Both limits come straight from RULES.txt; the pixel check reads
    only the 33-byte PNG header, so no decoder is ever needed here.
    """
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError("source is %d bytes, over the 1 MiB limit" % size)
    width, height = png_dimensions(path)
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise ValueError("source is %dx%d, over 1024x1024" % (width, height))
    return size, width, height


def main():
    src = source_path()
    dst = output_path()
    if not os.path.isfile(src):
        raise SystemExit("source image missing: %s" % src)
    size, width, height = check_source(src)
    out_dir = os.path.dirname(dst)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Plain copy: shutil.copyfile mirrors the source's permission bits,
    # and this repo is built under a restrictive umask, so force the
    # destination to 0644 afterwards - the scorer reads it as another
    # user.  No tempfile, no rename.
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if sha256_file(src) != sha256_file(dst):
        raise SystemExit("copy verification failed: digest mismatch")
    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, size))


if __name__ == "__main__":
    main()
