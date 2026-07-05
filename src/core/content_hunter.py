from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path


SCAN_MODE_LIMITS = {
    "quick": 512 * 1024 * 1024,
    "full": None,
}
DEFAULT_BLOCK_SIZE = 8 * 1024 * 1024
OVERLAP_BYTES = 128
MAX_HITS_PER_TYPE = 200
CONTEXT_BYTES = 24

TEXT_EXTENSIONS = (
    ".nes",
    ".sfc",
    ".smc",
    ".gba",
    ".gb",
    ".gbc",
    ".md",
    ".gen",
    ".bin",
    ".zip",
    ".7z",
    ".iso",
    ".cue",
    ".pbp",
)
TEXT_TERMS = ("rom", "game", "games", "nes", "md", "gba", "retroarch")

BINARY_SIGNATURES: tuple[dict[str, object], ...] = (
    {
        "type": "zip_signature",
        "pattern": b"PK",
        "mode": "binary",
        "confidence": "media",
    },
    {
        "type": "nes_header",
        "pattern": b"NES\x1A",
        "mode": "binary",
        "confidence": "alta",
    },
    {
        "type": "png_header",
        "pattern": b"\x89PNG\r\n\x1a\n",
        "mode": "binary",
        "confidence": "alta",
    },
    {
        "type": "jpg_header",
        "pattern": b"\xFF\xD8\xFF",
        "mode": "binary",
        "confidence": "alta",
    },
    {
        "type": "wav_header",
        "pattern": b"RIFF",
        "mode": "binary",
        "confidence": "media",
    },
    {
        "type": "xml_header",
        "pattern": b"<?xml",
        "mode": "text_ci",
        "confidence": "alta",
    },
    {
        "type": "sqlite_header",
        "pattern": b"SQLite format 3\x00",
        "mode": "binary",
        "confidence": "alta",
    },
)


@dataclass(slots=True)
class ContentHit:
    offset: int
    detected_type: str
    context: str
    confidence: str

    @property
    def offset_hex(self) -> str:
        return f"0x{self.offset:08X}"


@dataclass(slots=True)
class ContentHunterReport:
    image_path: str
    scan_mode: str
    scan_limit_bytes: int | None
    analyzed_bytes: int
    hits: list[ContentHit]
    counts_by_type: dict[str, int]
    truncated_types: dict[str, int]


def hunt_content(
    image_path: str | Path,
    scan_mode: str = "quick",
    block_size: int = DEFAULT_BLOCK_SIZE,
) -> ContentHunterReport:
    resolved_path = Path(image_path).expanduser().resolve()
    if not resolved_path.exists():
        raise FileNotFoundError(f"No existe el archivo: {resolved_path}")
    if not resolved_path.is_file():
        raise ValueError(f"La ruta no apunta a un archivo: {resolved_path}")
    if scan_mode not in SCAN_MODE_LIMITS:
        raise ValueError(f"scan_mode no soportado: {scan_mode}")
    if block_size <= 0:
        raise ValueError("block_size debe ser mayor que cero.")

    file_size = resolved_path.stat().st_size
    scan_limit = SCAN_MODE_LIMITS[scan_mode]
    analyzed_bytes = min(file_size, scan_limit) if scan_limit is not None else file_size

    hits: list[ContentHit] = []
    seen_offsets: set[tuple[int, str]] = set()
    counts_by_type: Counter[str] = Counter()
    stored_counts: defaultdict[str, int] = defaultdict(int)
    truncated_types: defaultdict[str, int] = defaultdict(int)

    with resolved_path.open("rb") as source:
        chunk_start = 0
        while chunk_start < analyzed_bytes:
            primary_size = min(block_size, analyzed_bytes - chunk_start)
            read_size = min(primary_size + OVERLAP_BYTES, file_size - chunk_start)
            source.seek(chunk_start)
            blob = source.read(read_size)
            scan_end = chunk_start + primary_size

            for hit in _scan_chunk(blob, chunk_start, scan_end):
                key = (hit.offset, hit.detected_type)
                if key in seen_offsets:
                    continue
                seen_offsets.add(key)
                counts_by_type[hit.detected_type] += 1

                if stored_counts[hit.detected_type] >= MAX_HITS_PER_TYPE:
                    truncated_types[hit.detected_type] += 1
                    continue

                hits.append(hit)
                stored_counts[hit.detected_type] += 1

            chunk_start += primary_size

    hits.sort(key=lambda item: (item.offset, item.detected_type))
    return ContentHunterReport(
        image_path=str(resolved_path),
        scan_mode=scan_mode,
        scan_limit_bytes=scan_limit,
        analyzed_bytes=analyzed_bytes,
        hits=hits,
        counts_by_type=dict(sorted(counts_by_type.items())),
        truncated_types=dict(sorted(truncated_types.items())),
    )


def content_report_to_markdown(report: ContentHunterReport) -> str:
    lines = [
        "# Content Hunter Report",
        "",
        f"- Imagen: `{report.image_path}`",
        f"- Modo de escaneo: {report.scan_mode}",
        f"- Limite configurado: {report.scan_limit_bytes if report.scan_limit_bytes is not None else 'toda la imagen'}",
        f"- Bytes analizados: {report.analyzed_bytes}",
        "- Modo: solo lectura",
        "",
        "## Resumen por tipo",
    ]

    if report.counts_by_type:
        lines.extend(
            [
                "| Tipo | Coincidencias | Truncadas |",
                "| --- | ---: | ---: |",
            ]
        )
        for detected_type, count in report.counts_by_type.items():
            lines.append(
                f"| {detected_type} | {count} | {report.truncated_types.get(detected_type, 0)} |"
            )
    else:
        lines.append("No se detecto contenido con las firmas configuradas.")

    lines.extend(["", "## Hallazgos"])
    if report.hits:
        lines.extend(
            [
                "| Offset | Offset hex | Tipo detectado | Confianza | Contexto |",
                "| ---: | --- | --- | --- | --- |",
            ]
        )
        for hit in report.hits:
            lines.append(
                f"| {hit.offset} | `{hit.offset_hex}` | {hit.detected_type} | {hit.confidence} | `{hit.context}` |"
            )
    else:
        lines.append("Sin hallazgos almacenados.")

    return "\n".join(lines)


def _scan_chunk(blob: bytes, chunk_start: int, scan_end: int) -> list[ContentHit]:
    hits: list[ContentHit] = []
    lower_blob = blob.lower()

    for signature in BINARY_SIGNATURES:
        pattern = signature["pattern"]
        if not isinstance(pattern, bytes):
            continue

        mode = str(signature["mode"])
        search_blob = lower_blob if mode == "text_ci" else blob
        search_pattern = pattern.lower() if mode == "text_ci" else pattern

        for relative_offset in _find_all(search_blob, search_pattern):
            absolute_offset = chunk_start + relative_offset
            if absolute_offset >= scan_end:
                continue

            if signature["type"] == "wav_header":
                if not _looks_like_wav(blob, relative_offset):
                    continue
            elif signature["type"] == "zip_signature":
                if not _looks_like_zip(blob, relative_offset):
                    continue

            hits.append(
                ContentHit(
                    offset=absolute_offset,
                    detected_type=str(signature["type"]),
                    context=_build_context(blob, relative_offset),
                    confidence=str(signature["confidence"]),
                )
            )

    for extension in TEXT_EXTENSIONS:
        for relative_offset in _find_text_token_hits(lower_blob, extension.encode("ascii")):
            absolute_offset = chunk_start + relative_offset
            if absolute_offset >= scan_end:
                continue

            hits.append(
                ContentHit(
                    offset=absolute_offset,
                    detected_type=f"extension:{extension}",
                    context=_build_context(blob, relative_offset),
                    confidence=_extension_confidence(extension),
                )
            )

    for term in TEXT_TERMS:
        for relative_offset in _find_word_hits(lower_blob, term.encode("ascii")):
            absolute_offset = chunk_start + relative_offset
            if absolute_offset >= scan_end:
                continue

            hits.append(
                ContentHit(
                    offset=absolute_offset,
                    detected_type=f"text:{term}",
                    context=_build_context(blob, relative_offset),
                    confidence=_term_confidence(term),
                )
            )

    return hits


def _find_all(blob: bytes, pattern: bytes) -> list[int]:
    offsets: list[int] = []
    start = 0

    while True:
        position = blob.find(pattern, start)
        if position < 0:
            break
        offsets.append(position)
        start = position + 1

    return offsets


def _find_text_token_hits(blob: bytes, pattern: bytes) -> list[int]:
    hits: list[int] = []
    for position in _find_all(blob, pattern):
        if position == 0:
            continue

        prev_byte = blob[position - 1]
        next_index = position + len(pattern)
        next_byte = blob[next_index] if next_index < len(blob) else 0

        if not _is_filename_char(prev_byte):
            continue
        if next_byte and _is_filename_char(next_byte):
            continue

        hits.append(position)

    return hits


def _find_word_hits(blob: bytes, pattern: bytes) -> list[int]:
    hits: list[int] = []
    for position in _find_all(blob, pattern):
        prev_byte = blob[position - 1] if position > 0 else 0
        next_index = position + len(pattern)
        next_byte = blob[next_index] if next_index < len(blob) else 0

        if prev_byte and _is_alpha_numeric(prev_byte):
            continue
        if next_byte and _is_alpha_numeric(next_byte):
            continue

        hits.append(position)

    return hits


def _is_filename_char(value: int) -> bool:
    return (
        48 <= value <= 57
        or 65 <= value <= 90
        or 97 <= value <= 122
        or value in {45, 46, 95}
    )


def _is_alpha_numeric(value: int) -> bool:
    return 48 <= value <= 57 or 65 <= value <= 90 or 97 <= value <= 122


def _looks_like_zip(blob: bytes, relative_offset: int) -> bool:
    if relative_offset + 4 > len(blob):
        return False
    return blob[relative_offset:relative_offset + 4] in {b"PK\x03\x04", b"PK\x05\x06", b"PK\x07\x08"}


def _looks_like_wav(blob: bytes, relative_offset: int) -> bool:
    if relative_offset + 12 > len(blob):
        return False
    return blob[relative_offset + 8:relative_offset + 12] == b"WAVE"


def _build_context(blob: bytes, relative_offset: int) -> str:
    start = max(0, relative_offset - CONTEXT_BYTES)
    end = min(len(blob), relative_offset + CONTEXT_BYTES)
    excerpt = blob[start:end]
    chars: list[str] = []

    for value in excerpt:
        if 32 <= value < 127:
            chars.append(chr(value))
        else:
            chars.append(".")

    return "".join(chars).strip()[:120] or "-"


def _extension_confidence(extension: str) -> str:
    if extension in {".zip", ".7z", ".iso", ".cue", ".pbp", ".nes", ".sfc", ".smc", ".gba"}:
        return "media"
    return "baja"


def _term_confidence(term: str) -> str:
    if term == "retroarch":
        return "media"
    return "baja"
