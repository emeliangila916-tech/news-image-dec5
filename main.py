# A working news-image-daily entry (Python 3.13, standard library only): its
# image is the entry.png beside this file, and the program copies it to
# /output/entry.png. The gate takes a whole PNG or JPEG of at most 1 MiB and
# 1024 by 1024 pixels, and the judge sees exactly the bytes copied.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# Deterministic by construction: a byte-for-byte copy, no network, no clock,
# no randomness. Two runs write identical bytes. The output file is left
# world-readable (mode 0644) so the grader, which reads it as another user,
# can read it.

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DST = os.path.join(DST_DIR, "entry.png")


def picture_refusals(path):
    """Each gate limit the picture at `path` is past, one line each, or [].

    Mirrors the starter's pictureRefusals: bytes cap, PNG/JPEG detection and
    pixel size from the PNG IHDR (or the JPEG frame header). Passing here is
    no promise -- the gate also checks the whole file -- but a local run
    shows a refusal before you submit.
    """
    name = os.path.basename(path)
    size = os.path.getsize(path)
    with open(path, "rb") as f:
        head = f.read(min(size, 4 * 1024 * 1024))
    dims = picture_size(head)
    found = []
    if size > MAX_BYTES:
        found.append(
            "picture cap: %s is %s bytes (max %s)"
            % (name, f"{size:,}", f"{MAX_BYTES:,}")
        )
    if dims is None:
        found.append(
            "picture: %s is neither a PNG nor a JPEG whose size can be read "
            "(by its first bytes, whatever its name says)" % name
        )
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(
            "picture cap: %s is %dx%d pixels (max %dx%d)"
            % (name, dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT)
        )
    elif dims[0] < 1 or dims[1] < 1:
        found.append(
            "picture cap: %s is %dx%d pixels (min 1x1)" % (name, dims[0], dims[1])
        )
    if not found:
        return []
    facts = (
        "%s bytes" % f"{size:,}"
        if dims is None
        else "%s bytes, %dx%d pixels" % (f"{size:,}", dims[0], dims[1])
    )
    lines = [
        "main.py: copied %s (%s), but the gate refuses it (%d reason%s):"
        % (name, facts, len(found), "" if len(found) == 1 else "s")
    ]
    lines.extend("  " + line for line in found)
    return lines


def picture_size(head):
    """A PNG's or a JPEG's (width, height) from its first bytes, else None."""
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_sig and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return (width, height)
    if len(head) < 3 or head[0] != 0xFF or head[1] != 0xD8 or head[2] != 0xFF:
        return None
    # A JPEG: walk segments to the first frame header (SOF0-SOF15 except
    # DHT, JPG and DAC).
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        marker = head[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        else:
            length = struct.unpack(">H", head[at + 2 : at + 4])[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", head[at + 5 : at + 9])
                return (width, height)
            at += 2 + length
    return None


def sha256_of(path):
    """The SHA-256 hex digest of the file at `path`, streamed in 1 MiB chunks."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    # A copy can fail partway (disk full, interrupted write) and still leave
    # a file behind, so verify the output is byte-identical to the source
    # before reporting success; a mismatch is a hard failure, not a warning.
    if sha256_of(SRC) != sha256_of(DST):
        print(
            "main.py: copied %s but the output does not match the source"
            % os.path.basename(SRC),
            file=sys.stderr,
        )
        sys.exit(1)
    for line in picture_refusals(SRC):
        print(line, file=sys.stderr)


if __name__ == "__main__":
    main()
