#!/usr/bin/env python3
"""Dependency-free PNG layer integrity checks for Omnius source-art assets.

Checks file signatures, chunk CRCs, IHDR dimensions, alpha-capable color type,
IEND presence, consistent canvas registration, and duplicate files. It does
not judge artistic quality or replace a visual review.
"""
from __future__ import annotations

import argparse
import hashlib
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
ALPHA_COLOR_TYPES = {4, 6}


def inspect_png(path: Path) -> tuple[int, int, int, str]:
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("invalid PNG signature")
    offset = len(PNG_SIGNATURE)
    width = height = color_type = None
    saw_iend = False
    saw_idat = False
    while offset < len(data):
        if offset + 12 > len(data):
            raise ValueError("truncated chunk header")
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        kind = data[offset + 4:offset + 8]
        end = offset + 12 + length
        if end > len(data):
            raise ValueError(f"truncated {kind.decode('ascii', 'replace')} chunk")
        payload = data[offset + 8:offset + 8 + length]
        expected_crc = struct.unpack(">I", data[offset + 8 + length:end])[0]
        actual_crc = zlib.crc32(kind)
        actual_crc = zlib.crc32(payload, actual_crc) & 0xffffffff
        if actual_crc != expected_crc:
            raise ValueError(f"CRC mismatch in {kind.decode('ascii', 'replace')} chunk")
        if kind == b"IHDR":
            if length != 13 or width is not None:
                raise ValueError("invalid or repeated IHDR")
            width, height, bit_depth, color_type, compression, filtering, interlace = struct.unpack(">IIBBBBB", payload)
            if not width or not height:
                raise ValueError("zero-sized image")
            if bit_depth not in {1, 2, 4, 8, 16}:
                raise ValueError("invalid bit depth")
            if compression != 0 or filtering != 0 or interlace not in {0, 1}:
                raise ValueError("unsupported PNG header settings")
        elif kind == b"IDAT":
            saw_idat = True
        elif kind == b"IEND":
            if length != 0:
                raise ValueError("invalid IEND")
            saw_iend = True
            offset = end
            break
        offset = end
    if width is None or not saw_idat or not saw_iend or offset != len(data):
        raise ValueError("missing required PNG chunk or trailing data")
    digest = hashlib.sha256(data).hexdigest()
    return width, height, color_type, digest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="folder containing aligned PNG layers")
    parser.add_argument("--allow-opaque", action="store_true", help="allow PNGs without alpha channels")
    args = parser.parse_args()
    files = sorted(args.directory.glob("*.png"))
    if not files:
        print(f"FAIL: no PNG layers found in {args.directory}", file=sys.stderr)
        return 1

    failures = []
    reference_size = None
    seen_hashes = {}
    for path in files:
        try:
            width, height, color_type, digest = inspect_png(path)
            size = (width, height)
            if reference_size is None:
                reference_size = size
            elif size != reference_size:
                failures.append(f"{path.name}: canvas {width}x{height} != {reference_size[0]}x{reference_size[1]}")
            if color_type not in ALPHA_COLOR_TYPES and not args.allow_opaque:
                failures.append(f"{path.name}: PNG color type {color_type} has no alpha channel")
            if digest in seen_hashes:
                failures.append(f"{path.name}: exact duplicate of {seen_hashes[digest]}")
            else:
                seen_hashes[digest] = path.name
            print(f"OK   {path.name}: {width}x{height}, color_type={color_type}")
        except (OSError, ValueError, struct.error) as exc:
            failures.append(f"{path.name}: {exc}")

    if failures:
        print("\nASSET QE FAILED:")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print(f"\nASSET QE PASSED: {len(files)} PNG layers share a {reference_size[0]}x{reference_size[1]} canvas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
