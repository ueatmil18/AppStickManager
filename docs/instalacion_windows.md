# Instalacion Windows

## Requisitos

- Windows 10 o superior
- Python 3.11+ para desarrollo o rebuild
- Permisos de lectura sobre la imagen `.img`

## Ejecutar desde codigo fuente

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/app.py
```

## Generar ejecutable

Desde la raiz del proyecto:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\build_windows.ps1
```

Resultado esperado:

```text
dist/AppStickManager/
  AppStickManager.exe
  README.md
  CHANGELOG.md
  docs/
```

## Notas del empaquetado

- El ejecutable se genera con `PyInstaller`.
- `workspace/`, `exports/`, `cache/` y `logs/` no se incluyen dentro del bundle distribuido.
- La app sigue tratando cualquier imagen original en modo solo lectura.
- La escritura sobre imagenes todavia no esta implementada.

## Distribucion recomendada

Entregar la carpeta completa:

```text
dist/AppStickManager/
```

No mover solo el `.exe`; el modo `onedir` necesita sus archivos auxiliares.
