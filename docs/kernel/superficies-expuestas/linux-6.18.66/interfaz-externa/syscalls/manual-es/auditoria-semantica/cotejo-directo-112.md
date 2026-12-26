# CD-20261222-112 — Recorrido y selección de indicadores de páginas

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-112.json) · [Base](https://github.com/DeRootty/maGNUx/commit/02d5bd0339c7490fdc921b7c83d532ecb5ed0b22)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 494 de 501 (98,60 %). Quedan 7 pendientes.

## CD-20261222-112-01 — [PAGEMAP_SCAN(2const)](../PAGEMAP_SCAN.md) · [Original roff](../original/PAGEMAP_SCAN.2const)

El borrador confundía obtener y borrar indicadores con conseguir y descifrar, y la operación get con compra. Perdía la condición de respaldo por archivo de PAGE_IS_FILE, la protección contra escritura de PM_SCAN_WP_MATCHING, el identificador flags y, especialmente, la lógica de selección de category_mask y category_anyof_mask. Deformaba la descripción de los punteros y errores.

Se cotejaron las nueve secciones y tres subsecciones, la granularidad PAGE_SIZE, el requisito UFFD_FEATURE_WP_ASYNC y el registro en UFFDIO_REGISTER_MODE_WP para seguimiento de escritura. Se restituyeron los siete indicadores de página, dos operaciones adicionales y la obtención condicionada al búfer de salida. Se distinguieron los doce campos pm_scan_arg: tamaños, direcciones, terminación walk_end=end, salida, límite y las cuatro máscaras de categorías. En particular category_inverted selecciona coincidencia con 0, category_mask descarta si alguna categoría seleccionada no coincide, category_anyof_mask descarta si ninguna coincide y return_mask determina las categorías devueltas. Se preservaron el retorno en error, las cuatro entradas de errores, requisitos de alineación, historia Linux 6.7 y referencias.

El original solo especifica el retorno -1 con errno en caso de error y no define aquí explícitamente el valor de éxito; no se añadió una interpretación no documentada. Se mantiene la expresión categories en EINVAL y la lista de indicadores de esta edición sin extrapolar a otras versiones. La admisión de cada operación y la lógica de selección no se probaron en ejecución en Linux 6.18.66.

Se cotejaron los nueve apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `SEE ALSO`), tres subsecciones, dos estructuras y seis bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `17ca0b7856a4b2719b455ddc42ef1928a9008e91` | `5512419abdbf983c1cbf8aecf5b719a3d231c2a812403ed3350b492b16a08f16` |
| Traducción anterior | `1b1783e248f278a1030bb40c6ea1193172205829` | `93500dae1bdd008993bb18ff0b760a70af3221d0246cd4b19d77937b7e8da5a6` |
| Traducción revisada | `ffa0e7c74564cca70fcef83262781a70aab6f032` | `382a333b0e31972f5f7bb4686aaa83c80d2e0a79df7a5e0eeb0d1bd54acf80d4` |

Se contrastó el inventario de los 111 manifiestos anteriores: sus 493 entradas corresponden a páginas únicas y ninguna corresponde a PAGEMAP_SCAN(2const). Se conservaron el roff, la autoría y la licencia. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
