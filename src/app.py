from __future__ import annotations

import sys
from pathlib import Path

import flet as ft

from core.app_version import APP_NAME, APP_VERSION

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from ui.main_view import MainView


def main(page: ft.Page) -> None:
    page.title = f"{APP_NAME} {APP_VERSION}"
    page.window_width = 980
    page.window_height = 640
    page.padding = 24
    page.theme_mode = ft.ThemeMode.LIGHT
    page.add(MainView(page))


if __name__ == "__main__":
    ft.app(target=main)
