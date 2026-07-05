from __future__ import annotations

import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from core.rom_hunter import FolderSummary, RomHunterReport
from core.rom_hunter_compare import compare_rom_hunter_reports, rom_hunter_comparison_to_markdown


class RomHunterCompareTests(unittest.TestCase):
    def test_compares_reports_and_scores_roles(self) -> None:
        report_a = RomHunterReport(
            image_path="a.img",
            partition_offset=0x00C00000,
            partition_offset_hex="0x00C00000",
            filesystem_type="ext3",
            folders_found=[
                FolderSummary("/roms", "roms", 20, 5, [".zip", ".nes"], 5000000),
                FolderSummary("/bios", "bios", 4, 0, [".bin"], 200000),
            ],
            errors=[],
        )
        report_b = RomHunterReport(
            image_path="a.img",
            partition_offset=0x13800000,
            partition_offset_hex="0x13800000",
            filesystem_type="ext3",
            folders_found=[
                FolderSummary("/ui_m15", "ui_m15", 200, 18, [".png", ".jpg"], 14000000),
                FolderSummary("/shader", "shader", 12, 2, [".glsl"], 30000),
            ],
            errors=[],
        )

        comparison = compare_rom_hunter_reports(report_a, report_b)

        self.assertEqual(comparison.unique_to_a, ["/bios", "/roms"])
        self.assertEqual(comparison.unique_to_b, ["/shader", "/ui_m15"])
        self.assertEqual(comparison.common_paths, [])
        self.assertEqual(comparison.more_probable_roms_offset, "0x00C00000")
        self.assertEqual(comparison.more_probable_system_offset, "0x13800000")
        self.assertEqual(comparison.profile_a.roms_score, 32)
        self.assertEqual(comparison.profile_a.system_ui_score, 0)
        self.assertEqual(comparison.profile_a.data_score, 0)
        self.assertEqual(comparison.profile_a.probable_role, "ROMs")
        self.assertEqual(comparison.profile_b.roms_score, 0)
        self.assertEqual(comparison.profile_b.system_ui_score, 30)
        self.assertEqual(comparison.profile_b.data_score, 0)
        self.assertEqual(comparison.profile_b.probable_role, "Sistema/UI")

        markdown = rom_hunter_comparison_to_markdown(comparison)
        self.assertIn("0x00C00000", markdown)
        self.assertIn("0x13800000", markdown)
        self.assertIn("/roms", markdown)
        self.assertIn("/ui_m15", markdown)
        self.assertIn("Puntaje Sistema/UI", markdown)
