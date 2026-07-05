from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class ImageWritePlan:
    workspace_path: Path
    target_image_path: Path
    change_count: int
    notes: str


class ImageWriter(ABC):
    @abstractmethod
    def prepare_plan(self, workspace_path: str | Path, target_image_path: str | Path) -> ImageWritePlan:
        raise NotImplementedError("La escritura sobre imagenes aun no esta implementada.")

    @abstractmethod
    def validate_plan(self, plan: ImageWritePlan) -> None:
        raise NotImplementedError("La escritura sobre imagenes aun no esta implementada.")

    @abstractmethod
    def apply_plan(self, plan: ImageWritePlan) -> None:
        raise NotImplementedError("La escritura sobre imagenes aun no esta implementada.")


class NoOpImageWriter(ImageWriter):
    def prepare_plan(self, workspace_path: str | Path, target_image_path: str | Path) -> ImageWritePlan:
        raise NotImplementedError("ImageWriter es una interfaz vacia en esta fase.")

    def validate_plan(self, plan: ImageWritePlan) -> None:
        raise NotImplementedError("ImageWriter es una interfaz vacia en esta fase.")

    def apply_plan(self, plan: ImageWritePlan) -> None:
        raise NotImplementedError("ImageWriter es una interfaz vacia en esta fase.")
