# Arquitectura

## Objetivo

`AppStickManager 0.1.0` separa claramente:

- imagen original
- workspace de trabajo
- reportes
- extracciones/exportaciones
- futura capa de escritura

La imagen original se mantiene siempre en solo lectura.

## Capas

### `src/core`

- `image_info.py`: metadatos iniciales de una imagen `.img`
- `disk_inspector.py`: firmas y entropia temprana
- `partition_hunter.py`: candidatos de filesystem sin depender de MBR/GPT valido
- `filesystem_explorer.py`: lectura directa de ext2/ext3/ext4 sin montar
- `storage_map.py`: mapa por bloques de la imagen
- `package_hunter.py`: deteccion de contenedores empaquetados
- `package_explorer.py`: lectura de ZIP por directorio central
- `local_header_explorer.py`: lectura de `PK0304` sin depender del directorio central
- `local_content_classifier.py`: clasificacion de contenido local por consola, tipo y extension
- `workspace_manager.py`: creacion/carga de workspace y analisis consolidado
- `extraction_manager.py`: extraccion controlada desde `LocalHeaderEntry`
- `integrity_checker.py`: hashes y verificaciones
- `image_writer.py`: interfaz reservada para futura escritura controlada
- `app_logging.py`: log de operaciones

### `src/ui`

- `main_view.py`: interfaz Flet principal

### `src/gui`, `src/api`, `src/cli`

- espacios reservados para desacoplar la aplicacion en futuras fases

## Workspace

Al seleccionar una imagen se crea:

```text
workspace/<proyecto>/
  metadata.json
  cache/
  extracted/
  modified/
  reports/
```

Uso:

- `cache/`: resultados intermedios o indices futuros
- `extracted/`: archivos extraidos para analisis o verificacion
- `modified/`: reservado para futuras ediciones sobre copia de trabajo
- `reports/`: salidas del analisis consolidado

## Flujo actual

1. Seleccion de imagen `.img`
2. Forzado de solo lectura de la imagen original
3. Creacion del workspace
4. Analisis de `local_header_explorer`
5. Clasificacion de contenido local
6. Filtrado y seleccion de ROMs en UI
7. Extraccion al workspace
8. Exportacion y verificacion

## Restricciones

- No se monta la imagen
- No se modifica la imagen original
- No se escribe todavia sobre imagenes
- Toda operacion relevante se registra en `logs/`
