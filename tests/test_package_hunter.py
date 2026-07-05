from __future__ import annotations

import io
import sys
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.package_hunter import hunt_packages, package_report_to_markdown


class PackageHunterTests(unittest.TestCase):
    def test_detects_zip_sqlite_and_tar_with_zip_directory_listing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "packages.img"
            blob = bytearray(2 * 1024 * 1024)

            zip_offset = 4096
            zip_payload = self._build_zip_payload()
            blob[zip_offset:zip_offset + len(zip_payload)] = zip_payload

            sqlite_offset = 262144
            sqlite_payload = self._build_sqlite_header(page_size=4096, page_count=3)
            blob[sqlite_offset:sqlite_offset + len(sqlite_payload)] = sqlite_payload

            tar_offset = 524288
            tar_payload = self._build_tar_payload()
            blob[tar_offset:tar_offset + len(tar_payload)] = tar_payload

            image_path.write_bytes(bytes(blob))

            report = hunt_packages(image_path, block_size=4096)

            detected_types = {hit.package_type for hit in report.hits}
            self.assertIn("zip", detected_types)
            self.assertIn("sqlite", detected_types)
            self.assertIn("tar", detected_types)

            zip_hit = next(hit for hit in report.hits if hit.package_type == "zip")
            self.assertIsNotNone(zip_hit.zip_directory)
            assert zip_hit.zip_directory is not None
            self.assertEqual(zip_hit.zip_directory.file_count, 3)
            self.assertIn("roms/mario.nes", zip_hit.zip_directory.first_names)
            self.assertEqual(zip_hit.zip_directory.extensions.get(".nes"), 1)
            self.assertGreater(zip_hit.estimated_size_bytes or 0, 0)

            sqlite_hit = next(hit for hit in report.hits if hit.package_type == "sqlite")
            self.assertEqual(sqlite_hit.estimated_size_bytes, 4096 * 3)

            tar_hit = next(hit for hit in report.hits if hit.package_type == "tar")
            self.assertGreater(tar_hit.estimated_size_bytes or 0, 0)

            markdown = package_report_to_markdown(report)
            self.assertIn("Package Hunter Report", markdown)
            self.assertIn("ZIP central directory", markdown)
            self.assertIn("roms/mario.nes", markdown)

    def test_detects_7z_gzip_and_cpio_signatures(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "other_packages.img"
            blob = bytearray(1024 * 1024)

            seven_zip_offset = 1024
            seven_zip_payload = self._build_7z_payload()
            blob[seven_zip_offset:seven_zip_offset + len(seven_zip_payload)] = seven_zip_payload

            gzip_offset = 65536
            gzip_payload = b"\x1F\x8B\x08\x00\x00\x00\x00\x00\x00\x03compressed"
            blob[gzip_offset:gzip_offset + len(gzip_payload)] = gzip_payload

            cpio_offset = 131072
            cpio_payload = self._build_cpio_newc_payload()
            blob[cpio_offset:cpio_offset + len(cpio_payload)] = cpio_payload

            image_path.write_bytes(bytes(blob))

            report = hunt_packages(image_path, block_size=2048)

            hit_by_type = {hit.package_type: hit for hit in report.hits}
            self.assertIn("7z", hit_by_type)
            self.assertIn("gzip", hit_by_type)
            self.assertIn("cpio", hit_by_type)
            self.assertEqual(hit_by_type["7z"].estimated_size_bytes, len(seven_zip_payload))
            self.assertGreater(hit_by_type["cpio"].estimated_size_bytes or 0, 0)
            self.assertIsNone(hit_by_type["gzip"].estimated_size_bytes)

    def test_honors_start_and_end_offsets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "range_packages.img"
            blob = bytearray(1024 * 1024)

            first_zip_offset = 4096
            second_zip_offset = 300000
            zip_payload = self._build_zip_payload()
            blob[first_zip_offset:first_zip_offset + len(zip_payload)] = zip_payload
            blob[second_zip_offset:second_zip_offset + len(zip_payload)] = zip_payload
            image_path.write_bytes(bytes(blob))

            report = hunt_packages(
                image_path,
                start_offset=262144,
                end_offset=524288,
                block_size=4096,
            )

            self.assertEqual(report.scan_start_offset, 262144)
            self.assertEqual(report.scan_end_offset, 524288)
            self.assertEqual(report.analyzed_bytes, 262144)
            self.assertEqual(len(report.hits), 1)
            self.assertEqual(report.hits[0].offset, second_zip_offset)

    @staticmethod
    def _build_zip_payload() -> bytes:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, mode="w", compression=zipfile.ZIP_STORED) as archive:
            archive.writestr("roms/mario.nes", b"NES\x1Adata")
            archive.writestr("bios/scph1001.bin", b"bios")
            archive.writestr("notes/readme.txt", b"readme")
        return buffer.getvalue()

    @staticmethod
    def _build_sqlite_header(page_size: int, page_count: int) -> bytes:
        header = bytearray(100)
        header[:16] = b"SQLite format 3\x00"
        header[16:18] = page_size.to_bytes(2, "big")
        header[18] = 1
        header[19] = 1
        header[20] = 0
        header[21] = 64
        header[22] = 32
        header[23] = 32
        header[28:32] = page_count.to_bytes(4, "big")
        return bytes(header)

    @staticmethod
    def _build_tar_payload() -> bytes:
        buffer = io.BytesIO()
        with tarfile.open(fileobj=buffer, mode="w") as archive:
            payload = b"menu-entry"
            info = tarfile.TarInfo("ui/menu.txt")
            info.size = len(payload)
            archive.addfile(info, io.BytesIO(payload))
        return buffer.getvalue()

    @staticmethod
    def _build_7z_payload() -> bytes:
        signature = b"\x37\x7A\xBC\xAF\x27\x1C"
        version = b"\x00\x04"
        start_header_crc = b"\x00\x00\x00\x00"
        next_header_offset = (0).to_bytes(8, "little")
        next_header = b"NEXT_HEADER_DATA"
        next_header_size = len(next_header).to_bytes(8, "little")
        next_header_crc = b"\x00\x00\x00\x00"
        return signature + version + start_header_crc + next_header_offset + next_header_size + next_header_crc + next_header

    @staticmethod
    def _build_cpio_newc_payload() -> bytes:
        entries = [
            ("config.ini", b"video=on\n"),
            ("TRAILER!!!", b""),
        ]
        payload = bytearray()
        for name, data in entries:
            name_bytes = name.encode("utf-8") + b"\x00"
            payload.extend(
                (
                    "070701"
                    f"{1:08X}"
                    f"{0o100644:08X}"
                    f"{0:08X}"
                    f"{0:08X}"
                    f"{1:08X}"
                    f"{0:08X}"
                    f"{len(data):08X}"
                    f"{0:08X}"
                    f"{0:08X}"
                    f"{0:08X}"
                    f"{0:08X}"
                    f"{len(name_bytes):08X}"
                    f"{0:08X}"
                ).encode("ascii")
            )
            payload.extend(name_bytes)
            while len(payload) % 4:
                payload.append(0)
            payload.extend(data)
            while len(payload) % 4:
                payload.append(0)
        return bytes(payload)
