from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from asm_core.filesystem_explorer import FileSystemEntry, open_filesystem_explorer
from asm_core.partition_hunter import PartitionCandidate, find_candidate_partitions


DEFAULT_VALIDATION_SCAN_BYTES = 512 * 1024 * 1024


@dataclass(slots=True)
class RootEntrySummary:
    name: str
    entry_type: str
    size_bytes: int


@dataclass(slots=True)
class CandidateValidationResult:
    candidate: PartitionCandidate
    opened: bool
    error: str | None
    root_entries: list[RootEntrySummary]


@dataclass(slots=True)
class FileSystemValidationReport:
    image_path: str
    scan_limit_bytes: int
    ext_candidates: list[PartitionCandidate]
    results: list[CandidateValidationResult]


def validate_ext_candidates(
    image_path: str | Path,
    scan_limit_bytes: int = DEFAULT_VALIDATION_SCAN_BYTES,
) -> FileSystemValidationReport:
    resolved_path = Path(image_path).expanduser().resolve()
    candidates = [
        candidate
        for candidate in find_candidate_partitions(resolved_path, max_scan_bytes=scan_limit_bytes)
        if candidate.filesystem_type in {"ext2", "ext3", "ext4"}
    ]

    results: list[CandidateValidationResult] = []
    for candidate in candidates:
        try:
            with open_filesystem_explorer(resolved_path, candidate) as explorer:
                root_entries = [
                    RootEntrySummary(
                        name=entry.name,
                        entry_type="directorio" if entry.is_directory else "archivo",
                        size_bytes=entry.size_bytes,
                    )
                    for entry in explorer.list_directory("/")
                ]
        except Exception as exc:
            results.append(
                CandidateValidationResult(
                    candidate=candidate,
                    opened=False,
                    error=str(exc),
                    root_entries=[],
                )
            )
            continue

        results.append(
            CandidateValidationResult(
                candidate=candidate,
                opened=True,
                error=None,
                root_entries=root_entries,
            )
        )

    return FileSystemValidationReport(
        image_path=str(resolved_path),
        scan_limit_bytes=scan_limit_bytes,
        ext_candidates=candidates,
        results=results,
    )


def validation_report_to_markdown(report: FileSystemValidationReport) -> str:
    lines = [
        "# Validacion de filesystem_explorer",
        "",
        f"- Imagen: `{report.image_path}`",
        f"- Limite de escaneo para candidatos: {report.scan_limit_bytes} bytes",
        "- Modo: solo lectura",
        "",
        "## Candidatos ext detectados",
    ]

    if not report.ext_candidates:
        lines.append("No se detectaron candidatos ext2/ext3/ext4 en el rango analizado.")
        return "\n".join(lines)

    lines.extend(
        [
            "| Tipo | Offset decimal | Offset hex | Tamano estimado | Confianza | Explicacion |",
            "| --- | ---: | --- | --- | --- | --- |",
        ]
    )
    for candidate in report.ext_candidates:
        lines.append(
            f"| {candidate.filesystem_type} | {candidate.offset} | `{candidate.offset_hex}` | "
            f"{candidate.estimated_size_label} | {candidate.confidence} | {candidate.explanation} |"
        )

    lines.extend(["", "## Resultado de apertura"])
    for result in report.results:
        lines.append("")
        lines.append(
            f"### {result.candidate.filesystem_type} en `{result.candidate.offset_hex}`"
        )
        lines.append(f"- Apertura: {'ok' if result.opened else 'error'}")
        if result.error:
            lines.append(f"- Error: {result.error}")
            continue

        if not result.root_entries:
            lines.append("- Directorio raiz vacio o sin entradas visibles.")
            continue

        lines.append("| Nombre | Tipo | Tamano |")
        lines.append("| --- | --- | ---: |")
        for entry in result.root_entries:
            lines.append(f"| {entry.name} | {entry.entry_type} | {entry.size_bytes} |")

    return "\n".join(lines)
