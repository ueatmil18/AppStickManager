from __future__ import annotations

from core.drives import DriveInfo


def is_removable_drive(drive: DriveInfo) -> bool:
    return drive.drive_type == 2 and bool(drive.device_id)
