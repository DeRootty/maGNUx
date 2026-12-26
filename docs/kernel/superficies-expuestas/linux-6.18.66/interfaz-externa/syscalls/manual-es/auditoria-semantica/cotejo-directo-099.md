# CD-20261221-099 — Estado de un montaje

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-099.json) · [Base](https://github.com/DeRootty/maGNUx/commit/1e5e51eb6ce83974f8d583a18aea78aca67cc2d4)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 481 de 501 (96,01 %). Quedan 20 pendientes.

## CD-20261221-099-01 — [statmount(2)](../statmount.md) · [Original roff](../original/statmount.2)

El borrador deformaba la consulta del estado de montaje y la relación de espacios de nombres, el tamaño de las estructuras, las operaciones ioctl para identificar espacios ajenos, la consulta por descriptor de archivo, el desmontaje diferido y el estado de indicadores (traducidos como montados o desmontados), las combinaciones OR bit a bit y los desplazamientos hacia cadenas terminadas en nulo. La prohibición de establecer req.param a UINT_MAX acababa truncada. También confundía la dirección de la propagación y las correspondencias UID/GID, y empleaba «retratar» en lugar de reintentar tras EOVERFLOW.

Se restituyeron la ausencia de envoltorio glibc, CAP_SYS_ADMIN en el espacio de nombres de usuario, la relación de filiación del espacio de montaje ajeno («should» en la fuente), los campos de mnt_id_req y las consultas por identificador o descriptor con sus versiones, la ausencia de los indicadores de punto y espacio de nombres tras MNT_DETACH, las 15 constantes solicitadas/obtenidas y la advertencia de no usar UINT_MAX sin más. Se cotejaron los campos de statmount, sus desplazamientos, recuentos, cadenas y bytes nulos, los IDs antiguos y únicos, la máscara de campos realmente válidos frente a los solicitados, las opciones del superbloque, propagación y atributos del montaje, las opciones de seguridad, las condiciones de resolución de las correspondencias UID/GID en el espacio de usuario del llamante, la máscara admitida, el retorno, las once entradas de errores, estándares y referencias.

Se conservan los cinco bloques literales, incluido el prototipo mostrado como int syscall y las estructuras ilustrativas que omiten espacio reservado y relleno; no se certifica su adecuación como ABI compilable. Se conserva smbuf.parent_mount_id en la igualdad del montaje raíz porque así figura en el roff, aunque el campo declarado es mnt_parent_id. Se mantiene la versión Linux 7.0 indicada para STATMOUNT_BY_FD, incluida la unión con mnt_fd: no se presupone disponibilidad en Linux 6.18.66. También se conserva la formulación de propagate_from del original, sin verificar su significado frente al código del núcleo.

Se cotejaron los ocho apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `SEE ALSO`), dos subsecciones, cinco bloques literales y las 15 filas de la tabla de constantes.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `3244603e611705698e6c37f61759295c876d26ca` | `f63ae0ee07329fdec7f08eb496fb48cad7753d8942f7ba9c30819eca38070ad0` |
| Traducción anterior | `496b62a9d1ab343bb42af7caaba9903247ae4437` | `f94d80efbe1e2caf91ffaa57e8d8ccab1585d2ac1a10393a40110d05545f91f0` |
| Traducción revisada | `5bda5f69f12a6365e6ed541dc0f8c53011685ac0` | `091d37288a10d3320a57a2598dff2712ceb47c955abd3ca0a074f7316c920b9b` |

Se contrastaron los 98 manifiestos anteriores: sus 480 entradas corresponden a páginas únicas y ninguna corresponde a statmount(2). Se conservaron el roff, la autoría y la licencia. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
