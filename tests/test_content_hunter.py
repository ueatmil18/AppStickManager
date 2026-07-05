from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from core.content_hunter import content_report_to_markdown, hunt_content


class ContentHunterTests(unittest.TestCase):
    def test_detects_signatures_extensions_and_terms(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "content.img"
            blob = bytearray(2 * 1024 * 1024)

            blob[1024:1028] = b"NES\x1A"
            blob[2048:2056] = b"\x89PNG\r\n\x1a\n"
            blob[4096:4100] = b"PK\x03\x04"
            blob[8192:8204] = b"RIFF\x00\x00\x00\x00WAVE"
            blob[12000:12020] = b"<?xml version='1.0'>"
            blob[16000:16016] = b"SQLite format 3\x00"
            blob[20000:20014] = b"mario.nes\x00zzz"
            blob[22000:22025] = b"retroarch settings text"
            image_path.write_bytes(bytes(blob))

            report = hunt_content(image_path, scan_mode="quick", block_size=4096)

            detected_types = {hit.detected_type for hit in report.hits}
            self.assertIn("nes_header", detected_types)
            self.assertIn("png_header", detected_types)
            self.assertIn("zip_signature", detected_types)
            self.assertIn("wav_header", detected_types)
            self.assertIn("xml_header", detected_types)
            self.assertIn("sqlite_header", detected_types)
            self.assertIn("extension:.nes", detected_types)
            self.assertIn("text:retroarch", detected_types)

            markdown = content_report_to_markdown(report)
            self.assertIn("Content Hunter Report", markdown)
            self.assertIn("extension:.nes", markdown)
            self.assertIn("nes_header", markdown)

    def test_full_mode_scans_entire_image(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "full.img"
            blob = bytearray(1024 * 1024)
            blob[-16:-6] = b"zelda.gba\x00"
            image_path.write_bytes(bytes(blob))

            report = hunt_content(image_path, scan_mode="full", block_size=65536)

            self.assertIn("extension:.gba", {hit.detected_type for hit in report.hits})
