# CD-20261222-110 — Estructura de atributos del sistema de archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-110.json) · [Base](https://github.com/DeRootty/maGNUx/commit/e4f464c729717231dec3ad20f907a1f568d4dcd7)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 492 de 501 (98,20 %). Quedan 9 pendientes.

## CD-20261222-110-01 — [file_attr(2type)](../file_attr.md) · [Original roff](../original/file_attr.2type)

El borrador deformaba los conceptos de extensión de datos, sugerencia de tamaño de asignación, copia en escritura, número de extensiones de solo lectura y agrupación por identificador de proyecto. Traducía fs-verity como frivolidad y omitía que las comparaciones de nombres distinguen o no entre mayúsculas y minúsculas. Era impreciso en las escrituras, las opciones exclusivas de directorios y las condiciones de soporte.

Se cotejaron las cinco secciones y tres subsecciones, la estructura file_attr con sus cinco campos, la máscara FS_XFLAG_*, las sugerencias de tamaño en bytes, el campo fa_nextents de solo lectura rellenado por file_getattr e ignorado por file_setattr, las cuotas de proyecto y CoW. Se restituyeron los once indicadores generales, los cuatro exclusivos de directorios y cinco de solo lectura (incluidos DAX, filestream, fs-verity, CASEFOLD y CASENONPRESERVING), la advertencia de que no todos los sistemas de archivos admiten todos los indicadores, las versiones Linux v6.17 y v7.2 y las referencias.

El original consigna la introducción de file_attr en Linux v6.17 y de FS_XFLAG_CASEFOLD y FS_XFLAG_CASENONPRESERVING en Linux v7.2; se conserva esta distinción y no se atribuyen los dos últimos indicadores a Linux v6.18.66. Se conserva el uso de tipos u64/u32 en la sinopsis sin convertirlo en una certificación de los encabezados de usuario de la versión objetivo. La disponibilidad por sistema de archivos y el comportamiento de cada indicador no se comprobaron en ejecución.

Se cotejaron los cinco apartados del original (`NAME`, `SYNOPSIS`, `DESCRIPTION`, `HISTORY`, `SEE ALSO`), tres subsecciones, cinco campos, veinte indicadores y dos bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `bbe7b508f9a0db27f8aa4542cbfa8a4b1cf59ce9` | `cbfe46d22b55213cd0db354143673a5983fe97c9afec22b55c5bfcba97475a21` |
| Traducción anterior | `cacdfda41601a0c74860f9e1150131d50e889447` | `e9584251211b086810cf0a8440ff3817d5f40b68ab9da3d3f91db9d59900b01d` |
| Traducción revisada | `a7c900a73260788bcdb60ab1eb4413630257a259` | `f5be294b4d35cf77fab093261f101da5f7ede79a58e57d26682ed4d33eb2b40c` |

Se contrastó el inventario de los 109 manifiestos anteriores: sus 491 entradas corresponden a páginas únicas y ninguna corresponde a file_attr(2type). Se conservaron el roff, la autoría y la licencia. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
