# Seguridad

## Reglas absolutas

- La imagen original siempre se trata en solo lectura.
- Nunca se escribe directamente sobre `MIIAMGEN.img` ni sobre ninguna imagen original.
- Toda modificacion futura debe ocurrir sobre una copia de trabajo en `workspace/`.
- Toda operacion relevante debe quedar en `logs/`.

## Alcance de la version 0.1.0

Permitido:

- abrir una imagen
- inspeccionarla
- clasificar contenido
- extraer ROMs
- verificar integridad
- exportar archivos extraidos

No permitido:

- escribir sobre la imagen original
- restaurar backups sobre la imagen
- modificar offsets dentro de la imagen
- montar la imagen con escritura

## Trazabilidad

Cada accion importante registra:

- timestamp
- accion
- mensaje
- metadatos operativos

Archivo de log:

```text
logs/YYYY-MM-DD.log
```

## Extraccion

La extraccion actual usa metadata de `LocalHeaderEntry`:

- lee solo el payload correspondiente
- soporta `stored` y `deflated`
- verifica `CRC32` y tamano cuando la metadata existe

Si una entrada no ofrece metadata suficiente, la extraccion falla sin tocar la imagen original.
