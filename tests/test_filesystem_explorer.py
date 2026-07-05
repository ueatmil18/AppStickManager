from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.filesystem_explorer import ExtFileSystemExplorer, open_filesystem_explorer
from asm_core.partition_hunter import PartitionCandidate


class FileSystemExplorerTests(unittest.TestCase):
    def test_reads_simple_ext3_filesystem_without_mounting(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "simple_ext.img"
            image_path.write_bytes(self._build_simple_ext_image())

            candidate = PartitionCandidate(
                offset=4096,
                filesystem_type="ext3",
                estimated_size_bytes=64 * 1024,
                confidence="alta",
                explanation="imagen sintetica de prueba",
            )

            with open_filesystem_explorer(image_path, candidate) as explorer:
                self.assertIsInstance(explorer, ExtFileSystemExplorer)

                root_entries = explorer.list_directory("/")
                self.assertEqual([entry.name for entry in root_entries], ["hello.txt"])

                files = explorer.list_files("/")
                directories = explorer.list_directories("/")
                self.assertEqual([entry.name for entry in files], ["hello.txt"])
                self.assertEqual(directories, [])

                info = explorer.get_entry_info("/hello.txt")
                self.assertEqual(info.size_bytes, len(b"hello from ext\n"))
                self.assertFalse(info.is_directory)
                self.assertIsNotNone(info.modified_at)

                data = explorer.read_file("/hello.txt")
                self.assertEqual(data, b"hello from ext\n")

                export_path = Path(tmp_dir) / "out" / "hello.txt"
                exported = explorer.export_file("/hello.txt", export_path)
                self.assertEqual(exported.read_bytes(), b"hello from ext\n")

    def test_rejects_unsupported_filesystem_type(self) -> None:
        candidate = PartitionCandidate(
            offset=0,
            filesystem_type="fat32",
            estimated_size_bytes=None,
            confidence="media",
            explanation="no implementado aun",
        )

        with self.assertRaises(NotImplementedError):
            open_filesystem_explorer(__file__, candidate)

    @staticmethod
    def _build_simple_ext_image() -> bytes:
        fs_offset = 4096
        block_size = 1024
        total_blocks = 64
        total_size = fs_offset + (total_blocks * block_size)
        image = bytearray(total_size)

        FileSystemExplorerTests._write_superblock(image, fs_offset, total_blocks)
        FileSystemExplorerTests._write_group_descriptor(image, fs_offset)
        FileSystemExplorerTests._write_root_inode(image, fs_offset)
        FileSystemExplorerTests._write_file_inode(image, fs_offset)
        FileSystemExplorerTests._write_root_directory_block(image, fs_offset)
        FileSystemExplorerTests._write_file_block(image, fs_offset)
        return bytes(image)

    @staticmethod
    def _write_superblock(buffer: bytearray, fs_offset: int, total_blocks: int) -> None:
        superblock = fs_offset + 1024
        buffer[superblock + 0:superblock + 4] = (32).to_bytes(4, "little")
        buffer[superblock + 4:superblock + 8] = total_blocks.to_bytes(4, "little")
        buffer[superblock + 20:superblock + 24] = (1).to_bytes(4, "little")
        buffer[superblock + 24:superblock + 28] = (0).to_bytes(4, "little")
        buffer[superblock + 32:superblock + 36] = (8192).to_bytes(4, "little")
        buffer[superblock + 40:superblock + 44] = (32).to_bytes(4, "little")
        buffer[superblock + 56:superblock + 58] = b"\x53\xEF"
        buffer[superblock + 76:superblock + 80] = (1).to_bytes(4, "little")
        buffer[superblock + 84:superblock + 88] = (11).to_bytes(4, "little")
        buffer[superblock + 88:superblock + 90] = (128).to_bytes(2, "little")
        buffer[superblock + 92:superblock + 96] = (0x0004).to_bytes(4, "little")
        buffer[superblock + 254:superblock + 256] = (32).to_bytes(2, "little")

    @staticmethod
    def _write_group_descriptor(buffer: bytearray, fs_offset: int) -> None:
        group_desc = fs_offset + 2048
        buffer[group_desc + 8:group_desc + 12] = (5).to_bytes(4, "little")

    @staticmethod
    def _write_root_inode(buffer: bytearray, fs_offset: int) -> None:
        inode_offset = fs_offset + (5 * 1024) + 128
        FileSystemExplorerTests._write_inode_common(
            buffer=buffer,
            inode_offset=inode_offset,
            mode=0x41ED,
            size_bytes=1024,
            data_block=9,
            timestamp=1_700_000_000,
        )

    @staticmethod
    def _write_file_inode(buffer: bytearray, fs_offset: int) -> None:
        inode_offset = fs_offset + (5 * 1024) + (11 * 128)
        content = b"hello from ext\n"
        FileSystemExplorerTests._write_inode_common(
            buffer=buffer,
            inode_offset=inode_offset,
            mode=0x81A4,
            size_bytes=len(content),
            data_block=10,
            timestamp=1_700_000_010,
        )

    @staticmethod
    def _write_inode_common(
        buffer: bytearray,
        inode_offset: int,
        mode: int,
        size_bytes: int,
        data_block: int,
        timestamp: int,
    ) -> None:
        buffer[inode_offset + 0:inode_offset + 2] = mode.to_bytes(2, "little")
        buffer[inode_offset + 4:inode_offset + 8] = size_bytes.to_bytes(4, "little")
        buffer[inode_offset + 8:inode_offset + 12] = timestamp.to_bytes(4, "little")
        buffer[inode_offset + 12:inode_offset + 16] = timestamp.to_bytes(4, "little")
        buffer[inode_offset + 16:inode_offset + 20] = timestamp.to_bytes(4, "little")
        buffer[inode_offset + 28:inode_offset + 32] = (2).to_bytes(4, "little")
        buffer[inode_offset + 40:inode_offset + 44] = data_block.to_bytes(4, "little")

    @staticmethod
    def _write_root_directory_block(buffer: bytearray, fs_offset: int) -> None:
        block_offset = fs_offset + (9 * 1024)

        FileSystemExplorerTests._write_directory_entry(buffer, block_offset, 2, 12, 1, 2, ".")
        FileSystemExplorerTests._write_directory_entry(buffer, block_offset + 12, 2, 12, 2, 2, "..")
        remaining = 1024 - 24
        FileSystemExplorerTests._write_directory_entry(
            buffer,
            block_offset + 24,
            12,
            remaining,
            len("hello.txt"),
            1,
            "hello.txt",
        )

    @staticmethod
    def _write_directory_entry(
        buffer: bytearray,
        offset: int,
        inode_number: int,
        record_length: int,
        name_length: int,
        file_type: int,
        name: str,
    ) -> None:
        buffer[offset:offset + 4] = inode_number.to_bytes(4, "little")
        buffer[offset + 4:offset + 6] = record_length.to_bytes(2, "little")
        buffer[offset + 6] = name_length
        buffer[offset + 7] = file_type
        buffer[offset + 8:offset + 8 + name_length] = name.encode("utf-8")

    @staticmethod
    def _write_file_block(buffer: bytearray, fs_offset: int) -> None:
        block_offset = fs_offset + (10 * 1024)
        content = b"hello from ext\n"
        buffer[block_offset:block_offset + len(content)] = content


if __name__ == "__main__":
    unittest.main()
