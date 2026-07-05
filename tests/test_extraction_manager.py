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

from asm_core.extraction_manager import extract_by_console, extract_rom
from asm_core.local_header_explorer import explore_local_headers
from asm_core.workspace_manager import create_workspace


class ExtractionManagerTests(unittest.TestCase):
    def test_extracts_single_rom_and_verifies_crc(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            image_path = root / "roms.img"
            package_offset = 4096
            zip_payload = self._build_zip_payload()
            image_path.write_bytes((b"\x00" * package_offset) + zip_payload)

            report = explore_local_headers(
                image_path,
                start_offset=package_offset,
                end_offset=package_offset + len(zip_payload),
                block_size=1024,
            )
            workspace = create_workspace(image_path, project_root=root)
            rom_entry = next(entry for entry in report.entries if entry.name.endswith(".nes"))

            result = extract_rom(image_path, rom_entry, workspace)

            self.assertTrue(result.verified)
            self.assertIsNotNone(result.extracted_path)
            self.assertIsNotNone(result.exported_path)
            assert result.extracted_path is not None
            self.assertEqual(result.extracted_path.read_bytes(), b"NES\x1Arom")

    def test_extracts_by_console_filter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            image_path = root / "mixed.img"
            package_offset = 2048
            zip_payload = self._build_zip_payload()
            image_path.write_bytes((b"\x00" * package_offset) + zip_payload)

            report = explore_local_headers(
                image_path,
                start_offset=package_offset,
                end_offset=package_offset + len(zip_payload),
                block_size=1024,
            )
            workspace = create_workspace(image_path, project_root=root)

            results = extract_by_console(image_path, report, workspace, console="nes")

            self.assertEqual(len(results), 1)
            self.assertTrue(results[0].verified)

    @staticmethod
    def _build_zip_payload() -> bytes:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, mode="w", compression=zipfile.ZIP_STORED) as archive:
            archive.writestr("roms/mario.nes", b"NES\x1Arom")
            archive.writestr("config/retroarch.cfg", b"video=true")
        return buffer.getvalue()
