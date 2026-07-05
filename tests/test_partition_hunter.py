from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.partition_hunter import find_candidate_partitions, partition_candidates_to_markdown


class PartitionHunterTests(unittest.TestCase):
    def test_detects_artificial_fat32_and_ext3_candidates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "synthetic.img"
            image_path.write_bytes(self._build_test_image())

            candidates = find_candidate_partitions(image_path, block_size=4096)

            offsets = {(candidate.offset, candidate.filesystem_type) for candidate in candidates}
            self.assertIn((1 * 1024 * 1024, "fat32"), offsets)
            self.assertIn((4 * 1024 * 1024, "ext3"), offsets)

            fat32_candidate = next(candidate for candidate in candidates if candidate.filesystem_type == "fat32")
            ext3_candidate = next(candidate for candidate in candidates if candidate.filesystem_type == "ext3")

            self.assertEqual(fat32_candidate.confidence, "alta")
            self.assertEqual(fat32_candidate.estimated_size_bytes, 8192 * 512)
            self.assertEqual(ext3_candidate.confidence, "alta")
            self.assertEqual(ext3_candidate.estimated_size_bytes, 4096 * 1024)

            markdown = partition_candidates_to_markdown(candidates)
            self.assertIn("fat32", markdown)
            self.assertIn("ext3", markdown)
            self.assertIn("0x00100000", markdown)
            self.assertIn("0x00400000", markdown)

    def test_returns_empty_list_for_blank_image(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "blank.img"
            image_path.write_bytes(b"\x00" * (2 * 1024 * 1024))

            candidates = find_candidate_partitions(image_path, block_size=4096)

            self.assertEqual(candidates, [])

    def test_honors_max_scan_bytes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "late_candidate.img"
            image_path.write_bytes(self._build_test_image_with_fat32_at(6 * 1024 * 1024))

            missed = find_candidate_partitions(
                image_path,
                block_size=4096,
                max_scan_bytes=2 * 1024 * 1024,
            )
            found = find_candidate_partitions(
                image_path,
                block_size=4096,
                max_scan_bytes=8 * 1024 * 1024,
            )

            self.assertEqual(missed, [])
            self.assertIn((6 * 1024 * 1024, "fat32"), {(item.offset, item.filesystem_type) for item in found})

    @staticmethod
    def _build_test_image() -> bytes:
        image = bytearray(8 * 1024 * 1024)
        PartitionHunterTests._write_fat32_boot_sector(image, 1 * 1024 * 1024)
        PartitionHunterTests._write_ext3_superblock(image, 4 * 1024 * 1024)
        return bytes(image)

    @staticmethod
    def _build_test_image_with_fat32_at(offset: int) -> bytes:
        image = bytearray(8 * 1024 * 1024)
        PartitionHunterTests._write_fat32_boot_sector(image, offset)
        return bytes(image)

    @staticmethod
    def _write_fat32_boot_sector(buffer: bytearray, base_offset: int) -> None:
        buffer[base_offset:base_offset + 3] = b"\xEB\x58\x90"
        buffer[base_offset + 3:base_offset + 11] = b"MSWIN4.1"
        buffer[base_offset + 11:base_offset + 13] = (512).to_bytes(2, "little")
        buffer[base_offset + 13] = 1
        buffer[base_offset + 14:base_offset + 16] = (32).to_bytes(2, "little")
        buffer[base_offset + 16] = 2
        buffer[base_offset + 17:base_offset + 19] = (0).to_bytes(2, "little")
        buffer[base_offset + 19:base_offset + 21] = (0).to_bytes(2, "little")
        buffer[base_offset + 21] = 0xF8
        buffer[base_offset + 22:base_offset + 24] = (0).to_bytes(2, "little")
        buffer[base_offset + 24:base_offset + 26] = (63).to_bytes(2, "little")
        buffer[base_offset + 26:base_offset + 28] = (255).to_bytes(2, "little")
        buffer[base_offset + 32:base_offset + 36] = (8192).to_bytes(4, "little")
        buffer[base_offset + 36:base_offset + 40] = (128).to_bytes(4, "little")
        buffer[base_offset + 44:base_offset + 48] = (2).to_bytes(4, "little")
        buffer[base_offset + 64] = 0x80
        buffer[base_offset + 66] = 0x29
        buffer[base_offset + 71:base_offset + 82] = b"TESTVOL    "
        buffer[base_offset + 82:base_offset + 90] = b"FAT32   "
        buffer[base_offset + 510:base_offset + 512] = b"\x55\xAA"

    @staticmethod
    def _write_ext3_superblock(buffer: bytearray, base_offset: int) -> None:
        superblock = base_offset + 1024
        buffer[superblock:superblock + 4] = (2048).to_bytes(4, "little")
        buffer[superblock + 4:superblock + 8] = (4096).to_bytes(4, "little")
        buffer[superblock + 20:superblock + 24] = (0).to_bytes(4, "little")
        buffer[superblock + 24:superblock + 28] = (0).to_bytes(4, "little")
        buffer[superblock + 32:superblock + 36] = (8192).to_bytes(4, "little")
        buffer[superblock + 40:superblock + 44] = (2048).to_bytes(4, "little")
        buffer[superblock + 56:superblock + 58] = b"\x53\xEF"
        buffer[superblock + 76:superblock + 80] = (1).to_bytes(4, "little")
        buffer[superblock + 88:superblock + 90] = (256).to_bytes(2, "little")
        buffer[superblock + 92:superblock + 96] = (0x0004).to_bytes(4, "little")
        buffer[superblock + 96:superblock + 100] = (0).to_bytes(4, "little")
        buffer[superblock + 100:superblock + 104] = (0).to_bytes(4, "little")


if __name__ == "__main__":
    unittest.main()
