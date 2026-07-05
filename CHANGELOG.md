# Changelog

## 0.1.0 - 2026-07-04

- Base estable de AppStickManager para analisis seguro de imagenes `.img` en solo lectura.
- Workspace dedicado por imagen con `metadata.json`, `cache`, `extracted`, `modified` y `reports`.
- Analisis de contenido local `PK0304`, clasificacion por consola/tipo y exploracion de ZIP.
- Extraccion controlada de ROMs desde local headers hacia `workspace/extracted` y `exports/`.
- Verificacion de integridad con `SHA256`, `MD5` y `CRC32`.
- Logging por operacion en `logs/YYYY-MM-DD.log`.
- Nueva pestaña `Workspace` en la UI con filtros, acciones de extraccion y accesos directos a carpetas/log.
- `image_writer` agregado solo como interfaz vacia; sigue sin existir escritura sobre imagenes.
