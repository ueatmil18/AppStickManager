# Storage Map Report

- Imagen: `D:\Proyectos2026\appstickmanager\imagenes\MIIAMGEN.img`
- Tamano del archivo: 15634268160 bytes
- Modo: full
- Tamano de bloque: 67108864 bytes

## Rangos analizados
- `0` a `15634268160` (`0x00000000` - `0x3A3E00000`)

## Resumen textual

Resumen: 1 bloques boot, 7 bloques empty, 225 bloques filesystem

## Resumen extendido

- Modo: solo lectura.
- Heuristica de zonas ROM: bloques `filesystem` con entropia >= 7.5, <= 5% de ceros y firmas ZIP repetidas. Es una prioridad de analisis, no una confirmacion.

### Cantidad de bloques por tipo
- boot: 1
- empty: 7
- filesystem: 225

### Rangos continuos filesystem
- filesystem: `0x4000000` - `0x18000000` | bloques=5 | tamano=0.312 GB
- filesystem: `0x1C000000` - `0x20000000` | bloques=1 | tamano=0.062 GB
- filesystem: `0x34000000` - `0x2B0000000` | bloques=159 | tamano=9.938 GB
- filesystem: `0x2B4000000` - `0x3A3E00000` | bloques=60 | tamano=3.748 GB

### Rangos empty
- empty: `0x18000000` - `0x1C000000` | bloques=1 | tamano=0.062 GB
- empty: `0x20000000` - `0x34000000` | bloques=5 | tamano=0.312 GB
- empty: `0x2B0000000` - `0x2B4000000` | bloques=1 | tamano=0.062 GB

### Rangos unknown
- unknown: no se detectaron rangos continuos.

### Zonas candidatas para buscar ROMs
- `0x78000000` - `0x154000000` | bloques=55 | tamano=3.438 GB
- `0x158000000` - `0x250000000` | bloques=62 | tamano=3.875 GB
- `0x374000000` - `0x398000000` | bloques=9 | tamano=0.562 GB

## Bloques
| Inicio | Fin | Tamano | Entropia | % ceros | Firmas | Tipo probable |
| --- | --- | ---: | ---: | ---: | --- | --- |
| `0x00000000` | `0x04000000` | 67108864 | 5.8970 | 37.38 | android_boot:1, db_text:8, ext_superblock:8, fat16:1, fat32:1, jpg:8 | boot |
| `0x04000000` | `0x08000000` | 67108864 | 6.6053 | 22.40 | db_text:7, ext_superblock:8, jpg:8, png:3, retroarch:2, wav:8 | filesystem |
| `0x08000000` | `0x0C000000` | 67108864 | 5.7774 | 34.46 | db_text:4, ext_superblock:8, jpg:8, png:8, retroarch:8, sqlite:1 | filesystem |
| `0x0C000000` | `0x10000000` | 67108864 | 6.1781 | 32.48 | db_text:3, ext_superblock:8, jpg:8, png:8, retroarch:8, wav:8 | filesystem |
| `0x10000000` | `0x14000000` | 67108864 | 5.6823 | 37.45 | db_text:5, ext_superblock:8, jpg:8, png:5, retroarch:1, wav:8 | filesystem |
| `0x14000000` | `0x18000000` | 67108864 | 0.7322 | 94.19 | db_text:1, ext_superblock:8, sqlite:1 | filesystem |
| `0x18000000` | `0x1C000000` | 67108864 | 0.0467 | 99.69 | - | empty |
| `0x1C000000` | `0x20000000` | 67108864 | 0.4783 | 96.60 | ext_superblock:8 | filesystem |
| `0x20000000` | `0x24000000` | 67108864 | -0.0000 | 100.00 | - | empty |
| `0x24000000` | `0x28000000` | 67108864 | -0.0000 | 100.00 | - | empty |
| `0x28000000` | `0x2C000000` | 67108864 | -0.0000 | 100.00 | - | empty |
| `0x2C000000` | `0x30000000` | 67108864 | -0.0000 | 100.00 | - | empty |
| `0x30000000` | `0x34000000` | 67108864 | -0.0000 | 100.00 | - | empty |
| `0x34000000` | `0x38000000` | 67108864 | 0.9851 | 92.23 | ext_superblock:8, fat32:2, jpg:2 | filesystem |
| `0x38000000` | `0x3C000000` | 67108864 | 5.8966 | 22.54 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x3C000000` | `0x40000000` | 67108864 | 6.7493 | 4.11 | db_text:8, ext_superblock:8, jpg:2 | filesystem |
| `0x40000000` | `0x44000000` | 67108864 | 6.6426 | 15.83 | db_text:8, ext_superblock:8, jpg:1 | filesystem |
| `0x44000000` | `0x48000000` | 67108864 | 6.4825 | 6.89 | db_text:8, ext_superblock:8, jpg:1 | filesystem |
| `0x48000000` | `0x4C000000` | 67108864 | 6.4406 | 18.65 | db_text:5, ext_superblock:8, jpg:2 | filesystem |
| `0x4C000000` | `0x50000000` | 67108864 | 6.3849 | 18.19 | db_text:3, ext_superblock:8, jpg:4 | filesystem |
| `0x50000000` | `0x54000000` | 67108864 | 5.5915 | 34.87 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x54000000` | `0x58000000` | 67108864 | 5.8223 | 28.29 | db_text:4, ext_superblock:8, jpg:8 | filesystem |
| `0x58000000` | `0x5C000000` | 67108864 | 5.3493 | 41.47 | db_text:3, ext_superblock:8, jpg:8, wav:1 | filesystem |
| `0x5C000000` | `0x60000000` | 67108864 | 6.0182 | 25.42 | db_text:8, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x60000000` | `0x64000000` | 67108864 | 6.7577 | 3.73 | db_text:8, ext_superblock:8, jpg:5 | filesystem |
| `0x64000000` | `0x68000000` | 67108864 | 6.7377 | 15.51 | db_text:8, ext_superblock:8, jpg:3 | filesystem |
| `0x68000000` | `0x6C000000` | 67108864 | 6.8559 | 3.73 | db_text:8, ext_superblock:8, jpg:2 | filesystem |
| `0x6C000000` | `0x70000000` | 67108864 | 6.7467 | 16.74 | db_text:8, ext_superblock:8, jpg:4 | filesystem |
| `0x70000000` | `0x74000000` | 67108864 | 2.7214 | 74.31 | db_text:1, ext_superblock:8, png:2 | filesystem |
| `0x74000000` | `0x78000000` | 67108864 | 0.6839 | 94.78 | ext_superblock:8, fat32:2 | filesystem |
| `0x78000000` | `0x7C000000` | 67108864 | 7.8978 | 4.35 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x7C000000` | `0x80000000` | 67108864 | 7.9969 | 0.61 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x80000000` | `0x84000000` | 67108864 | 7.9972 | 0.63 | cramfs:1, db_text:8, ext_superblock:8, jpg:8, png:8, zip:8 | filesystem |
| `0x84000000` | `0x88000000` | 67108864 | 7.9949 | 0.45 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x88000000` | `0x8C000000` | 67108864 | 7.9975 | 0.46 | db_text:7, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x8C000000` | `0x90000000` | 67108864 | 7.9980 | 0.42 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x90000000` | `0x94000000` | 67108864 | 7.9972 | 0.40 | db_text:8, ext_superblock:8, jpg:5, png:8, zip:8, zip_empty:8 | filesystem |
| `0x94000000` | `0x98000000` | 67108864 | 7.9972 | 0.41 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x98000000` | `0x9C000000` | 67108864 | 7.9964 | 0.48 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x9C000000` | `0xA0000000` | 67108864 | 7.9953 | 0.34 | db_text:8, ext_superblock:8, jpg:8, png:8, squashfs:1, zip:8 | filesystem |
| `0xA0000000` | `0xA4000000` | 67108864 | 7.9966 | 0.39 | db_text:7, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xA4000000` | `0xA8000000` | 67108864 | 7.9958 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xA8000000` | `0xAC000000` | 67108864 | 7.9919 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xAC000000` | `0xB0000000` | 67108864 | 7.9952 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xB0000000` | `0xB4000000` | 67108864 | 7.9960 | 0.40 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xB4000000` | `0xB8000000` | 67108864 | 7.9975 | 0.44 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xB8000000` | `0xBC000000` | 67108864 | 7.9967 | 0.38 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xBC000000` | `0xC0000000` | 67108864 | 7.9967 | 0.38 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xC0000000` | `0xC4000000` | 67108864 | 7.9969 | 0.40 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xC4000000` | `0xC8000000` | 67108864 | 7.9955 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xC8000000` | `0xCC000000` | 67108864 | 7.9958 | 0.36 | db_text:5, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xCC000000` | `0xD0000000` | 67108864 | 7.9971 | 0.40 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xD0000000` | `0xD4000000` | 67108864 | 7.9953 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xD4000000` | `0xD8000000` | 67108864 | 7.9920 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xD8000000` | `0xDC000000` | 67108864 | 7.9976 | 0.39 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xDC000000` | `0xE0000000` | 67108864 | 7.9970 | 0.34 | db_text:8, ext_superblock:8, jpg:8, png:4, zip:8, zip_empty:4 | filesystem |
| `0xE0000000` | `0xE4000000` | 67108864 | 7.9961 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xE4000000` | `0xE8000000` | 67108864 | 7.9970 | 0.38 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xE8000000` | `0xEC000000` | 67108864 | 7.9977 | 0.41 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xEC000000` | `0xF0000000` | 67108864 | 7.9975 | 0.35 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xF0000000` | `0xF4000000` | 67108864 | 7.9983 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0xF4000000` | `0xF8000000` | 67108864 | 7.9954 | 0.31 | db_text:7, ext_superblock:8, jpg:6, png:3, zip:8, zip_empty:3 | filesystem |
| `0xF8000000` | `0xFC000000` | 67108864 | 7.9952 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:8, squashfs:1, zip:8 | filesystem |
| `0xFC000000` | `0x100000000` | 67108864 | 7.9960 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x100000000` | `0x104000000` | 67108864 | 7.9969 | 0.38 | db_text:8, ext_superblock:8, jpg:8, png:7, zip:8, zip_empty:7 | filesystem |
| `0x104000000` | `0x108000000` | 67108864 | 7.9967 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x108000000` | `0x10C000000` | 67108864 | 7.9975 | 0.40 | db_text:7, ext_superblock:8, jpg:6, png:8, zip:8, zip_empty:8 | filesystem |
| `0x10C000000` | `0x110000000` | 67108864 | 7.9968 | 0.75 | db_text:8, ext_superblock:8, jpg:7, png:8, zip:8, zip_empty:8 | filesystem |
| `0x110000000` | `0x114000000` | 67108864 | 7.9946 | 0.88 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x114000000` | `0x118000000` | 67108864 | 7.9962 | 0.45 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x118000000` | `0x11C000000` | 67108864 | 7.9975 | 0.39 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x11C000000` | `0x120000000` | 67108864 | 7.9967 | 0.35 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x120000000` | `0x124000000` | 67108864 | 7.9967 | 0.38 | db_text:8, ext_superblock:8, jpg:1, png:8, zip:8, zip_empty:8 | filesystem |
| `0x124000000` | `0x128000000` | 67108864 | 7.9967 | 0.36 | db_text:8, ext_superblock:8, jpg:7, png:1, zip:8, zip_empty:1 | filesystem |
| `0x128000000` | `0x12C000000` | 67108864 | 7.9953 | 0.34 | db_text:8, ext_superblock:8, jpg:8, zip:8 | filesystem |
| `0x12C000000` | `0x130000000` | 67108864 | 7.9966 | 0.35 | db_text:8, ext_superblock:8, jpg:8, png:1, zip:8, zip_empty:1 | filesystem |
| `0x130000000` | `0x134000000` | 67108864 | 7.9963 | 0.34 | db_text:8, ext_superblock:8, jpg:8, png:1, zip:8, zip_empty:1 | filesystem |
| `0x134000000` | `0x138000000` | 67108864 | 7.9956 | 0.33 | db_text:8, ext_superblock:8, jpg:8, png:1, sqlite:1, zip:8 | filesystem |
| `0x138000000` | `0x13C000000` | 67108864 | 7.9981 | 0.35 | db_text:8, ext_superblock:8, jpg:8, png:3, zip:8, zip_empty:3 | filesystem |
| `0x13C000000` | `0x140000000` | 67108864 | 7.9981 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:3, zip:8, zip_empty:3 | filesystem |
| `0x140000000` | `0x144000000` | 67108864 | 7.9969 | 0.34 | db_text:8, ext_superblock:8, jpg:7, png:1, zip:8, zip_empty:1 | filesystem |
| `0x144000000` | `0x148000000` | 67108864 | 7.9966 | 0.35 | db_text:8, ext_superblock:8, jpg:7, png:1, zip:8, zip_empty:1 | filesystem |
| `0x148000000` | `0x14C000000` | 67108864 | 7.9969 | 0.35 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x14C000000` | `0x150000000` | 67108864 | 7.9971 | 0.42 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x150000000` | `0x154000000` | 67108864 | 7.9965 | 0.38 | db_text:8, ext_superblock:8, jpg:6, png:7, zip:8, zip_empty:8 | filesystem |
| `0x154000000` | `0x158000000` | 67108864 | 7.8033 | 6.83 | db_text:8, ext_superblock:8, jpg:7, png:8, sqlite:6, zip:8 | filesystem |
| `0x158000000` | `0x15C000000` | 67108864 | 7.9732 | 1.93 | db_text:8, ext_superblock:8, jpg:7, png:8, sqlite:2, zip:8 | filesystem |
| `0x15C000000` | `0x160000000` | 67108864 | 7.9991 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:7, zip:8, zip_empty:7 | filesystem |
| `0x160000000` | `0x164000000` | 67108864 | 7.9994 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:3, zip:8, zip_empty:3 | filesystem |
| `0x164000000` | `0x168000000` | 67108864 | 7.9995 | 0.40 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x168000000` | `0x16C000000` | 67108864 | 7.9952 | 0.39 | db_text:8, ext_superblock:8, jpg:5, png:8, zip:8, zip_empty:8 | filesystem |
| `0x16C000000` | `0x170000000` | 67108864 | 7.9961 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x170000000` | `0x174000000` | 67108864 | 7.9961 | 0.38 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x174000000` | `0x178000000` | 67108864 | 7.9964 | 0.38 | db_text:8, ext_superblock:8, jpg:7, png:8, zip:8, zip_empty:8 | filesystem |
| `0x178000000` | `0x17C000000` | 67108864 | 7.9959 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x17C000000` | `0x180000000` | 67108864 | 7.9955 | 0.32 | db_text:8, ext_superblock:8, jpg:8, png:2, zip:8, zip_empty:2 | filesystem |
| `0x180000000` | `0x184000000` | 67108864 | 7.9959 | 0.36 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x184000000` | `0x188000000` | 67108864 | 7.9907 | 0.35 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x188000000` | `0x18C000000` | 67108864 | 7.9979 | 0.43 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x18C000000` | `0x190000000` | 67108864 | 7.9957 | 0.39 | db_text:7, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x190000000` | `0x194000000` | 67108864 | 7.9950 | 0.34 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x194000000` | `0x198000000` | 67108864 | 7.9984 | 0.42 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x198000000` | `0x19C000000` | 67108864 | 7.9987 | 0.43 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x19C000000` | `0x1A0000000` | 67108864 | 7.9842 | 1.57 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1A0000000` | `0x1A4000000` | 67108864 | 7.9983 | 0.41 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1A4000000` | `0x1A8000000` | 67108864 | 7.9984 | 0.39 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1A8000000` | `0x1AC000000` | 67108864 | 7.9981 | 0.40 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1AC000000` | `0x1B0000000` | 67108864 | 7.9962 | 0.39 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1B0000000` | `0x1B4000000` | 67108864 | 7.9975 | 0.38 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1B4000000` | `0x1B8000000` | 67108864 | 7.9982 | 0.39 | db_text:8, ext_superblock:8, jpg:7, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1B8000000` | `0x1BC000000` | 67108864 | 7.9986 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1BC000000` | `0x1C0000000` | 67108864 | 7.9971 | 0.43 | db_text:8, ext_superblock:8, jpg:8, png:8, rockchip_boot:1, zip:8 | filesystem |
| `0x1C0000000` | `0x1C4000000` | 67108864 | 7.9962 | 0.40 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1C4000000` | `0x1C8000000` | 67108864 | 7.9947 | 0.39 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1C8000000` | `0x1CC000000` | 67108864 | 7.9953 | 0.34 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1CC000000` | `0x1D0000000` | 67108864 | 7.9961 | 0.37 | db_text:8, ext_superblock:8, jpg:8, png:2, zip:8, zip_empty:2 | filesystem |
| `0x1D0000000` | `0x1D4000000` | 67108864 | 7.9962 | 0.36 | db_text:8, ext_superblock:8, jpg:7, png:1, zip:8, zip_empty:1 | filesystem |
| `0x1D4000000` | `0x1D8000000` | 67108864 | 7.9968 | 0.35 | db_text:8, ext_superblock:8, jpg:8, png:1, zip:8, zip_empty:1 | filesystem |
| `0x1D8000000` | `0x1DC000000` | 67108864 | 7.9948 | 0.33 | db_text:8, ext_superblock:8, jpg:8, png:1, zip:8, zip_empty:1 | filesystem |
| `0x1DC000000` | `0x1E0000000` | 67108864 | 7.9973 | 0.43 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1E0000000` | `0x1E4000000` | 67108864 | 7.9955 | 0.33 | db_text:8, ext_superblock:8, jpg:7, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1E4000000` | `0x1E8000000` | 67108864 | 7.9962 | 0.34 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1E8000000` | `0x1EC000000` | 67108864 | 7.9975 | 0.42 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1EC000000` | `0x1F0000000` | 67108864 | 7.9980 | 0.50 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1F0000000` | `0x1F4000000` | 67108864 | 7.9984 | 0.55 | db_text:8, ext_superblock:8, jpg:4, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1F4000000` | `0x1F8000000` | 67108864 | 7.9978 | 0.59 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1F8000000` | `0x1FC000000` | 67108864 | 7.9975 | 0.42 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x1FC000000` | `0x200000000` | 67108864 | 7.9961 | 0.39 | db_text:8, ext_superblock:8, jpg:6, png:8, rockchip_boot:1, zip:8 | filesystem |
| `0x200000000` | `0x204000000` | 67108864 | 7.9974 | 0.51 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x204000000` | `0x208000000` | 67108864 | 7.9977 | 0.57 | db_text:8, ext_superblock:8, jpg:8, png:8, wav:1, zip:8 | filesystem |
| `0x208000000` | `0x20C000000` | 67108864 | 7.9975 | 0.57 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x20C000000` | `0x210000000` | 67108864 | 7.9980 | 0.59 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x210000000` | `0x214000000` | 67108864 | 7.9977 | 0.60 | db_text:8, ext_superblock:8, jpg:4, png:8, zip:8, zip_empty:8 | filesystem |
| `0x214000000` | `0x218000000` | 67108864 | 7.9978 | 0.60 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x218000000` | `0x21C000000` | 67108864 | 7.9980 | 0.60 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x21C000000` | `0x220000000` | 67108864 | 7.9977 | 0.60 | db_text:8, ext_superblock:8, jpg:8, png:8, wav:1, zip:8 | filesystem |
| `0x220000000` | `0x224000000` | 67108864 | 7.9978 | 0.59 | db_text:8, ext_superblock:8, jpg:6, png:8, zip:8, zip_empty:8 | filesystem |
| `0x224000000` | `0x228000000` | 67108864 | 7.9979 | 0.60 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x228000000` | `0x22C000000` | 67108864 | 7.9979 | 0.59 | db_text:8, ext_superblock:8, jpg:5, png:8, squashfs:1, zip:8 | filesystem |
| `0x22C000000` | `0x230000000` | 67108864 | 7.9976 | 0.62 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x230000000` | `0x234000000` | 67108864 | 7.9925 | 1.07 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x234000000` | `0x238000000` | 67108864 | 7.9731 | 1.94 | db_text:8, ext_superblock:8, jpg:8, png:8, wav:1, zip:8 | filesystem |
| `0x238000000` | `0x23C000000` | 67108864 | 7.9962 | 0.71 | db_text:7, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x23C000000` | `0x240000000` | 67108864 | 7.9946 | 0.96 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x240000000` | `0x244000000` | 67108864 | 7.9922 | 1.14 | db_text:8, ext_superblock:8, jpg:7, png:8, wav:1, zip:8 | filesystem |
| `0x244000000` | `0x248000000` | 67108864 | 7.9968 | 0.78 | db_text:8, ext_superblock:8, jpg:8, png:8, wav:1, zip:8 | filesystem |
| `0x248000000` | `0x24C000000` | 67108864 | 7.9968 | 0.80 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x24C000000` | `0x250000000` | 67108864 | 7.8548 | 4.82 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x250000000` | `0x254000000` | 67108864 | 6.8681 | 14.56 | db_text:8, ext_superblock:8 | filesystem |
| `0x254000000` | `0x258000000` | 67108864 | 6.9443 | 12.07 | db_text:8, ext_superblock:8, jpg:3 | filesystem |
| `0x258000000` | `0x25C000000` | 67108864 | 6.9824 | 15.32 | db_text:8, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x25C000000` | `0x260000000` | 67108864 | 3.8780 | 62.04 | db_text:1, ext_superblock:8, jpg:8, png:1, wav:1 | filesystem |
| `0x260000000` | `0x264000000` | 67108864 | 6.8528 | 20.62 | db_text:6, ext_superblock:8, jpg:8 | filesystem |
| `0x264000000` | `0x268000000` | 67108864 | 6.8098 | 21.45 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x268000000` | `0x26C000000` | 67108864 | 6.7695 | 22.25 | db_text:8, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x26C000000` | `0x270000000` | 67108864 | 6.8222 | 21.17 | db_text:5, ext_superblock:8, jpg:3 | filesystem |
| `0x270000000` | `0x274000000` | 67108864 | 6.7173 | 22.99 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x274000000` | `0x278000000` | 67108864 | 6.8070 | 19.25 | db_text:8, ext_superblock:8, jpg:3 | filesystem |
| `0x278000000` | `0x27C000000` | 67108864 | 6.5818 | 20.87 | db_text:4, ext_superblock:8, jpg:3 | filesystem |
| `0x27C000000` | `0x280000000` | 67108864 | 1.2849 | 89.10 | db_text:3, ext_superblock:8, png:1 | filesystem |
| `0x280000000` | `0x284000000` | 67108864 | 7.1313 | 17.15 | db_text:8, ext_superblock:8, jpg:5 | filesystem |
| `0x284000000` | `0x288000000` | 67108864 | 7.5710 | 8.54 | db_text:7, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x288000000` | `0x28C000000` | 67108864 | 5.9207 | 34.21 | db_text:4, ext_superblock:8, jpg:8, zip:1 | filesystem |
| `0x28C000000` | `0x290000000` | 67108864 | 5.0821 | 41.34 | db_text:7, ext_superblock:8, jpg:2 | filesystem |
| `0x290000000` | `0x294000000` | 67108864 | 5.8005 | 31.90 | db_text:7, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x294000000` | `0x298000000` | 67108864 | 5.1699 | 41.47 | db_text:8, ext_superblock:8 | filesystem |
| `0x298000000` | `0x29C000000` | 67108864 | 3.8751 | 62.27 | db_text:7, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x29C000000` | `0x2A0000000` | 67108864 | 5.9931 | 32.78 | db_text:4, ext_superblock:8 | filesystem |
| `0x2A0000000` | `0x2A4000000` | 67108864 | 6.9158 | 14.99 | db_text:5, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x2A4000000` | `0x2A8000000` | 67108864 | 7.1651 | 11.64 | db_text:5, ext_superblock:8, jpg:8 | filesystem |
| `0x2A8000000` | `0x2AC000000` | 67108864 | 7.5483 | 9.16 | db_text:5, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x2AC000000` | `0x2B0000000` | 67108864 | 1.3771 | 88.51 | db_text:1, ext_superblock:8, jpg:8, wav:1 | filesystem |
| `0x2B0000000` | `0x2B4000000` | 67108864 | 0.0633 | 99.41 | - | empty |
| `0x2B4000000` | `0x2B8000000` | 67108864 | 5.4202 | 40.80 | db_text:1, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x2B8000000` | `0x2BC000000` | 67108864 | 6.4924 | 27.10 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x2BC000000` | `0x2C0000000` | 67108864 | 7.4551 | 11.79 | db_text:4, ext_superblock:8, jpg:8, png:2, wav:1 | filesystem |
| `0x2C0000000` | `0x2C4000000` | 67108864 | 6.4974 | 28.33 | db_text:6, ext_superblock:8, jpg:3 | filesystem |
| `0x2C4000000` | `0x2C8000000` | 67108864 | 5.1266 | 9.03 | db_text:8, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x2C8000000` | `0x2CC000000` | 67108864 | 7.0299 | 18.11 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x2CC000000` | `0x2D0000000` | 67108864 | 7.4485 | 11.78 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x2D0000000` | `0x2D4000000` | 67108864 | 4.8459 | 50.64 | db_text:2, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x2D4000000` | `0x2D8000000` | 67108864 | 6.0014 | 21.21 | ext_superblock:8, jpg:8 | filesystem |
| `0x2D8000000` | `0x2DC000000` | 67108864 | 5.9851 | 15.61 | db_text:8, ext_superblock:8, jpg:2 | filesystem |
| `0x2DC000000` | `0x2E0000000` | 67108864 | 5.9395 | 16.50 | db_text:8, ext_superblock:8, jpg:3 | filesystem |
| `0x2E0000000` | `0x2E4000000` | 67108864 | 6.0172 | 15.42 | db_text:8, ext_superblock:8, jpg:5 | filesystem |
| `0x2E4000000` | `0x2E8000000` | 67108864 | 6.0089 | 16.16 | db_text:8, ext_superblock:8 | filesystem |
| `0x2E8000000` | `0x2EC000000` | 67108864 | 6.0252 | 15.97 | db_text:8, ext_superblock:8, jpg:4 | filesystem |
| `0x2EC000000` | `0x2F0000000` | 67108864 | 4.3121 | 51.65 | db_text:4, ext_superblock:8, jpg:5 | filesystem |
| `0x2F0000000` | `0x2F4000000` | 67108864 | 7.2933 | 3.69 | db_text:6, ext_superblock:8, jpg:7 | filesystem |
| `0x2F4000000` | `0x2F8000000` | 67108864 | 6.7693 | 16.97 | db_text:8, ext_superblock:8, jpg:8, wav:1, zip_empty:1 | filesystem |
| `0x2F8000000` | `0x2FC000000` | 67108864 | 5.2088 | 46.23 | db_text:7, ext_superblock:8, jpg:8, png:2 | filesystem |
| `0x2FC000000` | `0x300000000` | 67108864 | 7.2263 | 15.01 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x300000000` | `0x304000000` | 67108864 | 3.6215 | 64.45 | db_text:1, ext_superblock:8, png:1 | filesystem |
| `0x304000000` | `0x308000000` | 67108864 | 7.0867 | 16.55 | db_text:4, ext_superblock:8, jpg:8, wav:8 | filesystem |
| `0x308000000` | `0x30C000000` | 67108864 | 6.9089 | 21.25 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x30C000000` | `0x310000000` | 67108864 | 6.9598 | 20.36 | db_text:5, ext_superblock:8, jpg:8 | filesystem |
| `0x310000000` | `0x314000000` | 67108864 | 7.0026 | 19.77 | db_text:8, ext_superblock:8, jpg:8, zip:1 | filesystem |
| `0x314000000` | `0x318000000` | 67108864 | 7.2202 | 16.22 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x318000000` | `0x31C000000` | 67108864 | 7.2217 | 16.14 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x31C000000` | `0x320000000` | 67108864 | 4.6167 | 51.67 | db_text:7, ext_superblock:8, jpg:4, zip_empty:3 | filesystem |
| `0x320000000` | `0x324000000` | 67108864 | 5.2863 | 41.30 | db_text:2, ext_superblock:8 | filesystem |
| `0x324000000` | `0x328000000` | 67108864 | 5.1714 | 43.56 | db_text:2, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x328000000` | `0x32C000000` | 67108864 | 6.2768 | 4.87 | db_text:8, ext_superblock:8, jpg:3 | filesystem |
| `0x32C000000` | `0x330000000` | 67108864 | 6.2444 | 5.67 | db_text:8, ext_superblock:8, jpg:4 | filesystem |
| `0x330000000` | `0x334000000` | 67108864 | 6.3871 | 5.61 | db_text:8, ext_superblock:8, jpg:2 | filesystem |
| `0x334000000` | `0x338000000` | 67108864 | 6.4445 | 5.46 | db_text:8, ext_superblock:8, jpg:1 | filesystem |
| `0x338000000` | `0x33C000000` | 67108864 | 6.4746 | 27.07 | db_text:8, ext_superblock:8, jpg:7 | filesystem |
| `0x33C000000` | `0x340000000` | 67108864 | 7.0259 | 19.69 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x340000000` | `0x344000000` | 67108864 | 6.8866 | 22.08 | db_text:7, ext_superblock:8, jpg:7 | filesystem |
| `0x344000000` | `0x348000000` | 67108864 | 6.7836 | 23.76 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x348000000` | `0x34C000000` | 67108864 | 6.9987 | 20.44 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x34C000000` | `0x350000000` | 67108864 | 5.1137 | 46.32 | db_text:8, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x350000000` | `0x354000000` | 67108864 | 6.2660 | 14.60 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x354000000` | `0x358000000` | 67108864 | 6.1319 | 31.76 | db_text:2, ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x358000000` | `0x35C000000` | 67108864 | 6.3743 | 22.84 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x35C000000` | `0x360000000` | 67108864 | 6.6898 | 13.69 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x360000000` | `0x364000000` | 67108864 | 5.5848 | 40.11 | db_text:4, ext_superblock:8, jpg:8 | filesystem |
| `0x364000000` | `0x368000000` | 67108864 | 7.7182 | 3.39 | db_text:8, ext_superblock:8, jpg:8 | filesystem |
| `0x368000000` | `0x36C000000` | 67108864 | 5.7481 | 32.81 | ext_superblock:8, jpg:8, png:1 | filesystem |
| `0x36C000000` | `0x370000000` | 67108864 | 4.0775 | 44.22 | ext_superblock:8, jpg:8, zip:2, zip_empty:1 | filesystem |
| `0x370000000` | `0x374000000` | 67108864 | 6.2104 | 25.38 | db_text:2, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x374000000` | `0x378000000` | 67108864 | 7.9988 | 0.44 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x378000000` | `0x37C000000` | 67108864 | 7.9988 | 0.44 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x37C000000` | `0x380000000` | 67108864 | 7.9987 | 0.44 | db_text:8, ext_superblock:8, jpg:8, png:8, wav:1, zip:8 | filesystem |
| `0x380000000` | `0x384000000` | 67108864 | 7.9985 | 0.44 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x384000000` | `0x388000000` | 67108864 | 7.9986 | 0.45 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x388000000` | `0x38C000000` | 67108864 | 7.9989 | 0.45 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x38C000000` | `0x390000000` | 67108864 | 7.9982 | 0.42 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x390000000` | `0x394000000` | 67108864 | 7.9987 | 0.47 | db_text:8, ext_superblock:8, jpg:8, png:8, wav:1, zip:8 | filesystem |
| `0x394000000` | `0x398000000` | 67108864 | 7.9956 | 0.86 | db_text:8, ext_superblock:8, jpg:8, png:8, zip:8, zip_empty:8 | filesystem |
| `0x398000000` | `0x39C000000` | 67108864 | 4.2918 | 57.35 | db_text:5, ext_superblock:8, jpg:4, png:8, wav:1, zip:8 | filesystem |
| `0x39C000000` | `0x3A0000000` | 67108864 | 6.3572 | 30.47 | db_text:6, ext_superblock:8, jpg:3 | filesystem |
| `0x3A0000000` | `0x3A3E00000` | 65011712 | 4.9565 | 8.94 | db_text:8, ext_superblock:8, jpg:4, png:1 | filesystem |