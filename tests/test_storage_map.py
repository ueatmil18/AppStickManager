from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.storage_map import map_storage, storage_map_summary_text, storage_map_to_markdown


class StorageMapTests(unittest.TestCase):
    def test_maps_blocks_and_classifies_content(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "map.img"
            image_path.write_bytes(self._build_image())

            report = map_storage(image_path, mode="full", block_size_bytes=4 * 1024 * 1024)

            self.assertEqual(len(report.blocks), 4)
            self.assertEqual(report.blocks[0].probable_type, "empty")
            self.assertEqual(report.blocks[1].probable_type, "boot")
            self.assertEqual(report.blocks[2].probable_type, "system-ui")
            self.assertEqual(report.blocks[3].probable_type, "data-db")

            summary = storage_map_summary_text(report)
            markdown = storage_map_to_markdown(report)
            self.assertIn("bloques boot", summary)
            self.assertIn("Storage Map Report", markdown)
            self.assertIn("system-ui", markdown)

    def test_quick_mode_merges_small_images(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "small.img"
            image_path.write_bytes(b"\x00" * (8 * 1024 * 1024))

            report = map_storage(image_path, mode="quick", block_size_bytes=4 * 1024 * 1024)

            self.assertEqual(report.analyzed_ranges, [(0, 8 * 1024 * 1024)])
            self.assertEqual(len(report.blocks), 2)

    @staticmethod
    def _build_image() -> bytes:
        block_size = 4 * 1024 * 1024
        image = bytearray(block_size * 4)

        image[block_size + 0:block_size + 6] = b"U-Boot"
        image[block_size + 32:block_size + 40] = b"ANDROID!"

        system_start = block_size * 2
        image[system_start + 0:system_start + 8] = b"\x89PNG\r\n\x1a\n"
        image[system_start + 128:system_start + 132] = b"RIFF"
        image[system_start + 136:system_start + 140] = b"WAVE"
        image[system_start + 256:system_start + 261] = b"<?xml"
        image[system_start + 512:system_start + 521] = b"retroarch"

        data_start = block_size * 3
        image[data_start + 0:data_start + 16] = b"SQLite format 3\x00"
        image[data_start + 512:data_start + 515] = b".db"

        return bytes(image)
