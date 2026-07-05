from __future__ import annotations

import sys
import unittest
from unittest.mock import patch
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.filesystem_explorer import FileSystemEntry
from core.rom_hunter import hunt_rom_folders, rom_hunter_report_to_markdown


class RomHunterTests(unittest.TestCase):
    def test_hunts_target_directories_and_aggregates_extensions(self) -> None:
        fake_explorer = _FakeExplorer(
            {
                "/": [
                    _dir("/roms"),
                    _dir("/config"),
                    _dir("/misc"),
                ],
                "/roms": [
                    _dir("/roms/nes"),
                    _file("/roms/readme.txt", 120),
                ],
                "/roms/nes": [
                    _file("/roms/nes/mario.nes", 4096),
                    _file("/roms/nes/zelda.zip", 8192),
                ],
                "/config": [
                    _file("/config/retroarch.cfg", 2048),
                    _dir("/config/shader"),
                ],
                "/config/shader": [
                    _file("/config/shader/crt.glslp", 512),
                ],
                "/misc": [
                    _dir("/misc/ui_m8"),
                ],
                "/misc/ui_m8": [
                    _file("/misc/ui_m8/layout.xml", 256),
                ],
            }
        )

        with patch("core.rom_hunter.open_filesystem_explorer", return_value=fake_explorer):
            report = hunt_rom_folders("dummy.img", 0x00C00000, "ext3")

        found_paths = {folder.path for folder in report.folders_found}
        self.assertEqual(found_paths, {"/config", "/config/shader", "/misc/ui_m8", "/roms", "/roms/nes"})

        roms = next(folder for folder in report.folders_found if folder.path == "/roms")
        self.assertEqual(roms.file_count, 3)
        self.assertEqual(roms.subdirectory_count, 1)
        self.assertEqual(roms.extensions, [".nes", ".txt", ".zip"])
        self.assertEqual(roms.estimated_total_size_bytes, 120 + 4096 + 8192)

        markdown = rom_hunter_report_to_markdown(report)
        self.assertIn("/roms", markdown)
        self.assertIn(".glslp", markdown)
        self.assertIn("Sin errores de exploracion.", markdown)


class _FakeExplorer:
    def __init__(self, tree: dict[str, list[FileSystemEntry]]) -> None:
        self.tree = tree

    def __enter__(self) -> _FakeExplorer:
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        return None

    def list_directory(self, path: str = "/") -> list[FileSystemEntry]:
        return list(self.tree.get(path, []))

    def close(self) -> None:
        return None


def _dir(path: str) -> FileSystemEntry:
    return FileSystemEntry(
        path=path,
        name=Path(path).name,
        inode_number=1,
        is_directory=True,
        size_bytes=1024,
        accessed_at=None,
        modified_at=None,
        changed_at=None,
        created_at=None,
    )


def _file(path: str, size: int) -> FileSystemEntry:
    return FileSystemEntry(
        path=path,
        name=Path(path).name,
        inode_number=2,
        is_directory=False,
        size_bytes=size,
        accessed_at=None,
        modified_at=None,
        changed_at=None,
        created_at=None,
    )


if __name__ == "__main__":
    unittest.main()
