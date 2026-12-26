# CD-20261221-098 — Estadísticas de sistemas de archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-098.json) · [Base](https://github.com/DeRootty/maGNUx/commit/7d934b42a2cf4a9a1e23ff98bff8a286dcedf8bc)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 480 de 501 (95,81 %). Quedan 21 pendientes.

## CD-20261221-098-01 — [statfs(2)](../statfs.md) · [Original roff](../original/statfs.2)

El borrador invertía el significado de ST_NODEV (permitir en lugar de prohibir), deformaba la prohibición de ejecutar programas de ST_NOEXEC y omitía el identificador atime en ST_RELATIME. Era impreciso en la resolución de rutas, ENOMEM, la identificación unívoca de archivos mediante f_fsid e ino, la restricción de f_fsid al superusuario por motivos de seguridad y el significado de filehandle para NFS. También deformaba la distinción de llamadas y funciones envoltorio, la ampliación de campos y el tipo unsigned int.

Se cotejaron statfs y fstatfs, la recomendación de statvfs salvo necesidad de f_type, los 12 campos de la estructura aproximada y sus tipos, las 84 constantes de tipo de sistema de archivos y sus valores hexadecimales en el mismo orden, los diez bits de opciones de montaje (incluidas las prohibiciones de ST_NODEV, ST_NOEXEC y ST_NOSYMFOLLOW, los bits set-user-ID/set-group-ID y atime relativo a mtime/ctime), el cero de campos no definidos, el retorno y los doce errores. Se restituyeron los tipos de f_fsid y las cabeceras según cada sistema, la identificación unívoca del archivo, la restricción de seguridad y sysfs, las variantes statfs64/fstatfs64 y sus envoltorios, la recomendación de LSB, las notas de __fsword_t, y el intervalo inclusivo Linux 2.6.38–3.1 del fallo ENOSYS sobre pipe. Se conservó la evidencia del cribado parcial.

Se conservan literalmente la estructura aproximada con f_spare[xxx], el tipo interno __fsword_t y la formulación histórica del original acerca de ST_MANDLOCK, sin certificarlos como ABI compilable ni verificar disponibilidad de opciones en Linux 6.18.66. La referencia statvfs(2) se mantiene en el contexto de la comparación histórica entre sistemas, sin presentarla como una llamada al sistema Linux. Se conservan en el roff los comentarios históricos sobre ST_NOSYMFOLLOW y los commits de introducción y corrección del fallo fstatfs. Los cuatro bloques se preservan sin ejecución.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `SEE ALSO`), una subsección y cuatro bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `c0af0158f9a8f3c285a2a4e794c52719e517b818` | `174521dd80181470d752bde78d77dcc98f1bd5a478ef3f90ef1003e92ebbcaec` |
| Traducción anterior | `aadeb03f68741ca49094cbcd925f52893dc5f9de` | `5e82939ba85641e0290339d7860424e7c2a0555bd1112b8a64da079f8a6bf177` |
| Traducción revisada | `1627f541a4ad42f983f11d31479cdf6e4416e320` | `f9370595545ab16becd4fbe67ee120ede0ac2119e2a4e5708e665980e7821279` |

Se contrastaron los 97 manifiestos anteriores: sus 479 entradas corresponden a páginas únicas y ninguna corresponde a statfs(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y la evidencia del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
