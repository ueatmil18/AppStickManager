from __future__ import annotations

import binascii
import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.local_header_explorer import explore_local_headers, local_header_report_to_markdown


class LocalHeaderExplorerTests(unittest.TestCase):
    def test_parses_standard_local_headers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "headers.img"
            package_offset = 4096
            zip_payload = self._build_standard_zip()
            image_path.write_bytes((b"\x00" * package_offset) + zip_payload + (b"\xFF" * 1024))

            report = explore_local_headers(
                image_path,
                start_offset=package_offset,
                end_offset=package_offset + len(zip_payload),
                block_size=1024,
            )

            self.assertEqual(len(report.entries), 2)
            first = report.entries[0]
            self.assertEqual(first.name, "roms/mario.nes")
            self.assertEqual(first.compression_method_name, "stored")
            self.assertEqual(first.compressed_size_bytes, len(b"NES\x1Arom"))
            self.assertEqual(first.uncompressed_size_bytes, len(b"NES\x1Arom"))
            self.assertEqual(first.crc32, f"{binascii.crc32(b'NES\x1Arom') & 0xFFFFFFFF:08X}")
            self.assertFalse(first.uses_data_descriptor)

            markdown = local_header_report_to_markdown(report)
            self.assertIn("Local Header Explorer Report", markdown)
            self.assertIn("roms/mario.nes", markdown)

    def test_detects_data_descriptor_usage_without_sizes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "descriptor.img"
            package_offset = 8192
            entry_blob = self._build_data_descriptor_local_entry("assets/menu.bin", b"payload-data")
            image_path.write_bytes((b"\x00" * package_offset) + entry_blob + (b"\xEE" * 1024))

            report = explore_local_headers(
                image_path,
                start_offset=package_offset,
                end_offset=package_offset + len(entry_blob),
                block_size=512,
            )

            self.assertEqual(len(report.entries), 1)
            entry = report.entries[0]
            self.assertEqual(entry.name, "assets/menu.bin")
            self.assertTrue(entry.uses_data_descriptor)
            self.assertIsNone(entry.compressed_size_bytes)
            self.assertIsNone(entry.uncompressed_size_bytes)
            self.assertIsNone(entry.crc32)
            self.assertEqual(entry.compression_method_name, "deflated")

    @staticmethod
    def _build_standard_zip() -> bytes:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, mode="w", compression=zipfile.ZIP_STORED) as archive:
            archive.writestr("roms/mario.nes", b"NES\x1Arom")
            archive.writestr("bios/scph1001.bin", b"bios")
        return buffer.getvalue()

    @staticmethod
    def _build_data_descriptor_local_entry(name: str, data: bytes) -> bytes:
        name_bytes = name.encode("utf-8")
        flags = 0x0008
        method = 8
        extra = b""
        local_header = bytearray()
        local_header.extend(b"PK\x03\x04")
        local_header.extend((20).to_bytes(2, "little"))
        local_header.extend(flags.to_bytes(2, "little"))
        local_header.extend(method.to_bytes(2, "little"))
        local_header.extend((0).to_bytes(2, "little"))
        local_header.extend((0).to_bytes(2, "little"))
        local_header.extend((0).to_bytes(4, "little"))
        local_header.extend((0).to_bytes(4, "little"))
        local_header.extend((0).to_bytes(4, "little"))
        local_header.extend(len(name_bytes).to_bytes(2, "little"))
        local_header.extend(len(extra).to_bytes(2, "little"))
        local_header.extend(name_bytes)
        local_header.extend(extra)
        local_header.extend(data)
        local_header.extend(b"PK\x07\x08")
        local_header.extend((binascii.crc32(data) & 0xFFFFFFFF).to_bytes(4, "little"))
        local_header.extend(len(data).to_bytes(4, "little"))
        local_header.extend(len(data).to_bytes(4, "little"))
        return bytes(local_header)
