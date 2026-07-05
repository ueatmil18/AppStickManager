# Package Hunter Report

- Imagen: `D:\Proyectos2026\appstickmanager\imagenes\MIIAMGEN.img`
- Tamano del archivo: 15634268160 bytes
- Inicio del rango: 2013265920 (`0x78000000`)
- Fin del rango: 5704253440 (`0x154000000`)
- Bytes analizados: 3690987520
- Advertencia: modo solo lectura

## Resumen por tipo
| Tipo | Coincidencias | Truncadas |
| --- | ---: | ---: |
| cramfs | 3 | 0 |
| gzip | 32 | 0 |
| sqlite | 1 | 0 |
| squashfs | 6 | 0 |
| zip | 3 | 8778 |
| zstd | 1 | 0 |

## Hallazgos
| Offset | Offset hex | Tipo | Tamano estimado | Cabecera | Cabecera hex | Firma | Confianza | Notas |
| ---: | --- | --- | ---: | --- | --- | --- | --- | --- |
| 2017246840 | `0x783CBE78` | gzip | - | `.... ...!..."...#...$...%...&...` | `1F8B0800208B0800218B0800228B0800238B0800248B0800258B0800268B0800` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 2021711872 | `0x7880E000` | zip | 66466564 | `PK...........U.Zkx.\......&...Di` | `504B0304140000000800AE9A2E55B45A6B78E85C040000001000260000004469` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 2085347967 | `0x7C4BE27F` | gzip | - | `.....v4..{.f.....>.f*.l.'.......` | `1F8B0814027634A8E67BBD66821F89F2803E15662AC56CDC27D206DD96B018F7` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 2088198144 | `0x7C776000` | zip | 67007993 | `PK...........UK...X..... .....At` | `504B0304140000000800AD9A2E554BD294D558AE0A00000020001E0000004174` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 2155225088 | `0x80762000` | zip | 66614884 | `PK...........U................To` | `504B0304140000000800AF9A2E558CDED1B0DBCC0600000010001C000000546F` | `PK0304` | alta | ZIP analizado leyendo solo el directorio central. |
| 2162203350 | `0x80E09AD6` | cramfs | 176957424 | `E=.(.'..@..+.\o..'...O...g<.+Ngr` | `453DCD28F0278C0A40A2A82BFC5C6FF3F827F81FF54FB4F2A1673CF92B4E6772` | `453DCD28` | alta | Tamano estimado por campo size del superblock. |
| 2317623176 | `0x8A241F88` | gzip | - | `...........b..I....q}0.L..m.a.!.` | `1F8B0818A001D5B8CE170962E40A4912E2D4CB717D30AC4C840A6DB361B3210F` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 2486402093 | `0x94337C2D` | gzip | - | `.........N..c...o.@.n.ss.....=.W` | `1F8B0810BBC2A4BD914EBC85630CE3136F19409B6E1E737384C7EBA6E23DC057` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 2520332232 | `0x963937C8` | gzip | - | `.......N........HAm...|..?...9*.` | `1F8B0800DC01F74EFB1CB9E18EEBB1D048416D0D8CE47CF6A43FFAF0F1392A9D` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 2588690393 | `0x9A4C47D9` | gzip | - | `.........Cx.i...Ne..\q...o..y...` | `1F8B081AC2DFB510EA4378D269CD95834E65E1B55C71A9DA9A6F0FE479F6B0B0` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 2675695607 | `0x9F7BDFF7` | squashfs | 17216191000183309905 | `hsqs.<....!....5xx_...{..u...._.` | `68737173053CB39FF8FE21C3DDCCFE3578785FC6C3B87B858D759EE59EE95FF9` | `hsqs` | alta | Tamano estimado por bytes_used del superblock. |
| 2724464544 | `0xA26407A0` | cramfs | 2606581724 | `(.=E.G].).C.....5.....:...G.(<.+` | `28CD3D45DC475D9B298D43E18EADB7E7358AFEBE9F9B3A0D880047A3283CD42B` | `28CD3D45` | alta | Tamano estimado por campo size del superblock. |
| 2970964862 | `0xB115537E` | gzip | - | `.......q>..F... ...!...D.J....v.` | `1F8B081BC592F8713E99E346B8A3BB20FB9E9921DEC3D644CF4A2EE794F07607` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3025171961 | `0xB45075F9` | gzip | - | `....4N.Am..%59'.......K.<...o..T` | `1F8B081C344EFF416DCD8825353927118EADFF12B9094BC93C1A94E66FF5D954` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3029116773 | `0xB48CA765` | gzip | - | `....4N.Am..%59'.......K.<...o..T` | `1F8B081C344EFF416DCD8825353927118EADFF12B9094BC93C1A94E66FF5D954` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3031713656 | `0xB4B44778` | gzip | - | `....4N.Am..%59'.......K.<...o..T` | `1F8B081C344EFF416DCD8825353927118EADFF12B9094BC93C1A94E66FF5D954` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3032367335 | `0xB4BE40E7` | gzip | - | `....4N.Am..%59'.......K.<...o..T` | `1F8B081C344EFF416DCD8825353927118EADFF12B9094BC93C1A94E66FF5D954` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3037011977 | `0xB5052009` | gzip | - | `....4N.Am..%59'.......K.<...o..T` | `1F8B081C344EFF416DCD8825353927118EADFF12B9094BC93C1A94E66FF5D954` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3082965592 | `0xB7C25258` | gzip | - | `......;...."...?....C.m..bU.w.W.` | `1F8B0812EBDC3B12D9E0D522867FD43FB60CCA9E43C26D0E906255A9779D57B3` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3326356631 | `0xC6442C97` | squashfs | 5613405872614910313 | `qshs..O.....fzMX..Z.....^......4` | `71736873DA824F97D6D5B587667A4D58DA1E5AF7D7CC05A15EEDC6A1C0D2BF34` | `qshs` | alta | Tamano estimado por bytes_used del superblock. |
| 3452323744 | `0xCDC647A0` | cramfs | 2606581724 | `(.=E.G].).C.....5.....:...G.(<.+` | `28CD3D45DC475D9B298D43E18EADB7E7358AFEBE9F9B3A0D880047A3283CD42B` | `28CD3D45` | alta | Tamano estimado por campo size del superblock. |
| 3791279940 | `0xE1FA5744` | gzip | - | `.......0.I...Y9...}...1.o.`:._]=` | `1F8B081BC30CBA30114987ADA15939A3C5CE7D1D82D5319F6FA4603AA15F5D3D` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3850647292 | `0xE58436FC` | gzip | - | `....,..V...v.9.,..EH......F...,J` | `1F8B081F2CA3CC56FAADE076AC399C2C82F54548F7F796FCD6E346950AD62C4A` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 3902870479 | `0xE8A113CF` | gzip | - | `.....v@;^.....;.Q../..i0......._` | `1F8B081BFE76403B5ED6EEDF0C1B3BA351F6F22FE6046930F0A7F21D00CAE85F` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4029523468 | `0xF02DA60C` | gzip | - | `........I....d...!7.P.q....G(..1` | `1F8B081B03D3CA8849061908D064C71BC5213788501871A08405DA4728C40E31` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4046072049 | `0xF12A28F1` | gzip | - | `....."....3`Q....YN...8.=.......` | `1F8B0814BD22DE0780D43360517F1F0EE9594E1219EE38ED3D18DD16EFA4F1C9` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4115259697 | `0xF549E131` | zstd | - | `(./.b.0...............UI....C...` | `28B52FFD62E130E7B3C4A1F47F87D3B4B1CAE9D586085549A593BD934309C0B2` | `28B52FFD` | alta | Firma Zstandard detectada; tamano no inferido sin procesar el frame. |
| 4179731804 | `0xF921A55C` | squashfs | 5507252420527956936 | `sqsh.....g..D>..PB.N..R("@....Hk` | `73717368F6D7AFB9D967F9E9443EE4F95042124E021552282240FA92E114486B` | `sqsh` | alta | Tamano estimado por bytes_used del superblock. |
| 4195304643 | `0xFA0F44C3` | squashfs | 11428199168126611096 | `hsqs.........)..f.7G...^.^.....>` | `687371738CB994F98BE99BE98729C41C660E3747989F995E985E99DE98DE993E` | `hsqs` | alta | Tamano estimado por bytes_used del superblock. |
| 4274023203 | `0xFEC06B23` | squashfs | 4129521917428954945 | `qshsH~|,.x....rO....g...2]..et..` | `71736873487E7C2CFC78F8E0ED7F724FB8DFB3BF679FC88A325DB1A76574DBDD` | `qshs` | alta | Tamano estimado por bytes_used del superblock. |
| 4292363287 | `0xFFD84417` | gzip | - | `.......)....Z.......H-d..'...9..` | `1F8B080BD8E6B329E907FE1C5AE6CF891FF38793482D64E0CF2791CBFC39161A` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4557150288 | `0x10FA09850` | gzip | - | `.....<..'.(B....[f9..f...&..7JJx` | `1F8B0819C83C960D27A8284203E2CC9E5B66397FBF66D6D48726970E374A4A78` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4559438871 | `0x10FC38417` | gzip | - | `.........v....`0G.....-O ....+%.` | `1F8B0806CDB2E7BEFD761FD8C9FE6030479206DCB7EC2D4F20B0E2CDF52B2512` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4622150155 | `0x113806A0B` | gzip | - | `.....S.u....I.8..RQ@.Tm..YD...BD` | `1F8B080FC653CF75B3108BA049C238CF11525140EA546DBDE65944DC8FD44244` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4717422223 | `0x1192E268F` | gzip | - | `.....m...w.....V...n.......G\.).` | `1F8B081C0F6DA702E977A0ECE6B4D756B51AAC6EDEF1B2C6A28A0C475CCC2916` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4731907381 | `0x11A0B2D35` | gzip | - | `......}..1.Pk.,|....h....|6..U'.` | `1F8B0819EA8D7D9BC7311C506B8F2C7CDDD0BDCC68F89EE6F57C361DD05527C3` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 4829443050 | `0x11FDB73EA` | squashfs | 4129521917428954945 | `qshsH~|,.x....rO....g...2]..et..` | `71736873487E7C2CFC78F8E0ED7F724FB8DFB3BF679FC88A325DB1A76574DBDD` | `qshs` | alta | Tamano estimado por bytes_used del superblock. |
| 5039308993 | `0x12C5DC0C1` | gzip | - | `......BpE4]HK...M./..g.J-...b%q.` | `1F8B080916A5427045345D484B9906FD4D822FE1D667104A2D010E1862257194` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 5125481612 | `0x13180A48C` | gzip | - | `.....<.$.m.D...W........_..\.P.G` | `1F8B081BAE3CC924186D1844BAE8C05783AFAD94869EB78F5FA4EF5CF8500F47` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 5199429632 | `0x135E90000` | sqlite | 8192 | `SQLite format 3......@  ........` | `53514C69746520666F726D617420330010000101004020200000000900000002` | `SQLite format 3\x00` | alta | Tamano estimado por page_size * page_count. |
| 5242891457 | `0x138802CC1` | gzip | - | `.....x....f../...ji$F...V...K"..` | `1F8B0800EA78C8CA1BDE66E5042FE8EAEC6A6924469307E4560502804B221F0B` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 5265414541 | `0x139D7D98D` | gzip | - | `.......:C.......h]..P.IT.....Te.` | `1F8B0803E219DA3A43DBA1AE0217DBD7685DBFB1508849540DFDD38C0F5465FF` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 5281137957 | `0x13AC7C525` | gzip | - | `.......@..........T.^.......A_d.` | `1F8B0812BC838240B9AD0BFECAC0CF08058154D95EDC11A2B2EFE587415F64D3` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 5484110731 | `0x146E0E38B` | gzip | - | `....fZ...E....M.TeJ....I...p.a"/` | `1F8B080A665A9CA89745D11AD6864DD754654AD3F49C0149190C87709C61222F` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 5497459740 | `0x147AC941C` | gzip | - | `...........>......|...$...+o=...` | `1F8B080CFA1618ACCFEB8B3E0406168D1AF17C1CA7C524990DC22B6F3DB3CC08` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |
| 5597587550 | `0x14DA4685E` | gzip | - | `.....^H.1.(f.H.h..8......[v.+.F.` | `1F8B0817C75E480431CB2866EB48E368D3B938A8A2A9DD1AAD5B76C92BDF4681` | `1F8B08` | alta | Firma GZIP detectada; tamano no inferido sin procesar el stream. |

## ZIP central directory

### ZIP en `0x7880E000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 1
- Offset del directorio central: 2022036104
- Tamano del directorio central: 102

### ZIP en `0x7C776000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 1
- Offset del directorio central: 2088785273
- Tamano del directorio central: 106

### ZIP en `0x80762000`
- Estado: EOCD encontrado, pero no se pudieron leer entradas del directorio central.
- Cantidad de archivos: 3
- Offset del directorio central: 2155287980
- Tamano del directorio central: 162