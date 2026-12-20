#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist - Make.fun picture entry.

Writes one completely wordless picture (a dopey, proud guard dog
cheerfully holding a stool steady while a tiny raccoon raids cookies
from the kitchen counter) to $MAKEFUN_OUTPUT_DIR/entry.png, falling
back to output/entry.png next to this file. The image contains no
text, letters, labels, or signage of any kind.

The artwork ships as assets/entry.jpg (1024x1024 JPEG). This program
validates it with the standard library only - JPEG start/end markers,
frame dimensions parsed from the SOF segment, file size, and SHA-256 -
then copies it to the output path and reads it back to verify the copy
is byte-for-byte identical.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576  # 1 MiB gate limit
ASSET = Path(__file__).resolve().parent / "assets" / "entry.jpg"


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Parse width/height from a JPEG Start-Of-Frame segment."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI marker")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing EOI marker")
    pos = 2
    sof_markers = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                   0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"corrupt JPEG: expected marker at {pos}")
        marker = data[pos + 1]
        if marker in sof_markers:
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        if marker == 0xD8 or 0xD0 <= marker <= 0xD9:
            pos += 2
            continue
        segment_length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if segment_length < 2:
            raise ValueError("corrupt JPEG: bad segment length")
        pos += 2 + segment_length
    raise ValueError("no Start-Of-Frame segment found")


def validate(data: bytes, label: str) -> str:
    """Check size and dimensions; return the SHA-256 hex digest."""
    if not data:
        raise ValueError(f"{label} is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{label} is {len(data)} bytes, over 1 MiB")
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{label} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return hashlib.sha256(data).hexdigest()


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.png"
    return Path(__file__).resolve().parent / "output" / "entry.png"


def main() -> int:
    if not ASSET.is_file():
        print(f"missing artwork asset: {ASSET}", file=sys.stderr)
        return 1
    data = ASSET.read_bytes()
    try:
        digest = validate(data, "assets/entry.jpg")
    except ValueError as exc:
        print(f"asset validation failed: {exc}", file=sys.stderr)
        return 1

    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)

    written = dest.read_bytes()
    try:
        written_digest = validate(written, str(dest))
    except ValueError as exc:
        print(f"output validation failed: {exc}", file=sys.stderr)
        return 1
    if written_digest != digest:
        print("output does not match asset (sha256 mismatch)",
              file=sys.stderr)
        return 1

    print(f"wrote {dest} ({len(written)} bytes, "
          f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT} JPEG)")
    print(f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
