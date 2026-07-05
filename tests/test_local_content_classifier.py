from __future__ import annotations

import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.local_content_classifier import (
    classify_local_content,
    local_content_classification_to_markdown,
)
from asm_core.local_header_explorer import LocalHeaderEntry, LocalHeaderReport


class LocalContentClassifierTests(unittest.TestCase):
    def test_classifies_entries_by_console_type_and_extension(self) -> None:
        entries = [
            self._entry(name="roms/mario.nes", uncompressed_size=40960, compressed_size=30000, offset=0x1000),
            self._entry(name="snes/zelda.sfc", uncompressed_size=1048576, compressed_size=700000, offset=0x2000),
            self._entry(name="gba/metroid.gba", uncompressed_size=8388608, compressed_size=5000000, offset=0x3000),
            self._entry(name="config/retroarch.cfg", uncompressed_size=4096, compressed_size=2048, offset=0x4000),
            self._entry(name="art/menu.png", uncompressed_size=8192, compressed_size=4096, offset=0x5000),
            self._entry(name="audio/intro.wav", uncompressed_size=12000, compressed_size=10000, offset=0x6000),
            self._entry(name="db/cache.sqlite", uncompressed_size=65536, compressed_size=32000, offset=0x7000),
            self._entry(name="misc/blob.bin", uncompressed_size=2048, compressed_size=1024, offset=0x8000),
        ]

        report = classify_local_content(entries)

        console_counts = {group.name: group.entry_count for group in report.console_groups}
        type_counts = {group.name: group.entry_count for group in report.type_groups}
        extension_counts = {group.name: group.entry_count for group in report.extension_groups}

        self.assertEqual(console_counts["unknown"], 5)
        self.assertEqual(console_counts["nes"], 1)
        self.assertEqual(console_counts["snes"], 1)
        self.assertEqual(console_counts["gba"], 1)

        self.assertEqual(type_counts["rom"], 4)
        self.assertEqual(type_counts["xml/config"], 1)
        self.assertEqual(type_counts["imagen"], 1)
        self.assertEqual(type_counts["audio"], 1)
        self.assertEqual(type_counts["db"], 1)

        self.assertEqual(extension_counts[".nes"], 1)
        self.assertEqual(extension_counts[".cfg"], 1)
        self.assertEqual(extension_counts[".bin"], 1)

        markdown = local_content_classification_to_markdown(report)
        self.assertIn("Local Content Classification Report", markdown)
        self.assertIn("mario.nes", markdown)

    def test_accepts_local_header_reports(self) -> None:
        report = LocalHeaderReport(
            image_path="sample.img",
            file_size_bytes=1024,
            start_offset=0x1000,
            end_offset=0x2000,
            analyzed_bytes=4096,
            read_only_warning="modo solo lectura",
            entries=[
                self._entry(name="roms/sonic.md", uncompressed_size=524288, compressed_size=300000, offset=0x1000),
                self._entry(name="db/index.db", uncompressed_size=8192, compressed_size=4096, offset=0x1100),
            ],
            truncated_entries=0,
        )

        classification = classify_local_content(report)

        self.assertEqual(classification.image_path, "sample.img")
        self.assertEqual(classification.source_ranges, [(0x1000, 0x2000)])
        self.assertEqual(classification.entry_count, 2)
        console_counts = {group.name: group.entry_count for group in classification.console_groups}
        self.assertEqual(console_counts["md/genesis"], 1)
        self.assertEqual(console_counts["unknown"], 1)

    @staticmethod
    def _entry(
        name: str,
        uncompressed_size: int | None,
        compressed_size: int | None,
        offset: int,
    ) -> LocalHeaderEntry:
        return LocalHeaderEntry(
            offset=offset,
            name=name,
            compression_method=8,
            compression_method_name="deflated",
            compressed_size_bytes=compressed_size,
            uncompressed_size_bytes=uncompressed_size,
            crc32="1234ABCD",
            general_purpose_flags=0,
            flags_hex="0x0000",
            uses_data_descriptor=False,
            data_offset=offset + 64,
            data_offset_hex=f"0x{offset + 64:08X}",
            extra_field_size_bytes=0,
            extra_field_hex="",
            confidence="alta",
            notes="test",
        )
