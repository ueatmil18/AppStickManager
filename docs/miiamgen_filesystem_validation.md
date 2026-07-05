# Validacion de filesystem_explorer

- Imagen: `D:\Proyectos2026\appstickmanager\imagenes\MIIAMGEN.img`
- Limite de escaneo para candidatos: 536870912 bytes
- Modo: solo lectura

## Candidatos ext detectados
| Tipo | Offset decimal | Offset hex | Tamano estimado | Confianza | Explicacion |
| --- | ---: | --- | --- | --- | --- |
| ext3 | 12582912 | `0x00C00000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 13135872 | `0x00C87000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 20971520 | `0x01400000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 37748736 | `0x02400000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 54525952 | `0x03400000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 71303168 | `0x04400000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 88080384 | `0x05400000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 222298112 | `0x0D400000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 239075328 | `0x0E400000` | 296.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 327155712 | `0x13800000` | 64.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 335544320 | `0x14000000` | 64.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 352321536 | `0x15000000` | 64.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 369098752 | `0x16000000` | 64.00 MB | alta | Superblock ext3 valido en offset +1024 |
| ext3 | 385875968 | `0x17000000` | 64.00 MB | alta | Superblock ext3 valido en offset +1024 |

## Resultado de apertura

### ext3 en `0x00C00000`
- Apertura: ok
| Nombre | Tipo | Tamano |
| --- | --- | ---: |
| lost+found | directorio | 12288 |
| bin | directorio | 1024 |
| cmd | directorio | 1024 |
| data | directorio | 1024 |
| db | directorio | 1024 |
| font | directorio | 1024 |
| lib | directorio | 4096 |
| modules | directorio | 1024 |
| res_md_6sel | directorio | 1024 |
| res_nes_6sel | directorio | 1024 |
| settings | directorio | 1024 |
| shader | directorio | 1024 |
| ui_keypad_test | directorio | 1024 |
| ui_m15 | directorio | 1024 |
| ui_m8 | directorio | 1024 |
| ui_m8_retormax | directorio | 1024 |
| ui_x2 | directorio | 1024 |
| version_m15 | archivo | 26 |
| version_m8 | archivo | 25 |
| version_x2 | archivo | 18 |
| wav | directorio | 1024 |
| xml_m15 | directorio | 1024 |
| xml_m8 | directorio | 1024 |
| xml_x2 | directorio | 1024 |

### ext3 en `0x00C87000`
- Apertura: error
- Error: La ruta no es un directorio: /

### ext3 en `0x01400000`
- Apertura: ok
- Directorio raiz vacio o sin entradas visibles.

### ext3 en `0x02400000`
- Apertura: error
- Error: La ruta no es un directorio: /

### ext3 en `0x03400000`
- Apertura: ok
- Directorio raiz vacio o sin entradas visibles.

### ext3 en `0x04400000`
- Apertura: ok
- Directorio raiz vacio o sin entradas visibles.

### ext3 en `0x05400000`
- Apertura: error
- Error: La ruta no es un directorio: /

### ext3 en `0x0D400000`
- Apertura: error
- Error: La ruta no es un directorio: /

### ext3 en `0x0E400000`
- Apertura: ok
- Directorio raiz vacio o sin entradas visibles.

### ext3 en `0x13800000`
- Apertura: ok
| Nombre | Tipo | Tamano |
| --- | --- | ---: |
| lost+found | directorio | 12288 |
| bin | directorio | 1024 |
| res | directorio | 1024 |

### ext3 en `0x14000000`
- Apertura: error
- Error: La ruta no es un directorio: /

### ext3 en `0x15000000`
- Apertura: error
- Error: La ruta no es un directorio: /

### ext3 en `0x16000000`
- Apertura: error
- Error: La ruta no es un directorio: /

### ext3 en `0x17000000`
- Apertura: error
- Error: La ruta no es un directorio: /