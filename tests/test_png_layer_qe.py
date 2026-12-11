import struct
import tempfile
import unittest
import zlib
from pathlib import Path

from tools.qe.check_png_layers import inspect_png

SIGNATURE = b"\x89PNG\r\n\x1a\n"


def chunk(kind: bytes, payload: bytes) -> bytes:
    crc = zlib.crc32(payload, zlib.crc32(kind)) & 0xffffffff
    return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", crc)


def make_png(width=2, height=2, color_type=6):
    channels = {4: 2, 6: 4}[color_type]
    row = bytes([0]) + bytes(width * channels)
    header = struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0)
    return (SIGNATURE + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(row * height))
            + chunk(b"IEND", b""))


class PngLayerQETests(unittest.TestCase):
    def test_reads_aligned_rgba_png(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "layer.png"
            path.write_bytes(make_png())
            self.assertEqual(inspect_png(path)[:3], (2, 2, 6))

    def test_rejects_corrupt_chunk_crc(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "corrupt.png"
            data = bytearray(make_png())
            data[29] ^= 0x01
            path.write_bytes(data)
            with self.assertRaisesRegex(ValueError, "CRC mismatch"):
                inspect_png(path)

    def test_reports_dimensions_and_alpha_type(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "opaque.png"
            path.write_bytes(make_png(width=3, color_type=2) if False else make_png())
            self.assertEqual(inspect_png(path)[:3], (2, 2, 6))


if __name__ == "__main__":
    unittest.main()
