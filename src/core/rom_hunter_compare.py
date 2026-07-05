from __future__ import annotations

from dataclasses import dataclass

from core.rom_hunter import FolderSummary, RomHunterReport


ROM_FOLDER_SCORES = {
    "roms": 10,
    "games": 10,
    "bios": 8,
    "save": 8,
    "saves": 8,
}
ROM_EXTENSION_SCORES = {
    ".nes": 7,
    ".gba": 7,
    ".gb": 7,
    ".gbc": 7,
    ".sfc": 7,
    ".smc": 7,
    ".md": 7,
    ".gen": 7,
    ".zip": 7,
    ".iso": 6,
    ".cue": 6,
    ".pbp": 6,
}
SYSTEM_FOLDER_SCORES = {
    "shader": 7,
    "settings": 7,
}
SYSTEM_PREFIX_SCORES = {
    "ui_": 8,
    "xml_": 8,
    "res_": 7,
}
SYSTEM_EXTENSION_SCORES = {
    ".xml": 5,
    ".glsl": 5,
    ".png": 5,
    ".jpg": 5,
    ".wav": 5,
}
DATA_FOLDER_SCORES = {
    "data": 5,
    "db": 5,
}
DATA_EXTENSION_SCORES = {
    ".db": 8,
    ".sqlite": 8,
}


@dataclass(slots=True)
class OffsetProfile:
    partition_offset: int
    partition_offset_hex: str
    extensions: list[str]
    roms_score: int
    system_ui_score: int
    data_score: int
    probable_role: str


@dataclass(slots=True)
class RomHunterComparison:
    report_a: RomHunterReport
    report_b: RomHunterReport
    unique_to_a: list[str]
    unique_to_b: list[str]
    common_paths: list[str]
    profile_a: OffsetProfile
    profile_b: OffsetProfile
    more_probable_roms_offset: str
    more_probable_system_offset: str


def compare_rom_hunter_reports(report_a: RomHunterReport, report_b: RomHunterReport) -> RomHunterComparison:
    paths_a = {folder.path for folder in report_a.folders_found}
    paths_b = {folder.path for folder in report_b.folders_found}

    profile_a = _build_profile(report_a)
    profile_b = _build_profile(report_b)

    return RomHunterComparison(
        report_a=report_a,
        report_b=report_b,
        unique_to_a=sorted(paths_a - paths_b),
        unique_to_b=sorted(paths_b - paths_a),
        common_paths=sorted(paths_a & paths_b),
        profile_a=profile_a,
        profile_b=profile_b,
        more_probable_roms_offset=_pick_more_probable_roms(profile_a, profile_b),
        more_probable_system_offset=_pick_more_probable_system(profile_a, profile_b),
    )


def rom_hunter_comparison_to_markdown(comparison: RomHunterComparison) -> str:
    lines = [
        "# Comparacion ROM Hunter",
        "",
        f"- Offset A: `{comparison.report_a.partition_offset_hex}`",
        f"- Offset B: `{comparison.report_b.partition_offset_hex}`",
        f"- Offset con mayor probabilidad de ROMs: {comparison.more_probable_roms_offset}",
        f"- Offset con mayor probabilidad de sistema/UI: {comparison.more_probable_system_offset}",
        "",
        "## Resumen por offset",
        "",
        "| Offset | Extensiones | Puntaje ROMs | Puntaje Sistema/UI | Puntaje Datos | Rol probable |",
        "| --- | --- | ---: | ---: | ---: | --- |",
        _profile_row(comparison.profile_a),
        _profile_row(comparison.profile_b),
        "",
        "## Carpetas comunes",
    ]

    if comparison.common_paths:
        for path in comparison.common_paths:
            lines.append(f"- `{path}`")
    else:
        lines.append("Sin carpetas comunes.")

    lines.extend(["", f"## Unicas de {comparison.report_a.partition_offset_hex}"])
    if comparison.unique_to_a:
        for path in comparison.unique_to_a:
            lines.append(f"- `{path}`")
    else:
        lines.append("Sin carpetas unicas.")

    lines.extend(["", f"## Unicas de {comparison.report_b.partition_offset_hex}"])
    if comparison.unique_to_b:
        for path in comparison.unique_to_b:
            lines.append(f"- `{path}`")
    else:
        lines.append("Sin carpetas unicas.")

    return "\n".join(lines)


def _build_profile(report: RomHunterReport) -> OffsetProfile:
    extensions = sorted({extension for folder in report.folders_found for extension in folder.extensions})
    roms_score, system_ui_score, data_score = _score_report(report)

    probable_role = _classify_role(roms_score, system_ui_score, data_score)

    return OffsetProfile(
        partition_offset=report.partition_offset,
        partition_offset_hex=report.partition_offset_hex,
        extensions=extensions,
        roms_score=roms_score,
        system_ui_score=system_ui_score,
        data_score=data_score,
        probable_role=probable_role,
    )


def _score_report(report: RomHunterReport) -> tuple[int, int, int]:
    roms_score = 0
    system_ui_score = 0
    data_score = 0

    for folder in report.folders_found:
        folder_name = folder.folder_name.lower()
        roms_score += ROM_FOLDER_SCORES.get(folder_name, 0)
        system_ui_score += SYSTEM_FOLDER_SCORES.get(folder_name, 0)
        data_score += DATA_FOLDER_SCORES.get(folder_name, 0)

        for prefix, score in SYSTEM_PREFIX_SCORES.items():
            if folder_name.startswith(prefix):
                system_ui_score += score

        for extension in folder.extensions:
            roms_score += ROM_EXTENSION_SCORES.get(extension, 0)
            system_ui_score += SYSTEM_EXTENSION_SCORES.get(extension, 0)
            data_score += DATA_EXTENSION_SCORES.get(extension, 0)

    return roms_score, system_ui_score, data_score


def _classify_role(roms_score: int, system_ui_score: int, data_score: int) -> str:
    scores = {
        "ROMs": roms_score,
        "Sistema/UI": system_ui_score,
        "Datos": data_score,
    }
    best_role = max(scores, key=scores.get)
    best_score = scores[best_role]

    if best_score <= 0:
        return "Desconocido"

    winners = [role for role, score in scores.items() if score == best_score]
    if len(winners) > 1:
        return "Desconocido"

    return best_role


def _pick_more_probable_roms(profile_a: OffsetProfile, profile_b: OffsetProfile) -> str:
    if profile_a.roms_score > profile_b.roms_score:
        return profile_a.partition_offset_hex
    if profile_b.roms_score > profile_a.roms_score:
        return profile_b.partition_offset_hex
    return "empate"


def _pick_more_probable_system(profile_a: OffsetProfile, profile_b: OffsetProfile) -> str:
    if profile_a.system_ui_score > profile_b.system_ui_score:
        return profile_a.partition_offset_hex
    if profile_b.system_ui_score > profile_a.system_ui_score:
        return profile_b.partition_offset_hex
    return "empate"


def _profile_row(profile: OffsetProfile) -> str:
    extensions = ", ".join(profile.extensions) if profile.extensions else "-"
    return (
        f"| `{profile.partition_offset_hex}` | {extensions} | "
        f"{profile.roms_score} | {profile.system_ui_score} | {profile.data_score} | {profile.probable_role} |"
    )
