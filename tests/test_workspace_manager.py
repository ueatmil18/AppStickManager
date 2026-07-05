from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from asm_core.workspace_manager import create_workspace, load_workspace


class WorkspaceManagerTests(unittest.TestCase):
    def test_creates_workspace_structure_and_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            image_path = root / "sample.img"
            image_path.write_bytes(b"\x00" * 1024)

            workspace = create_workspace(image_path, project_root=root)

            self.assertTrue(workspace.workspace_root.exists())
            self.assertTrue(workspace.cache_dir.exists())
            self.assertTrue(workspace.extracted_dir.exists())
            self.assertTrue(workspace.modified_dir.exists())
            self.assertTrue(workspace.reports_dir.exists())
            self.assertTrue(workspace.exports_dir.exists())
            self.assertTrue(workspace.metadata_path.exists())

            metadata = json.loads(workspace.metadata_path.read_text(encoding="utf-8"))
            self.assertEqual(metadata["original_image_path"], str(image_path.resolve()))
            self.assertEqual(metadata["project_name"], workspace.project_name)

            loaded = load_workspace(workspace.metadata_path, project_root=root)
            self.assertEqual(loaded.project_name, workspace.project_name)
            self.assertEqual(loaded.original_image_path, image_path.resolve())
