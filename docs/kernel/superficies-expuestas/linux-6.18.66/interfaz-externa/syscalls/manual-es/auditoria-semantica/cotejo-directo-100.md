# CD-20261221-100 — Estado ampliado de archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-100.json) · [Base](https://github.com/DeRootty/maGNUx/commit/e47560b80fec17038019dac109d7c6675e238732)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 482 de 501 (96,21 %). Quedan 19 pendientes.

## CD-20261221-100-01 — [statx(2)](../statx.md) · [Original roff](../original/statx.2)

El borrador deformaba las rutas y condiciones de identificación, el automontaje, la sincronización de atributos remotos, la tabla de máscaras (perdía el operador & en STATX_MODE y rompía la expresión OR de STATX_ALL en columnas), y truncaba la advertencia de UINT_MAX. Era impreciso en el significado de bits no válidos y valores ficticios, las marcas temporales, los bloques, la alineación de E/S directa, los límites de escritura atómica y los atributos de archivo. Traducía fs-verity como «frivolidad», torn-write como escritura rota o rotatoria, y confundía las instrucciones CPU de almacenamiento y vaciado de caché y el hecho de eludir la caché de páginas.

Se cotejaron los prototipos y las dos estructuras, la autorización de búsqueda en los directorios frente a la ausencia de permisos en el propio archivo, las cuatro formas de identificar el destino, AT_EMPTY_PATH y NULL desde 6.11, los indicadores de resolución y los tres modos de sincronización, las 20 constantes de máscara con operadores exactos de tipo/modo y STATX_ALL, y la advertencia de no usar UINT_MAX sin más. Se precisaron los bits solicitados y válidos, los campos no representables, los valores ficticios, la no simultaneidad de los campos, los tamaños y unidades, las cuatro marcas temporales, los IDs de montaje y dispositivos, las alineaciones de E/S directa incluidas sus relaciones de cero y desigualdades, el subvolumen, los límites de escritura con protección frente a torn writes y sus versiones, los nueve indicadores de atributos con las garantías de fs-verity, inmutabilidad, anexado, DAX frente a O_SYNC y MAP_SYNC, el retorno, las diez entradas de errores, incluido STATX__RESERVED=0x80000000U y la excepción NULL, y los estándares, la historia y referencias. Se conservó la sustancia del pasaje previamente corregido sobre la máscara de campos devueltos.

Se conservan los cuatro bloques literales de sinopsis y estructuras ilustrativas sin espacio reservado ni relleno. Se conserva la mención stat() en el ejemplo de campos stx_mode/stx_uid y el paréntesis stx_dio_offset_align junto a STATX_DIO_READ_ALIGN porque así aparecen en el roff, pese a la posible incongruencia con statx() y stx_dio_read_offset_align en el resto del texto. No se convierte la afirmación de STATX_ATTR_ENCRYPTED en un requisito distinto del que expresa la fuente. Se preservan en el roff los comentarios históricos sobre commits y la nota de i_mutex. Los tipos y la disponibilidad por sistema de archivos y versión no se certifican en ejecución.

Se cotejaron los nueve apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `SEE ALSO`), tres subsecciones, cuatro bloques literales y las 20 filas de la tabla de máscaras.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `049d51df3527504567a6be7c44521416854441b2` | `dba127075902b48124c1007257046eaee61468b21b38c16db3008dd78d7a944c` |
| Traducción anterior | `fe905fe5c42035d70aeeca17d804e5e5288da118` | `fb4c12a0e7e8591eb70fe4b973ab75fb6f01d4ac0b5160e5beaa8426bad446f4` |
| Traducción revisada | `38be833865408c4d884c467b6cd2e5ebbcabb4af` | `5fc3f314ca6abfaf347b3e44cf6bee26dbcc61227e331a6167679fe3b1e2b82f` |

Se contrastaron los 99 manifiestos anteriores: sus 481 entradas corresponden a páginas únicas y ninguna corresponde a statx(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y la evidencia del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
