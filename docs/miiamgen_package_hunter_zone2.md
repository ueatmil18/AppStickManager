# Package Hunter Report

- Imagen: `D:\Proyectos2026\appstickmanager\imagenes\MIIAMGEN.img`
- Tamano del archivo: 15634268160 bytes
- Inicio del rango: 5771362304 (`0x158000000`)
- Fin del rango: 9932111872 (`0x250000000`)
- Bytes analizados: 4160749568
- Advertencia: modo solo lectura

## Resumen por tipo
| Tipo | Coincidencias | Truncadas |
| --- | ---: | ---: |
| cpio | 1 | 0 |
| cramfs | 1 | 0 |
| gzip | 25 | 0 |
| sqlite | 2 | 0 |
| squashfs | 6 | 0 |
| zip | 3 | 9123 |

## Hallazgos
| Offset | Offset hex | Tipo | Tamano estimado | Cabecera | Cabecera hex | Firma | Confianza | Notas |
| ---: | --- | --- | ---: | --- | --- | --- | --- | --- |
| 5774479884 | `0x1582F920C` | sqlite | 8192 | `SQLite format 3......@  ........` | `53514C69746520666F726D617420330010000101004020200000000700000002` | `SQLite format 3\x00` | alta | Tamano estimado por page_size * page_count. |
| 5774537228 | `0x15830720C` | sqlite | 8192 | `SQLite format 3......@  ........` | `53514C69746520666F726D617420330010000101004020200000000800000002` | `SQLite format 3\x00` | alta | Tamano estimado por page_size * page_count. |
| 5774925824 | `0x158366000` | zip | 66784008 | `PK...........!.?Y.............nw` | `504B030414000608080000BC98219B3F591C16000000140000000A0000006E77` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 5841977344 | `0x15C358000` | zip | 39245329 | `PK...........!.r.,............ph` | `504B030414000608080000BC9821B072F72C06000000140000000B0000007068` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 5881335188 | `0x15E8E0D94` | gzip | - | `......&.........M9...[.{....PU^.` | `1F8B081F00A426EDA4C4A7DDDD871F134D398ABCD15B0D7B97A9B2B850555EB6` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 5881462784 | `0x15E900000` | zip | 44540444 | `PK...........!.of-l..... .....sf` | `504B030414000200080000BC98210B6F662D6CC30500000020000E0000007366` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 5927667829 | `0x161510875` | cramfs | 2665323999 | `(.=E.....|..Bh.X...&.'.y.?]."L.v` | `28CD3D45DF9DDD9ED67CE1DB42681158D4A0B326D4271379903F5DEB224CF076` | `28CD3D45` | alta | Tamano estimado por campo size del superblock. |
| 6105991296 | `0x16BF20880` | gzip | - | `....n............-.n...~..L...{&` | `1F8B081E6E8DD7EDBEB5DDACDDC095B6CA2DCD6EF6BBFD7ED6D24CE31F147B26` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 6568314875 | `0x1878087FB` | gzip | - | `......;...."...?....C.m..bU.w.W.` | `1F8B0812EBDC3B12D9E0D522867FD43FB60CCA9E43C26D0E906255A9779D57B3` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 6800434677 | `0x1955665F5` | gzip | - | `....@....5=.7.$0THPH..K..K..\*..` | `1F8B081240FA048918353D1237DA243054485048C8E04BC8F84BB2895C2AB7D7` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 6990509404 | `0x1A0AAB55C` | gzip | - | `.....nk.q..l.5..y.5.........k..f` | `1F8B0805D86E6B8271A7806CA5351CA479C935F8BADFAAFFA8968C166B1BB966` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7075904168 | `0x1A5C1BAA8` | gzip | - | `.....k...:x...e.Fc........@.+.4]` | `1F8B0812C86B02E6F23A78E5B2CB65074663FF06C2B00CD0D90040872BF0345D` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7160644288 | `0x1AACEC2C0` | gzip | - | `......p.......G.%..4..E....z....` | `1F8B0800E708708A00E01CC1C0EC471725FA9234E90C45FFDDD5B07AC2FC9DFB` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7341373928 | `0x1B59479E8` | gzip | - | `.....uy...'...F&...../.Nk..1~.x.` | `1F8B080DBC7579C4B70A27CDAE844626C3C017D0CA2FF64E6B02C6317E167808` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7383740746 | `0x1B81AF14A` | gzip | - | `......nY.aP.s.?..d.....d......7.` | `1F8B080404C26E590261509A73B03F00FA640780B6C30564FBFDD5BCF78D37F9` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7479480505 | `0x1BDCFD0B9` | gzip | - | `....N-.....*.w.........C.Q.w.8v.` | `1F8B08194E2DE7B29904AA2AC777DFF9B0E509C5A5CB9743B851A977EC3876DA` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7495501834 | `0x1BEC4480A` | gzip | - | `....^s.y.9....Q...{F...l.t......` | `1F8B08075E73937907391F8310BB51FCB4007B46D4CBB16CF874FEF994FCC88E` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7638043258 | `0x1C7434A7A` | gzip | - | `......D..>....2....a......j.....` | `1F8B0814F3AF44CD923E1D950A0D320FEEDDE361C7DCB9808CDD6AA3B1D506F2` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7649936467 | `0x1C7F8C453` | gzip | - | `.....A..#.y?...a..sp.T.o..u}....` | `1F8B0814F341F9CE23E3793FF107E161980573700B54FF6FB390757D0A96C31A` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7842974332 | `0x1D37A4A7C` | gzip | - | `.....~...{.....r.I...B;"...."...` | `1F8B080BEA7EEE15917BCFAADC86B772B94987B5C1423B22A4EFA1EC22B8B617` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 7863975046 | `0x1D4BABC86` | squashfs | 10020024027530970753 | `sqsh.&~....cO.....{y.&./..5..6d.` | `73717368EE267ED185D6AA634F87F683BCE17B79E726EF2FE50C35F1933664FE` | `sqsh` | alta | Tamano estimado por bytes_used del superblock. |
| 8188584114 | `0x1E813E0B2` | gzip | - | `.........i.....O.G..1#C...)...*.` | `1F8B080A8C0314B5A4699AA486BD0D4FA3478702312343A5129629C0ACF02A14` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 8461506712 | `0x1F8585898` | gzip | - | `.....*.n,.<(p{9..".I..[..Sv...f.` | `1F8B08069C2AB66E2C033C28707B39E0F622934981C95BE8F45376BBE2E66695` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 8507040027 | `0x1FB0F211B` | gzip | - | `......0k........%..nl|........Q.` | `1F8B08058EB8306BEA1CE918C1D887F425FCF06E6C7C86A519CDBE97F50051AE` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 8507762919 | `0x1FB1A28E7` | gzip | - | `....n.....8............2..z.FY..` | `1F8B08136E0CA00EA6F23888F0A703B081B3B884D2ACAA32DEAF7AAD4659E898` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 8909789336 | `0x213109898` | gzip | - | `.....*.n,.<(p{9..".I..[..Sv...f.` | `1F8B08069C2AB66E2C033C28707B39E0F622934981C95BE8F45376BBE2E66695` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 9267304571 | `0x2285FD87B` | squashfs | 14580254321003304569 | `hsqt.'[\N}.3...S.m.]..wfO.,..J..` | `68737174B6275B5C4E7DF43391F69153C56DE75D92A177664FA62C14B14A93CC` | `hsqt` | alta | Tamano estimado por bytes_used del superblock. |
| 9267509371 | `0x22862F87B` | squashfs | 14580254321003304569 | `hsqt.'[\N}.3...S.m.]..wfO.,..J..` | `68737174B6275B5C4E7DF43391F69153C56DE75D92A177664FA62C14B14A93CC` | `hsqt` | alta | Tamano estimado por bytes_used del superblock. |
| 9312835226 | `0x22B16969A` | squashfs | 3756630195130346926 | `hsqs6..k.....Q~..fu..n.F.M*}...%` | `68737173360DE56BB6D513D08A517E1F186675BB936E8646FB4D2A7D7F140F25` | `hsqs` | alta | Tamano estimado por bytes_used del superblock. |
| 9453144920 | `0x233738B58` | gzip | - | `.....~!T.I..$:.......n...2..\Z..` | `1F8B081AE87E2154BC4916E1243AC092D1C8B286C76EBCBB1032D0845C5A8BA4` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 9486818331 | `0x235755C1B` | squashfs | 14950634608134043022 | `qshsR....-~..f...y.y.y...mt...P.` | `7173687352F3C5969B2D7EE6D166CAFC907989798D79BBD9AF6D741BD5F650DB` | `qshs` | alta | Tamano estimado por bytes_used del superblock. |
| 9641147974 | `0x23EA83E46` | gzip | - | `.......`...Px..y......)@.;...,`.` | `1F8B080106D787608CA6B0507898BF79979E8C000B7F29400F3BF909B82C60FC` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 9703928529 | `0x2426632D1` | gzip | - | `....B.q.......1..(Q..,..!BS YN..` | `1F8B0812428871C4F895C484B3043181982851FE142CCB0C21425320594EAC9A` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 9800883427 | `0x2482D9CE3` | gzip | - | `....1......CN.q....../.{...2..-j` | `1F8B081031C7EF11EAB11A434EE171CD039D199DD62FE37BF7ACFE32ABA42D6A` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 9820207743 | `0x249547A7F` | squashfs | 1418426786089374426 | `qshs.....]...K.O.......7zwF...*.` | `71736873ECD091198D5DE8ED034B194FBDBA0EDC88998A377A77468E7FF52AA9` | `qshs` | alta | Tamano estimado por bytes_used del superblock. |
| 9877731527 | `0x24CC238C7` | gzip | - | `....^.G..u..l/....K.x=......M..T` | `1F8B08045EC347CB8A75960A6C2F84C9DEF94BBE783DAEB6BEA683FF4D08C154` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 9878304610 | `0x24CCAF762` | gzip | - | `....^.G..u..l..d..%_.=..}M..M..T` | `1F8B08045EC347CB8A75960A6C15C264EFFC255FFC3DAEF67D4D077F4D08C154` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 9917624998 | `0x24F22F2A6` | cpio | - | `07070140404444444444414074%4%%%4` | `3037303730313430343034343434343434343434343134303734253425252534` | `070701` | alta | Firma CPIO detectada. |

## ZIP central directory

### ZIP en `0x158366000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 3
- Offset del directorio central: 5775403601
- Tamano del directorio central: 161

### ZIP en `0x15C358000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 23
- Offset del directorio central: 5880844433
- Tamano del directorio central: 1364

### ZIP en `0x15E900000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 1
- Offset del directorio central: 5881594302
- Tamano del directorio central: 72