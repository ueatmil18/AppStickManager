from __future__ import annotations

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

from asm_core.package_explorer import ZipPackageExplorer, open_package_explorer


class PackageExplorerTests(unittest.TestCase):
    def test_lists_zip_entries_from_embedded_package_without_extracting(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "embedded_zip.img"
            package_offset = 16384
            zip_payload = self._build_zip_payload()
            image_path.write_bytes((b"\x00" * package_offset) + zip_payload + (b"\xFF" * 4096))

            with open_package_explorer(image_path, package_offset, package_type="zip") as explorer:
                self.assertIsInstance(explorer, ZipPackageExplorer)

                entries = explorer.list_entries()
                self.assertEqual([entry.name for entry in entries], [
                    "roms/mario.nes",
                    "bios/scph1001.bin",
                    "notes/readme.txt",
                ])

                mario = explorer.read_entry_metadata("roms/mario.nes")
                self.assertEqual(mario.uncompressed_size_bytes, len(b"NES\x1Arom"))
                self.assertEqual(mario.compression_method_name, "stored")
                self.assertEqual(mario.crc32, "10C99ED6")
                self.assertEqual(mario.local_header_relative_offset, 0)
                self.assertEqual(mario.local_header_offset, package_offset)

                with image_path.open("rb") as source:
                    source.seek(mario.local_header_offset)
                    self.assertEqual(source.read(4), b"PK\x03\x04")

                readme = explorer.read_entry_metadata("notes/readme.txt")
                self.assertGreater(readme.local_header_offset, package_offset)
                self.assertGreater(readme.central_directory_offset, readme.local_header_offset)

    def test_rejects_unsupported_package_type(self) -> None:
        with self.assertRaises(NotImplementedError):
            open_package_explorer(__file__, 0, package_type="rar")

    def test_raises_for_missing_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "single_zip.img"
            package_offset = 2048
            zip_payload = self._build_zip_payload()
            image_path.write_bytes((b"\x00" * package_offset) + zip_payload)

            with open_package_explorer(image_path, package_offset) as explorer:
                with self.assertRaises(FileNotFoundError):
                    explorer.read_entry_metadata("missing.bin")

    def test_finds_eocd_when_zip_is_not_near_end_of_image(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "far_embedded_zip.img"
            package_offset = 8192
            zip_payload = self._build_zip_payload()
            trailing_noise = b"\xAA" * (128 * 1024)
            image_path.write_bytes((b"\x00" * package_offset) + zip_payload + trailing_noise)

            with open_package_explorer(image_path, package_offset) as explorer:
                entries = explorer.list_entries()
                self.assertEqual(len(entries), 3)
                self.assertEqual(entries[0].name, "roms/mario.nes")

    @staticmethod
    def _build_zip_payload() -> bytes:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, mode="w", compression=zipfile.ZIP_STORED) as archive:
            archive.writestr("roms/mario.nes", b"NES\x1Arom")
            archive.writestr("bios/scph1001.bin", b"bios")
            archive.writestr("notes/readme.txt", b"readme")
        return buffer.getvalue()
