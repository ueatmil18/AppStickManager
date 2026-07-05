# AppStickManager 0.1.0

Aplicacion de escritorio para Windows orientada a administrar microSD de Game Stick retro basados en Linux/RetroArch.

AppStickManager consume `asm-core` como biblioteca local editable. La entrada principal al motor es `asm_core.Image`, y la logica real de analisis, exploracion, extraccion e integridad vive en `asm_core`; esta aplicacion aporta la UI Flet y los modulos especificos de escritorio.

Version estable actual: `0.1.0`

## Estado actual

Primera base del proyecto:

- estructura modular inicial
- app minima con Flet
- deteccion de unidades removibles en Windows
- analisis de archivos `.img` en modo solo lectura
- `asm-core` como motor reutilizable de analisis en modo solo lectura
- modulo `Disk Inspector` via `asm_core` para escaneo de firmas en los primeros 64 MB
- modulo `partition_hunter` via `asm_core` para hallar particiones probables sin MBR/GPT valido
- modulo `filesystem_explorer` via `asm_core` para leer ext2/ext3/ext4 sin montar la imagen
- modulo `rom_hunter` para ubicar ROMs, BIOS y recursos dentro de ext* en modo solo lectura
- modulo `rom_hunter_compare` para comparar offsets y perfilar ROMs vs sistema/UI
- modulo `content_hunter` para buscar firmas y extensiones sin depender de particiones
- modulo `storage_map` via `asm_core` para mapear bloques de la imagen por entropia, ceros y firmas
- modulo `package_hunter` via `asm_core` para localizar contenedores empaquetados sin extraerlos
- modulo `local_header_explorer` via `asm_core` para analizar local headers PK0304 aun sin directorio central valido
- modulo `workspace_manager` via `asm_core` para aislar analisis, cache, extracciones y reportes
- modulo `extraction_manager` via `asm_core` para extraer ROMs desde local headers sin tocar la imagen original
- modulo `integrity_checker` via `asm_core` para SHA256, CRC32 y MD5 sobre imagenes y archivos exportados
- modulo `image_writer` como interfaz vacia para una futura fase de escritura controlada
- logs por operacion en `logs/YYYY-MM-DD.log`
- sin operaciones de escritura ni restauracion

## Reglas de seguridad

- `MIIAMGEN.img` y cualquier imagen original se analizan siempre en solo lectura
- las modificaciones futuras solo podran hacerse sobre una copia de trabajo en `workspace/`
- nunca se escribe directamente sobre la imagen original
- toda operacion relevante se registra en `logs/`

## Requisitos

- Python 3.11 o superior
- Windows
- `asm-core` instalado en editable desde el proyecto hermano `../asm-core`

## Instalacion

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

`requirements.txt` ya incluye `-e ../asm-core`.

## Ejecucion

```powershell
python src/app.py
```

Comando recomendado desde la raiz del proyecto:

```powershell
python src/app.py
```

## Ecosistema relacionado

- `asm-core`: motor reutilizable de analisis y extraccion en modo solo lectura
- `asm-api`: API FastAPI sobre `asm_core.Image`
- `asm-web`: frontend React + Vite para consumir `asm-api`
- `ASM-Platform`: documentacion y coordinacion del ecosistema

## Estructura

```text
appstickmanager/
  src/
    app.py
    core/
      drives.py
      backup.py
      content_hunter.py
      image_writer.py
      rom_hunter.py
      rom_hunter_compare.py
      safety.py
    gui/
    api/
    cli/
    ui/
      main_view.py
  tests/
  backups/
  cache/
  docs/
  exports/
  logs/
  workspace/
  README.md
  requirements.txt
```

## Publicacion del repositorio

- guia de contribucion: `CONTRIBUTING.md`
- normas de comunidad: `CODE_OF_CONDUCT.md`
- reporte de seguridad: `SECURITY.md`
- historial de cambios: `CHANGELOG.md`

## Licencia

MIT. Ver `LICENSE`.
