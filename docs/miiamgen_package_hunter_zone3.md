# Package Hunter Report

- Imagen: `D:\Proyectos2026\appstickmanager\imagenes\MIIAMGEN.img`
- Tamano del archivo: 15634268160 bytes
- Inicio del rango: 14831058944 (`0x374000000`)
- Fin del rango: 15435038720 (`0x398000000`)
- Bytes analizados: 603979776
- Advertencia: modo solo lectura

## Resumen por tipo
| Tipo | Coincidencias | Truncadas |
| --- | ---: | ---: |
| gzip | 3 | 0 |
| squashfs | 1 | 0 |
| zip | 3 | 417 |

## Hallazgos
| Offset | Offset hex | Tipo | Tamano estimado | Cabecera | Cabecera hex | Firma | Confianza | Notas |
| ---: | --- | --- | ---: | --- | --- | --- | --- | --- |
| 14831525888 | `0x374072000` | zip | 66787077 | `PK...........U.......... .4...90` | `504B0304140000000800C79B2E558118C71BA31A100000002000340000003930` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 14898348032 | `0x37802C000` | zip | 66771157 | `PK...........U.Q.v8$..........Am` | `504B0304140000000800C89B2E55FD51B17638240B00000010001D000000416D` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 14908449028 | `0x3789CE104` | gzip | - | `....m2m.....5OP.h....9.#..c.....` | `1F8B08136D326DA1B2B1AB8B354F50056881EF180439C023FFD763A9C08DC4FF` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 14965153792 | `0x37BFE2000` | zip | 66154448 | `PK...........U4....7.... .,...Ba` | `504B0304140000000800CE9B2E55348605C5F3371700000020002C0000004261` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 15102766383 | `0x38431ED2F` | squashfs | 9915566313949239461 | `qshs.)..&.zG...%:.r....(....z...` | `71736873A829140726047A47A70FFF253AEF72BF0FBB9E28EBEAA4BB7AC100DE` | `qshs` | alta | Tamano estimado por bytes_used del superblock. |
| 15128245885 | `0x385B6B67D` | gzip | - | `.....y.....o7w..<f.....uM.;>./..` | `1F8B080DF779EFBDC8F8B36F3777EB023C66CDF4E102E8754DAF3B3E012FEFF5` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 15217938340 | `0x38B0F4FA4` | gzip | - | `.....9..nK...PC...}.s. }.Ko.4uW.` | `1F8B081DC439FAD26E4B9CA31F50439CC3027D8D730C207DED4B6FB2347557BD` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |

## ZIP central directory

### ZIP en `0x374072000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 1
- Offset del directorio central: 14832023165
- Tamano del directorio central: 114

### ZIP en `0x37802C000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 1
- Offset del directorio central: 14899869758
- Tamano del directorio central: 129

### ZIP en `0x37BFE2000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 1
- Offset del directorio central: 14966296385
- Tamano del directorio central: 121