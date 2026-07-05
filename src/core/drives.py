from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass


POWERSHELL_LIST_REMOVABLE = r"""
$drives = Get-CimInstance Win32_LogicalDisk |
    Where-Object { $_.DriveType -eq 2 } |
    Select-Object DeviceID, VolumeName, FileSystem, Size, FreeSpace, DriveType

if ($null -eq $drives) {
    '[]'
} else {
    $drives | ConvertTo-Json -Compress
}
"""


@dataclass(slots=True)
class DriveInfo:
    device_id: str
    volume_name: str
    file_system: str
    size_bytes: int
    free_bytes: int
    drive_type: int

    @property
    def size_label(self) -> str:
        return format_bytes(self.size_bytes)

    @property
    def free_label(self) -> str:
        return format_bytes(self.free_bytes)

    @property
    def status_label(self) -> str:
        return "Disponible" if self.size_bytes > 0 else "Sin medio"


def format_bytes(size: int) -> str:
    if size <= 0:
        return "-"

    units = ["B", "KB", "MB", "GB", "TB"]
    value = float(size)

    for unit in units:
        if value < 1024 or unit == units[-1]:
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} {unit}"
        value /= 1024

    return f"{size} B"


def list_removable_drives() -> list[DriveInfo]:
    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", POWERSHELL_LIST_REMOVABLE],
        capture_output=True,
        text=True,
        check=False,
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "No se pudieron consultar las unidades removibles.")

    payload = result.stdout.strip()
    if not payload:
        return []

    raw_items = json.loads(payload)
    if isinstance(raw_items, dict):
        raw_items = [raw_items]

    drives: list[DriveInfo] = []
    for item in raw_items:
        drives.append(
            DriveInfo(
                device_id=item.get("DeviceID", ""),
                volume_name=item.get("VolumeName") or "-",
                file_system=item.get("FileSystem") or "-",
                size_bytes=int(item.get("Size") or 0),
                free_bytes=int(item.get("FreeSpace") or 0),
                drive_type=int(item.get("DriveType") or 0),
            )
        )

    return sorted(drives, key=lambda drive: drive.device_id)
