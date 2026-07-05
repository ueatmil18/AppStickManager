from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.integrity_checker import calculate_file_hashes, verify_file_integrity


class IntegrityCheckerTests(unittest.TestCase):
    def test_calculates_hashes_and_verifies_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            file_path = Path(tmp_dir) / "sample.bin"
            file_path.write_bytes(b"hello integrity\n")

            hashes = calculate_file_hashes(file_path)
            self.assertEqual(hashes.size_bytes, len(b"hello integrity\n"))
            self.assertEqual(len(hashes.sha256), 64)
            self.assertEqual(len(hashes.md5), 32)
            self.assertEqual(len(hashes.crc32), 8)

            result = verify_file_integrity(
                file_path,
                expected_sha256=hashes.sha256,
                expected_md5=hashes.md5,
                expected_crc32=hashes.crc32,
                expected_size_bytes=hashes.size_bytes,
            )
            self.assertTrue(result.verified)
            self.assertEqual(result.errors, [])
