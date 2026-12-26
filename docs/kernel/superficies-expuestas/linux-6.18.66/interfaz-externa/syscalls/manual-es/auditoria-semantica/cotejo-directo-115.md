# CD-20261222-115 — Correspondencias físicas del sistema de archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-115.json) · [Base](https://github.com/DeRootty/maGNUx/commit/5efd18572d6956d48f1f093e7f48b1b5668c373f)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 497 de 501 (99,20 %). Quedan 4 pendientes.

## CD-20261222-115-01 — [ioctl_fsmap(2)](../ioctl_fsmap.md) · [Original roff](../original/ioctl_fsmap.2)

El borrador confundía registros de inodos con ausencia de registros, journal con revista, extensiones con otros conceptos y deformaba la relación entre dirección física, desplazamiento lógico, identificador de propietario y unidades de medida. También presentaba formulaciones imprecisas en las claves, el recorrido y la terminación de la consulta, las banderas y las condiciones de errores.

Se cotejaron las diez secciones y cuatro subsecciones: las estructuras fsmap_head y fsmap, sus campos de entrada y salida, campos reservados, fmh_count=0, fmh_entries, claves mínima y máxima, continuación del recorrido, orden de registros, direcciones físicas y desplazamientos lógicos en bytes, identificadores de dispositivos, propietarios, seis banderas FMR_OF y valores especiales genéricos, XFS y ext4. Se restituyeron los registros de inodos XFS_FMR_OWN_INODES y EXT4_FMR_OWN_INODES, el journal, los mapas de bits, las condiciones de acceso y los siete errores. Se preservaron el ejemplo, la historia, la autoría y la licencia.

El original menciona fmr_block al explicar la clave de continuación, aunque declara fmr_physical en la estructura; se reproduce esa mención y se registra la incoherencia sin modificar el roff. La descripción de dev_t, el comentario de fmh_count y las distintas enumeraciones de los campos que ordenan las claves se preservan tal como se presentan. La sección de retorno especifica únicamente el error; no se añade un retorno exitoso no documentado. CAP_SYS_ADMIN se presenta como recomendación de la fuente, no como condición universal certificada.

Se cotejaron los diez apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `EXAMPLES`, `SEE ALSO`), cuatro subsecciones y tres bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `79d831dac930984695f431c324f34d2a29ebd429` | `19da39fdd40b366cc37775fec17cd80c923998d8ffa021f6a2e21d268da06b3f` |
| Traducción anterior | `5084c0600fe9ae1c1c06dd929d7da79fc0865ccf` | `a68b1415d671f6666326250fe65a636eb46ec96ab9d7850f51f14eb888b44b67` |
| Traducción revisada | `4082045635fa0f8b2146a254d2b9b803d2e540c4` | `cb80178dd2be97915e9962fc9024bc4d53e3c7fc3ce2fa0817a0b392f46e0682` |

Se contrastó el inventario de los 114 manifiestos anteriores: sus 496 entradas corresponden a páginas únicas y ninguna corresponde a ioctl_fsmap(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
