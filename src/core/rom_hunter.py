from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from asm_core.filesystem_explorer import FileSystemEntry, open_filesystem_explorer
from asm_core.partition_hunter import PartitionCandidate


TARGET_DIRECTORY_NAMES = {
    "roms",
    "games",
    "game",
    "nes",
    "snes",
    "md",
    "genesis",
    "gba",
    "gb",
    "gbc",
    "mame",
    "ps1",
    "bios",
    "saves",
    "save",
    "retroarch",
    "config",
    "settings",
    "shader",
    "res",
    "wav",
    "xml",
    "ui",
}
TARGET_PREFIXES = ("res_", "xml_", "ui_")


@dataclass(slots=True)
class FolderSummary:
    path: str
    folder_name: str
    file_count: int
    subdirectory_count: int
    extensions: list[str]
    estimated_total_size_bytes: int


@dataclass(slots=True)
class RomHunterReport:
    image_path: str
    partition_offset: int
    partition_offset_hex: str
    filesystem_type: str
    folders_found: list[FolderSummary]
    errors: list[str]


@dataclass(slots=True)
class _DirectoryAggregate:
    file_count: int
    subdirectory_count: int
    extensions: set[str]
    estimated_total_size_bytes: int


def hunt_rom_folders(
    image_path: str | Path,
    partition_offset: int,
    filesystem_type: str,
) -> RomHunterReport:
    resolved_path = Path(image_path).expanduser().resolve()
    candidate = PartitionCandidate(
        offset=partition_offset,
        filesystem_type=filesystem_type,
        estimated_size_bytes=None,
        confidence="alta",
        explanation="candidato provisto para exploracion",
    )

    folders_found: list[FolderSummary] = []
    errors: list[str] = []

    with open_filesystem_explorer(resolved_path, candidate) as explorer:
        visited_paths: set[str] = set()
        _walk_directory(
            explorer=explorer,
            path="/",
            folders_found=folders_found,
            errors=errors,
            visited_paths=visited_paths,
        )

    folders_found.sort(key=lambda item: item.path)
    return RomHunterReport(
        image_path=str(resolved_path),
        partition_offset=partition_offset,
        partition_offset_hex=f"0x{partition_offset:08X}",
        filesystem_type=filesystem_type,
        folders_found=folders_found,
        errors=errors,
    )


def rom_hunter_report_to_markdown(report: RomHunterReport) -> str:
    lines = [
        "# ROM Hunter Report",
        "",
        f"- Imagen: `{report.image_path}`",
        f"- Offset: {report.partition_offset} (`{report.partition_offset_hex}`)",
        f"- Filesystem: {report.filesystem_type}",
        "- Modo: solo lectura",
        "",
        "## Carpetas encontradas",
    ]

    if not report.folders_found:
        lines.append("No se encontraron carpetas objetivo.")
    else:
        lines.extend(
            [
                "| Carpeta | Archivos | Subdirectorios | Extensiones | Tamano total estimado |",
                "| --- | ---: | ---: | --- | ---: |",
            ]
        )
        for folder in report.folders_found:
            extensions = ", ".join(folder.extensions) if folder.extensions else "-"
            lines.append(
                f"| `{folder.path}` | {folder.file_count} | {folder.subdirectory_count} | "
                f"{extensions} | {folder.estimated_total_size_bytes} |"
            )

    lines.extend(["", "## Errores"])
    if not report.errors:
        lines.append("Sin errores de exploracion.")
    else:
        for error in report.errors:
            lines.append(f"- {error}")

    return "\n".join(lines)


def _walk_directory(
    explorer,
    path: str,
    folders_found: list[FolderSummary],
    errors: list[str],
    visited_paths: set[str],
) -> _DirectoryAggregate:
    if path in visited_paths:
        return _DirectoryAggregate(0, 0, set(), 0)
    visited_paths.add(path)

    try:
        entries = explorer.list_directory(path)
    except Exception as exc:
        errors.append(f"{path}: {exc}")
        return _DirectoryAggregate(0, 0, set(), 0)

    aggregate = _DirectoryAggregate(
        file_count=0,
        subdirectory_count=0,
        extensions=set(),
        estimated_total_size_bytes=0,
    )

    for entry in entries:
        if entry.is_directory:
            aggregate.subdirectory_count += 1
            child_aggregate = _walk_directory(
                explorer=explorer,
                path=entry.path,
                folders_found=folders_found,
                errors=errors,
                visited_paths=visited_paths,
            )
            aggregate.file_count += child_aggregate.file_count
            aggregate.subdirectory_count += child_aggregate.subdirectory_count
            aggregate.extensions.update(child_aggregate.extensions)
            aggregate.estimated_total_size_bytes += child_aggregate.estimated_total_size_bytes
        else:
            aggregate.file_count += 1
            aggregate.estimated_total_size_bytes += max(entry.size_bytes, 0)
            extension = _normalized_extension(entry)
            if extension:
                aggregate.extensions.add(extension)

    folder_name = Path(path).name.lower() if path != "/" else ""
    if _is_target_folder_name(folder_name):
        folders_found.append(
            FolderSummary(
                path=path,
                folder_name=Path(path).name if path != "/" else "/",
                file_count=aggregate.file_count,
                subdirectory_count=aggregate.subdirectory_count,
                extensions=sorted(aggregate.extensions),
                estimated_total_size_bytes=aggregate.estimated_total_size_bytes,
            )
        )

    return aggregate


def _is_target_folder_name(folder_name: str) -> bool:
    if not folder_name:
        return False
    if folder_name in TARGET_DIRECTORY_NAMES:
        return True
    return folder_name.startswith(TARGET_PREFIXES)


def _normalized_extension(entry: FileSystemEntry) -> str | None:
    suffix = Path(entry.name).suffix.lower()
    if not suffix:
        return None
    return suffix
