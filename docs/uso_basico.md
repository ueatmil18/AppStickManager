# Uso basico

## Ejecutar

```powershell
python src/app.py
```

## Flujo recomendado

1. Abrir la app.
2. Seleccionar una imagen `.img`.
3. Verificar que la app informe `modo solo lectura`.
4. Ir a la pestaña `Workspace`.
5. Ejecutar `Analizar workspace`.
6. Filtrar ROMs por consola o por nombre.
7. Seleccionar una o varias ROMs.
8. Usar `Extraer` para copiarlas a `workspace/<proyecto>/extracted/`.
9. Usar `Verificar` para comprobar CRC/tamano contra la metadata disponible.
10. Usar `Exportar` para copiar archivos ya extraidos a `exports/<proyecto>/`.

## Accesos utiles

- `Abrir carpeta del workspace`
- `Abrir carpeta exports`
- `Ver log actual`

## Informes principales

- `workspace/<proyecto>/reports/local_headers_range_*.json`
- `workspace/<proyecto>/reports/local_content_classification.md`
- `workspace/<proyecto>/reports/local_content_classification.json`

## Nota sobre extraccion masiva

La UI advierte si se intenta extraer mas de `50` ROMs en una sola operacion. La imagen original no se modifica aun si la operacion continua.
