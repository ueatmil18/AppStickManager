from __future__ import annotations

import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess

import flet as ft

from asm_core.app_logging import get_current_log_path
from asm_core.disk_inspector import (
    DiskInspectionReport,
    SignatureHit,
    disk_report_to_json,
    disk_report_to_markdown,
)
from asm_core.image import Image
from asm_core.image_info import ImageInfo, PartitionInfo
from asm_core.integrity_checker import verify_file_integrity
from asm_core.local_content_classifier import ClassifiedLocalContentEntry
from asm_core.local_content_classifier import (
    local_content_classification_to_json,
    local_content_classification_to_markdown,
)
from asm_core.local_header_explorer import DEFAULT_BLOCK_SIZE as LOCAL_HEADERS_BLOCK_SIZE
from asm_core.local_header_explorer import LocalHeaderEntry
from asm_core.local_header_explorer import local_header_report_to_json
from asm_core.workspace_manager import WorkspaceAnalysisResult, WorkspaceProject, create_workspace
from core.app_version import APP_NAME, APP_VERSION
from core.drives import DriveInfo, list_removable_drives


EXTRACTION_CONFIRM_THRESHOLD = 50


class MainView(ft.Container):
    def __init__(self, page: ft.Page) -> None:
        self.project_root = Path(__file__).resolve().parents[2]
        self.page = page
        self.current_image_path: Path | None = None
        self.current_image: Image | None = None
        self.current_image_info: ImageInfo | None = None
        self.current_inspection_report: DiskInspectionReport | None = None
        self.current_workspace: WorkspaceProject | None = None
        self.current_workspace_analysis: WorkspaceAnalysisResult | None = None
        self.local_entries_by_offset: dict[int, LocalHeaderEntry] = {}
        self.rom_entries: list[ClassifiedLocalContentEntry] = []
        self.filtered_rom_entries: list[ClassifiedLocalContentEntry] = []
        self.selected_rom_offsets: set[int] = set()
        self.pending_export_format: str | None = None
        self.pending_extraction_entries: list[LocalHeaderEntry] = []

        self.image_picker = ft.FilePicker(on_result=self.on_image_picked)
        self.report_save_picker = ft.FilePicker(on_result=self.on_report_save_picked)
        self.page.overlay.extend([self.image_picker, self.report_save_picker])
        self.confirm_dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Confirmar extraccion"),
            content=ft.Text(""),
            actions=[
                ft.TextButton("Cancelar", on_click=self.cancel_large_extraction),
                ft.ElevatedButton("Continuar", on_click=self.confirm_large_extraction),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self.page.overlay.append(self.confirm_dialog)

        self.status_text = ft.Text(size=14, color=ft.Colors.BLUE_GREY_700)
        self.error_text = ft.Text(color=ft.Colors.RED_700, visible=False)
        self.drives_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Unidad")),
                ft.DataColumn(ft.Text("Etiqueta")),
                ft.DataColumn(ft.Text("Sistema")),
                ft.DataColumn(ft.Text("Tamano")),
                ft.DataColumn(ft.Text("Libre")),
                ft.DataColumn(ft.Text("Estado")),
            ],
            rows=[],
            expand=True,
        )

        self.image_status_text = ft.Text(size=14, color=ft.Colors.BLUE_GREY_700)
        self.image_error_text = ft.Text(color=ft.Colors.RED_700, visible=False)
        self.image_path_text = ft.Text("-", selectable=True)
        self.image_size_text = ft.Text("-")
        self.image_sha_text = ft.Text("-", selectable=True)
        self.image_state_text = ft.Text("-")
        self.entropy_text = ft.Text("-")
        self.read_only_warning = ft.Text(
            "Advertencia: modo solo lectura",
            color=ft.Colors.ORANGE_800,
            weight=ft.FontWeight.W_600,
        )

        self.partitions_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("N")),
                ft.DataColumn(ft.Text("Nombre")),
                ft.DataColumn(ft.Text("Tipo")),
                ft.DataColumn(ft.Text("Inicio LBA")),
                ft.DataColumn(ft.Text("Tamano")),
            ],
            rows=[],
            expand=True,
        )
        self.signature_summary_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Firma")),
                ft.DataColumn(ft.Text("Coincidencias")),
                ft.DataColumn(ft.Text("Primeros offsets")),
            ],
            rows=[],
            expand=True,
        )
        self.signature_hits_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Firma")),
                ft.DataColumn(ft.Text("Offset")),
                ft.DataColumn(ft.Text("Offset hex")),
            ],
            rows=[],
            expand=True,
        )

        self.workspace_status_text = ft.Text(size=14, color=ft.Colors.BLUE_GREY_700)
        self.workspace_error_text = ft.Text(color=ft.Colors.RED_700, visible=False)
        self.workspace_original_image_text = ft.Text("-", selectable=True)
        self.workspace_path_text = ft.Text("-")
        self.workspace_rom_count_text = ft.Text("0")
        self.workspace_console_count_text = ft.Text("0")
        self.workspace_image_hash_text = ft.Text("-")
        self.workspace_reports_text = ft.Text("-")
        self.console_filter = ft.Dropdown(
            label="Consola",
            width=220,
            options=[ft.dropdown.Option("all", "Todas")],
            value="all",
            on_change=self.on_workspace_filter_changed,
        )
        self.search_filter = ft.TextField(
            label="Buscar por nombre",
            hint_text="Ej: mario, sonic, zelda",
            expand=True,
            on_change=self.on_workspace_filter_changed,
        )
        self.roms_table = ft.DataTable(
            show_checkbox_column=True,
            columns=[
                ft.DataColumn(ft.Text("Nombre")),
                ft.DataColumn(ft.Text("Consola")),
                ft.DataColumn(ft.Text("Tipo")),
                ft.DataColumn(ft.Text("Extension")),
                ft.DataColumn(ft.Text("Tamano")),
                ft.DataColumn(ft.Text("Offset")),
            ],
            rows=[],
            expand=True,
        )

        self.inspect_image_button = ft.ElevatedButton(
            "Inspeccionar imagen",
            icon=ft.Icons.MANAGE_SEARCH,
            on_click=self.inspect_image,
        )
        self.save_json_button = ft.OutlinedButton(
            "Guardar informe JSON",
            icon=ft.Icons.DATA_OBJECT,
            on_click=self.save_json_report,
            disabled=True,
        )
        self.save_markdown_button = ft.OutlinedButton(
            "Guardar informe Markdown",
            icon=ft.Icons.DESCRIPTION,
            on_click=self.save_markdown_report,
            disabled=True,
        )
        self.analyze_workspace_button = ft.ElevatedButton(
            "Analizar workspace",
            icon=ft.Icons.SEARCH,
            on_click=self.analyze_workspace,
            disabled=True,
        )
        self.extract_button = ft.ElevatedButton(
            "Extraer",
            icon=ft.Icons.DOWNLOAD,
            on_click=self.extract_selected_roms,
            disabled=True,
        )
        self.verify_button = ft.OutlinedButton(
            "Verificar",
            icon=ft.Icons.VERIFIED,
            on_click=self.verify_selected_roms,
            disabled=True,
        )
        self.export_button = ft.OutlinedButton(
            "Exportar",
            icon=ft.Icons.ARCHIVE,
            on_click=self.export_selected_roms,
            disabled=True,
        )
        self.open_workspace_button = ft.OutlinedButton(
            "Abrir carpeta del workspace",
            icon=ft.Icons.FOLDER_OPEN,
            on_click=self.open_workspace_folder,
            disabled=True,
        )
        self.open_exports_button = ft.OutlinedButton(
            "Abrir carpeta exports",
            icon=ft.Icons.FOLDER_ZIP,
            on_click=self.open_exports_folder,
            disabled=True,
        )
        self.open_log_button = ft.OutlinedButton(
            "Ver log actual",
            icon=ft.Icons.RECEIPT_LONG,
            on_click=self.open_current_log,
        )

        tabs = ft.Tabs(
            expand=True,
            tabs=[
                ft.Tab(text="Imagen", content=self._build_image_tab()),
                ft.Tab(text="Workspace", content=self._build_workspace_tab()),
            ],
        )

        content = ft.Column(
            controls=[
                ft.Text(f"{APP_NAME} {APP_VERSION}", size=28, weight=ft.FontWeight.BOLD),
                ft.Text(
                    "Analisis seguro de imagenes de Game Stick con workspace, extraccion controlada e integridad verificable.",
                    size=15,
                    color=ft.Colors.BLUE_GREY_600,
                ),
                tabs,
            ],
            spacing=18,
            expand=True,
        )

        super().__init__(content=content, expand=True)
        self.load_drives()
        sample_image = self.project_root / "imagenes" / "MIIAMGEN.img"
        if sample_image.exists():
            self.image_status_text.value = f"Imagen de ejemplo disponible: {sample_image}"
            self.workspace_status_text.value = "Seleccione una imagen para crear o abrir un workspace."
        else:
            self.image_status_text.value = "Seleccione una imagen .img para analizar."
            self.workspace_status_text.value = "Workspace inactivo hasta seleccionar una imagen."

    def _build_image_tab(self) -> ft.Control:
        refresh_button = ft.ElevatedButton(
            "Actualizar unidades",
            icon=ft.Icons.REFRESH,
            on_click=self.refresh_drives,
        )
        select_image_button = ft.ElevatedButton(
            "Seleccionar .img",
            icon=ft.Icons.UPLOAD_FILE,
            on_click=self.pick_image,
        )

        return ft.Container(
            padding=ft.padding.only(top=8),
            content=ft.Column(
                controls=[
                    ft.ResponsiveRow(
                        controls=[
                            ft.Container(
                                col={"sm": 12, "lg": 5},
                                content=ft.Column(
                                    controls=[
                                        ft.Row(
                                            controls=[refresh_button, self.status_text],
                                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                        ),
                                        self.error_text,
                                        self._data_panel(self.drives_table),
                                    ],
                                    spacing=12,
                                ),
                            ),
                            ft.Container(
                                col={"sm": 12, "lg": 7},
                                content=ft.Column(
                                    controls=[
                                        ft.Row(
                                            controls=[select_image_button, self.inspect_image_button],
                                            wrap=True,
                                        ),
                                        ft.Row(
                                            controls=[self.save_json_button, self.save_markdown_button],
                                            wrap=True,
                                        ),
                                        self.image_status_text,
                                        self.image_error_text,
                                        self.read_only_warning,
                                        self._info_row("Ruta", self.image_path_text),
                                        self._info_row("Tamano", self.image_size_text),
                                        self._info_row("SHA256", self.image_sha_text),
                                        self._info_row("Estado", self.image_state_text),
                                        self._info_row("Entropia", self.entropy_text),
                                        ft.Text("Particiones detectadas", weight=ft.FontWeight.W_600),
                                        self._data_panel(self.partitions_table),
                                        ft.Text("Resumen por tipo de firma", weight=ft.FontWeight.W_600),
                                        self._data_panel(self.signature_summary_table),
                                        ft.Text("Firmas detectadas", weight=ft.FontWeight.W_600),
                                        self._data_panel(self.signature_hits_table),
                                    ],
                                    spacing=12,
                                ),
                            ),
                        ]
                    ),
                ],
                spacing=16,
                scroll=ft.ScrollMode.AUTO,
            ),
        )

    def _build_workspace_tab(self) -> ft.Control:
        return ft.Container(
            padding=ft.padding.only(top=8),
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            self.analyze_workspace_button,
                            self.extract_button,
                            self.verify_button,
                            self.export_button,
                        ],
                        wrap=True,
                    ),
                    ft.Row(
                        controls=[
                            self.open_workspace_button,
                            self.open_exports_button,
                            self.open_log_button,
                        ],
                        wrap=True,
                    ),
                    self.workspace_status_text,
                    self.workspace_error_text,
                    self._info_row("Imagen", self.workspace_original_image_text),
                    self._info_row("Workspace", self.workspace_path_text),
                    self._info_row("Hash imagen", self.workspace_image_hash_text),
                    self._info_row("Informes", self.workspace_reports_text),
                    ft.Row(
                        controls=[
                            ft.Container(content=ft.Text("ROMs encontradas", weight=ft.FontWeight.W_600), width=140),
                            self.workspace_rom_count_text,
                            ft.Container(content=ft.Text("Consolas", weight=ft.FontWeight.W_600), width=80),
                            self.workspace_console_count_text,
                        ],
                        wrap=True,
                    ),
                    ft.Row(
                        controls=[self.console_filter, self.search_filter],
                        wrap=True,
                    ),
                    self._data_panel(self.roms_table),
                ],
                spacing=12,
                scroll=ft.ScrollMode.AUTO,
            ),
        )

    def refresh_drives(self, _: ft.ControlEvent) -> None:
        self.load_drives()

    def pick_image(self, _: ft.ControlEvent) -> None:
        self.image_picker.pick_files(
            allow_multiple=False,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["img"],
            dialog_title="Seleccionar imagen .img",
        )

    def on_image_picked(self, event: ft.FilePickerResultEvent) -> None:
        if not event.files:
            return
        self.load_image_info(event.files[0].path)

    def inspect_image(self, _: ft.ControlEvent) -> None:
        if self.current_image is None:
            self._set_image_error("Seleccione primero una imagen .img.")
            self.page.update()
            return

        self.image_status_text.value = "Inspeccionando imagen en modo solo lectura..."
        self.image_error_text.visible = False
        self.page.update()

        try:
            report = self.current_image.inspect()
        except Exception as exc:
            self._clear_inspection_info()
            self.image_status_text.value = "No fue posible inspeccionar la imagen."
            self._set_image_error(self._format_user_error("inspeccionar la imagen", exc))
            self.page.update()
            return

        self._apply_inspection_report(report)
        self.image_status_text.value = "Inspeccion completada en modo solo lectura."
        self.page.update()

    def analyze_workspace(self, _: ft.ControlEvent) -> None:
        if self.current_workspace is None or self.current_image is None:
            self._set_workspace_error("Primero seleccione una imagen para crear el workspace.")
            self.page.update()
            return

        self.workspace_status_text.value = "Analizando contenido local PK0304 en toda la imagen..."
        self.workspace_error_text.visible = False
        self.page.update()

        try:
            local_headers = self.current_image.local_headers()
            classification = self.current_image.roms(
                ranges=[(local_headers.start_offset, local_headers.end_offset)],
                block_size=LOCAL_HEADERS_BLOCK_SIZE,
            )
            analysis = self._store_workspace_analysis(local_headers, classification)
            info_with_hash = self.current_image.info(include_sha256=True)
        except Exception as exc:
            self.workspace_status_text.value = "No fue posible analizar el workspace."
            self._set_workspace_error(self._format_user_error("analizar el workspace", exc))
            self.page.update()
            return

        self.current_workspace_analysis = analysis
        self.workspace_image_hash_text.value = info_with_hash.sha256 or "-"
        self._apply_workspace_analysis(analysis)
        self.workspace_status_text.value = "Analisis del workspace completado. Puede filtrar, extraer y verificar ROMs."
        self.page.update()

    def extract_selected_roms(self, _: ft.ControlEvent) -> None:
        entries = self._get_selected_local_entries()
        if self.current_workspace is None or self.current_image_path is None or not entries:
            self._set_workspace_error("Seleccione al menos una ROM para extraer.")
            return

        if len(entries) > EXTRACTION_CONFIRM_THRESHOLD:
            self.pending_extraction_entries = entries
            self.confirm_dialog.content = ft.Text(
                f"Se seleccionaron {len(entries)} ROMs. El limite recomendado por operacion es "
                f"{EXTRACTION_CONFIRM_THRESHOLD}. La imagen original seguira intacta. ¿Desea continuar?"
            )
            self.confirm_dialog.open = True
            self.page.update()
            return

        self._run_extraction(entries)

    def confirm_large_extraction(self, _: ft.ControlEvent) -> None:
        entries = list(self.pending_extraction_entries)
        self.pending_extraction_entries = []
        self.confirm_dialog.open = False
        self.page.update()
        if entries:
            self._run_extraction(entries)

    def cancel_large_extraction(self, _: ft.ControlEvent) -> None:
        self.pending_extraction_entries = []
        self.confirm_dialog.open = False
        self.workspace_status_text.value = "Extraccion cancelada por el usuario."
        self.page.update()

    def _run_extraction(self, entries: list[LocalHeaderEntry]) -> None:
        assert self.current_workspace is not None
        assert self.current_image is not None

        self.workspace_status_text.value = "Extrayendo ROMs seleccionadas al workspace..."
        self.workspace_error_text.visible = False
        self.page.update()

        results = [
            self.current_image.extract(entry.name, self.current_workspace.extracted_dir)
            for entry in entries
        ]
        verified_count = sum(1 for result in results if result.verified)
        error_count = sum(1 for result in results if result.error)
        self.workspace_status_text.value = (
            f"Extraccion completada: {verified_count}/{len(results)} verificadas, "
            f"{error_count} con error o advertencia."
        )
        if error_count:
            self._set_workspace_error(
                "Revise el log actual o vuelva a verificar los archivos con error."
            )
        self.page.update()

    def export_selected_roms(self, _: ft.ControlEvent) -> None:
        if self.current_workspace is None:
            self._set_workspace_error("No hay workspace activo.")
            return

        relative_paths = self._get_selected_relative_paths()
        if not relative_paths:
            self._set_workspace_error("Seleccione al menos una ROM para exportar.")
            return

        missing = [
            relative_path
            for relative_path in relative_paths
            if not (self.current_workspace.extracted_dir / relative_path).exists()
        ]
        if missing:
            self._set_workspace_error(
                "Primero extraiga las ROMs seleccionadas al workspace antes de exportarlas."
            )
            return

        exported_paths: list[Path] = []
        for relative_path in relative_paths:
            source_path = self.current_workspace.extracted_dir / relative_path
            destination_path = self.current_workspace.exports_dir / relative_path
            destination_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_path, destination_path)
            exported_paths.append(destination_path)
        self.workspace_status_text.value = f"Exportacion completada: {len(exported_paths)} archivos copiados a exports."
        self.workspace_error_text.visible = False
        self.page.update()

    def open_workspace_folder(self, _: ft.ControlEvent) -> None:
        if self.current_workspace is None:
            self._set_workspace_error("No hay workspace activo para abrir.")
            return
        self._open_path(self.current_workspace.workspace_root, "abrir la carpeta del workspace")

    def open_exports_folder(self, _: ft.ControlEvent) -> None:
        if self.current_workspace is None:
            self._set_workspace_error("No hay carpeta exports asociada a un workspace activo.")
            return
        self._open_path(self.current_workspace.exports_dir, "abrir la carpeta exports")

    def open_current_log(self, _: ft.ControlEvent) -> None:
        log_path = get_current_log_path(self.project_root, ensure_exists=True)
        self._open_path(log_path, "abrir el log actual")

    def verify_selected_roms(self, _: ft.ControlEvent) -> None:
        if self.current_workspace is None:
            self._set_workspace_error("No hay workspace activo.")
            return

        entries = self._get_selected_local_entries()
        if not entries:
            if self.current_image is None:
                self._set_workspace_error("No hay imagen cargada para verificar.")
                return
            info_with_hash = self.current_image.info(include_sha256=True)
            self.workspace_image_hash_text.value = info_with_hash.sha256 or "-"
            self.workspace_status_text.value = "Integridad de la imagen original recalculada en modo solo lectura."
            self.workspace_error_text.visible = False
            self.page.update()
            return

        verified_count = 0
        errors: list[str] = []
        for entry in entries:
            target_path = self.current_workspace.extracted_dir / self._safe_relative_path(entry.name)
            if not target_path.exists():
                errors.append(f"No extraida: {entry.name}")
                continue
            result = verify_file_integrity(
                target_path,
                expected_crc32=entry.crc32,
                expected_size_bytes=entry.uncompressed_size_bytes,
                project_root=self.project_root,
            )
            if result.verified:
                verified_count += 1
            else:
                errors.append(f"{entry.name}: {'; '.join(result.errors)}")

        self.workspace_status_text.value = f"Verificacion completada: {verified_count}/{len(entries)} ROMs validas."
        if errors:
            self.workspace_error_text.value = " | ".join(errors[:5])
            self.workspace_error_text.visible = True
        else:
            self.workspace_error_text.visible = False
        self.page.update()

    def on_workspace_filter_changed(self, _: ft.ControlEvent) -> None:
        self._refresh_rom_table()
        self.page.update()

    def save_json_report(self, _: ft.ControlEvent) -> None:
        self._start_report_save("json")

    def save_markdown_report(self, _: ft.ControlEvent) -> None:
        self._start_report_save("md")

    def on_report_save_picked(self, event: ft.FilePickerResultEvent) -> None:
        if not event.path or not self.current_inspection_report or not self.pending_export_format:
            return

        destination = Path(event.path)

        try:
            if self.pending_export_format == "json":
                destination.write_text(disk_report_to_json(self.current_inspection_report), encoding="utf-8")
            elif self.pending_export_format == "md":
                destination.write_text(disk_report_to_markdown(self.current_inspection_report), encoding="utf-8")
            else:
                raise ValueError("Formato de exportacion no soportado.")
        except Exception as exc:
            self._show_snack_bar(f"No fue posible guardar el informe: {exc}", ft.Colors.RED_700)
            return
        finally:
            self.pending_export_format = None

        self._show_snack_bar(f"Informe guardado: {destination}", ft.Colors.GREEN_700)

    def load_drives(self) -> None:
        try:
            drives = list_removable_drives()
        except Exception as exc:
            self.drives_table.rows = []
            self.status_text.value = "No fue posible leer las unidades."
            self.error_text.value = str(exc)
            self.error_text.visible = True
            self.page.update()
            return

        self.drives_table.rows = [self._build_row(drive) for drive in drives]
        self.status_text.value = self._status_message(drives)
        self.error_text.visible = False
        self.page.update()

    def load_image_info(self, image_path: str | Path) -> None:
        self.image_status_text.value = "Analizando imagen..."
        self.image_error_text.visible = False
        self.workspace_error_text.visible = False
        self.page.update()

        try:
            image = Image.open(image_path)
            info = image.info()
            workspace = create_workspace(image_path, project_root=self.project_root)
        except Exception as exc:
            self.current_image_path = None
            self.current_image = None
            self.current_image_info = None
            self.current_workspace = None
            self._clear_image_info()
            self._clear_inspection_info()
            self._clear_workspace_info()
            self.image_status_text.value = "No fue posible analizar la imagen."
            self._set_image_error(self._format_user_error("analizar la imagen", exc))
            self.page.update()
            return

        self.current_image_path = Path(info.path)
        self.current_image = image
        self.current_image_info = info
        self.current_workspace = workspace
        self._apply_image_info(info)
        self._clear_inspection_info()
        self._apply_workspace(workspace)
        self.image_status_text.value = "Imagen analizada en modo solo lectura."
        self.workspace_status_text.value = "Workspace listo. Ejecute 'Analizar workspace' para indexar ROMs."
        self.page.update()

    def _apply_workspace(self, workspace: WorkspaceProject) -> None:
        self.current_workspace_analysis = None
        self.local_entries_by_offset = {}
        self.rom_entries = []
        self.filtered_rom_entries = []
        self.selected_rom_offsets = set()
        self.workspace_original_image_text.value = str(workspace.original_image_path)
        self.workspace_path_text.value = str(workspace.workspace_root)
        self.workspace_rom_count_text.value = "0"
        self.workspace_console_count_text.value = "0"
        self.workspace_image_hash_text.value = "-"
        self.workspace_reports_text.value = str(workspace.reports_dir)
        self.console_filter.options = [ft.dropdown.Option("all", "Todas")]
        self.console_filter.value = "all"
        self.search_filter.value = ""
        self.analyze_workspace_button.disabled = False
        self.open_workspace_button.disabled = False
        self.open_exports_button.disabled = False
        self.open_log_button.disabled = False
        self.extract_button.disabled = True
        self.verify_button.disabled = False
        self.export_button.disabled = True
        self.roms_table.rows = []

    def _clear_workspace_info(self) -> None:
        self.current_workspace_analysis = None
        self.local_entries_by_offset = {}
        self.rom_entries = []
        self.filtered_rom_entries = []
        self.selected_rom_offsets = set()
        self.workspace_original_image_text.value = "-"
        self.workspace_path_text.value = "-"
        self.workspace_rom_count_text.value = "0"
        self.workspace_console_count_text.value = "0"
        self.workspace_image_hash_text.value = "-"
        self.workspace_reports_text.value = "-"
        self.console_filter.options = [ft.dropdown.Option("all", "Todas")]
        self.console_filter.value = "all"
        self.search_filter.value = ""
        self.analyze_workspace_button.disabled = True
        self.open_workspace_button.disabled = True
        self.open_exports_button.disabled = True
        self.open_log_button.disabled = False
        self.extract_button.disabled = True
        self.verify_button.disabled = True
        self.export_button.disabled = True
        self.roms_table.rows = []

    def _store_workspace_analysis(
        self,
        local_headers,
        classification,
    ) -> WorkspaceAnalysisResult:
        assert self.current_workspace is not None

        local_header_report_path = self.current_workspace.reports_dir / "local_headers_range_1.json"
        local_header_report_path.write_text(local_header_report_to_json(local_headers), encoding="utf-8")

        classification_markdown_path = self.current_workspace.reports_dir / "local_content_classification.md"
        classification_markdown_path.write_text(
            local_content_classification_to_markdown(classification),
            encoding="utf-8",
        )

        classification_json_path = self.current_workspace.reports_dir / "local_content_classification.json"
        classification_json_path.write_text(
            local_content_classification_to_json(classification),
            encoding="utf-8",
        )

        return WorkspaceAnalysisResult(
            local_header_reports=[local_headers],
            classification_report=classification,
            local_header_report_paths=[local_header_report_path],
            classification_markdown_path=classification_markdown_path,
            classification_json_path=classification_json_path,
        )

    def _apply_workspace_analysis(self, analysis: WorkspaceAnalysisResult) -> None:
        self.local_entries_by_offset = {
            entry.offset: entry
            for report in analysis.local_header_reports
            for entry in report.entries
        }
        self.rom_entries = [
            entry
            for entry in analysis.classification_report.classified_entries
            if entry.content_type == "rom"
        ]
        consoles = sorted({entry.console_probable for entry in self.rom_entries})
        self.console_filter.options = [ft.dropdown.Option("all", "Todas")] + [
            ft.dropdown.Option(console, console) for console in consoles
        ]
        self.console_filter.value = "all"
        self.selected_rom_offsets = set()
        self.workspace_rom_count_text.value = str(len(self.rom_entries))
        self.workspace_console_count_text.value = str(len(consoles))
        self.workspace_reports_text.value = str(analysis.classification_markdown_path)
        self.extract_button.disabled = False
        self.export_button.disabled = False
        self.verify_button.disabled = False
        self._refresh_rom_table()

    def _refresh_rom_table(self) -> None:
        console_value = self.console_filter.value or "all"
        query = (self.search_filter.value or "").strip().lower()

        filtered = []
        for entry in self.rom_entries:
            if console_value != "all" and entry.console_probable != console_value:
                continue
            if query and query not in entry.name.lower():
                continue
            filtered.append(entry)

        self.filtered_rom_entries = filtered
        self.roms_table.rows = [self._build_rom_row(entry) for entry in filtered[:600]]

    def _build_rom_row(self, entry: ClassifiedLocalContentEntry) -> ft.DataRow:
        row = ft.DataRow(
            selected=entry.offset in self.selected_rom_offsets,
            cells=[
                ft.DataCell(ft.Text(entry.name)),
                ft.DataCell(ft.Text(entry.console_probable)),
                ft.DataCell(ft.Text(entry.content_type)),
                ft.DataCell(ft.Text(entry.extension)),
                ft.DataCell(ft.Text(self._format_bytes(entry.size_bytes))),
                ft.DataCell(ft.Text(entry.offset_hex)),
            ],
        )
        row.on_select_changed = lambda event, rom_offset=entry.offset: self._toggle_rom_selection(rom_offset)
        return row

    def _toggle_rom_selection(self, offset: int) -> None:
        if offset in self.selected_rom_offsets:
            self.selected_rom_offsets.remove(offset)
        else:
            self.selected_rom_offsets.add(offset)

    def _get_selected_local_entries(self) -> list[LocalHeaderEntry]:
        return [
            self.local_entries_by_offset[offset]
            for offset in sorted(self.selected_rom_offsets)
            if offset in self.local_entries_by_offset
        ]

    def _get_selected_relative_paths(self) -> list[str]:
        return [self._safe_relative_path(entry.name) for entry in self._get_selected_local_entries()]

    def _safe_relative_path(self, entry_name: str) -> str:
        parts = [part for part in PurePosixPath(entry_name).parts if part not in {"..", ".", ""}]
        if not parts:
            return "sin_nombre.bin"
        return str(Path(*parts))

    def _start_report_save(self, extension: str) -> None:
        if not self.current_inspection_report or not self.current_image_path:
            self.image_error_text.value = "Primero ejecute la inspeccion de la imagen."
            self.image_error_text.visible = True
            self.page.update()
            return

        self.pending_export_format = extension
        default_name = f"{self.current_image_path.stem}_disk_inspector.{extension}"
        self.report_save_picker.save_file(
            dialog_title="Guardar informe",
            file_name=default_name,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=[extension],
        )

    def _build_row(self, drive: DriveInfo) -> ft.DataRow:
        return ft.DataRow(
            cells=[
                ft.DataCell(ft.Text(drive.device_id)),
                ft.DataCell(ft.Text(drive.volume_name)),
                ft.DataCell(ft.Text(drive.file_system)),
                ft.DataCell(ft.Text(drive.size_label)),
                ft.DataCell(ft.Text(drive.free_label)),
                ft.DataCell(ft.Text(drive.status_label)),
            ]
        )

    @staticmethod
    def _status_message(drives: list[DriveInfo]) -> str:
        count = len(drives)
        if count == 0:
            return "No se detectaron unidades removibles."
        if count == 1:
            return "1 unidad removible detectada."
        return f"{count} unidades removibles detectadas."

    def _apply_image_info(self, info: ImageInfo) -> None:
        self.image_path_text.value = info.path
        self.image_size_text.value = f"{info.file_size_gb:.2f} GB"
        self.image_sha_text.value = info.sha256 or "No calculado"
        self.image_state_text.value = info.status
        self.entropy_text.value = "-"
        self.partitions_table.rows = [self._build_partition_row(partition) for partition in info.partitions]
        self.image_error_text.visible = False

    def _clear_image_info(self) -> None:
        self.image_path_text.value = "-"
        self.image_size_text.value = "-"
        self.image_sha_text.value = "-"
        self.image_state_text.value = "-"
        self.entropy_text.value = "-"
        self.partitions_table.rows = []

    def _apply_inspection_report(self, report: DiskInspectionReport) -> None:
        self.current_inspection_report = report
        self.entropy_text.value = f"{report.entropy_bits_per_byte:.6f} bits/byte"
        self.signature_summary_table.rows = self._build_signature_summary_rows(report)
        self.signature_hits_table.rows = self._build_signature_hit_rows(report.signatures_found)
        self.save_json_button.disabled = False
        self.save_markdown_button.disabled = False
        self.image_error_text.visible = False

    def _clear_inspection_info(self) -> None:
        self.current_inspection_report = None
        self.entropy_text.value = "-"
        self.signature_summary_table.rows = []
        self.signature_hits_table.rows = []
        self.save_json_button.disabled = True
        self.save_markdown_button.disabled = True

    def _build_partition_row(self, partition: PartitionInfo) -> ft.DataRow:
        return ft.DataRow(
            cells=[
                ft.DataCell(ft.Text(str(partition.index))),
                ft.DataCell(ft.Text(partition.label)),
                ft.DataCell(ft.Text(partition.kind)),
                ft.DataCell(ft.Text(str(partition.start_lba))),
                ft.DataCell(ft.Text(partition.size_label)),
            ]
        )

    def _build_signature_summary_rows(self, report: DiskInspectionReport) -> list[ft.DataRow]:
        grouped: dict[str, list[SignatureHit]] = {}
        for hit in report.signatures_found:
            grouped.setdefault(hit.name, []).append(hit)

        rows: list[ft.DataRow] = []
        for name in sorted(grouped):
            hits = grouped[name]
            first_offsets = ", ".join(f"{hit.offset} ({hit.offset_hex})" for hit in hits[:3])
            rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(name)),
                        ft.DataCell(ft.Text(str(len(hits)))),
                        ft.DataCell(ft.Text(first_offsets or "-")),
                    ]
                )
            )

        return rows

    def _build_signature_hit_rows(self, hits: list[SignatureHit]) -> list[ft.DataRow]:
        return [
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(hit.name)),
                    ft.DataCell(ft.Text(str(hit.offset))),
                    ft.DataCell(ft.Text(hit.offset_hex)),
                ]
            )
            for hit in hits
        ]

    def _data_panel(self, content: ft.Control) -> ft.Container:
        return ft.Container(
            content=content,
            border=ft.border.all(1, ft.Colors.BLUE_GREY_100),
            border_radius=12,
            padding=16,
        )

    def _info_row(self, label: str, value_control: ft.Control) -> ft.Row:
        return ft.Row(
            controls=[
                ft.Container(content=ft.Text(label, weight=ft.FontWeight.W_600), width=120),
                ft.Container(content=value_control, expand=True),
            ],
            vertical_alignment=ft.CrossAxisAlignment.START,
        )

    def _set_workspace_error(self, message: str) -> None:
        self.workspace_error_text.value = message
        self.workspace_error_text.visible = True
        self.page.update()

    def _set_image_error(self, message: str) -> None:
        self.image_error_text.value = message
        self.image_error_text.visible = True
        self.page.update()

    def _format_user_error(self, action: str, exc: Exception) -> str:
        details = str(exc).strip()
        if not details:
            details = type(exc).__name__
        return f"No fue posible {action}. Detalle: {details}"

    def _open_path(self, path: Path, action_label: str) -> None:
        try:
            if os.name == "nt":
                os.startfile(str(path))  # type: ignore[attr-defined]
            else:
                subprocess.run(["xdg-open", str(path)], check=True)
        except Exception as exc:
            self._set_workspace_error(self._format_user_error(action_label, exc))

    def _show_snack_bar(self, message: str, bgcolor: str) -> None:
        self.page.snack_bar = ft.SnackBar(ft.Text(message), bgcolor=bgcolor)
        self.page.snack_bar.open = True
        self.page.update()

    @staticmethod
    def _format_bytes(size_bytes: int) -> str:
        if size_bytes >= 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.2f} MB"
        if size_bytes >= 1024:
            return f"{size_bytes / 1024:.2f} KB"
        return f"{size_bytes} B"
