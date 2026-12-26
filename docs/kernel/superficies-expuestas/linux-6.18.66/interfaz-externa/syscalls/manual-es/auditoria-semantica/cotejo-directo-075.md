# CD-20261221-075 — Identificadores de archivo y de montaje

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-075.json) · [Base](https://github.com/DeRootty/maGNUx/commit/998352fc9a366dea12605f36376d37dbc1874864)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 455 de 501 (90,82 %). Quedan 46 pendientes.

## CD-20261221-075-01 — [open_by_handle_at(2)](../open_by_handle_at.md) · [Original roff](../original/open_by_handle_at.2)

El borrador alternaba «mango», «manija» y «control» para file handle. Traducía invalid como «nulo», omitía la barra final para activar el automontaje y truncaba la búsqueda del punto de montaje. Se distinguieron identificador opaco, identificador de montaje y descriptor abierto. Se recuperaron los dos sentidos de EOVERFLOW, las cuatro combinaciones de ruta y descriptor, las restricciones de los indicadores y las catorce entradas de error.

Se cotejaron los 12 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `EXAMPLES`, `SEE ALSO`) y se conservaron los bloques literales (7).

### Identificadores y montajes

- La segunda entrada de `EBADF` bajo `open_by_handle_at()` menciona `path` y `dirfd`, argumentos de `name_to_handle_at()`. Se conserva el orden original y se explica el desajuste. Véanse las [firmas de la primera](https://github.com/gregkh/linux/blob/v6.18.66/fs/fhandle.c#L130-L166) y de la [segunda llamada](https://github.com/gregkh/linux/blob/v6.18.66/fs/fhandle.c#L449-L464).
- El [código de Linux 6.18.66](https://github.com/gregkh/linux/blob/v6.18.66/fs/fhandle.c#L97-L105) escribe el identificador ordinario en un `int` y el identificador único en un `u64`. El primer campo de `mountinfo` corresponde al ordinario. La descripción genérica del manual debe leerse junto con la excepción de `AT_HANDLE_MNT_ID_UNIQUE`.
- El quinto campo de [show_mountinfo()](https://github.com/gregkh/linux/blob/v6.18.66/fs/proc_namespace.c#L143-L181) es la ruta del punto de montaje. El origen se imprime después del separador y del tipo de sistema de archivos. La sección de persistencia del manual atribuye al quinto campo el nombre del dispositivo y escribe `/dev/disks/by-uuid`. La regla local de udev `60-persistent-storage.rules` utiliza `disk/by-uuid` en singular. Véase también [mount(8)](https://man7.org/linux/man-pages/man8/mount.8.html). Los blobs del núcleo consultados son `831dc3b69225b5deb24bad715e66c53552f13b49` y `5c555db68aa2129576aa7c545b7b0294b87e1e5e`.

### Capacidades y ejemplos

La sesión de terminal conserva el comentario original sobre `CAP_SYS_ADMIN`. No debe generalizarse al archivo ordinario del ejemplo. [may_decode_fh()](https://github.com/gregkh/linux/blob/v6.18.66/fs/fhandle.c#L303-L350) admite la comprobación global de `CAP_DAC_READ_SEARCH`. La otra vía de esa función se restringe a directorios y comprueba, entre otros requisitos, capacidades en los espacios de nombres pertinentes. [handle_to_path()](https://github.com/gregkh/linux/blob/v6.18.66/fs/fhandle.c#L369-L382) puede utilizar una comprobación propia del sistema de archivos.

El primer bloque de terminal ya borra `cecilia.txt` y el segundo empieza consultando ese nombre antes de volver a borrarlo. No son dos bloques que puedan ejecutarse seguidos sin restablecer la situación inicial. Un comentario del segundo programa nombra `/proc/self/mounts`, pero el código abre `/proc/self/mountinfo`. Se han preservado los ejemplos literales, incluidas estas diferencias. Ambos programas superaron por separado la comprobación de sintaxis con `gcc -Wall -Wextra -Werror -fsyntax-only`. No se ejecutaron ni se solicitaron privilegios.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `0f5e42b238aad86d988fdf2e3357297b744c0e31` | `ae863c15f0a1e9f20c31fd73e161f7879b0d999e03b23f751b7cfb86b22b341e` |
| Traducción anterior | `75d8984b3bfe7f99f50e7ff054d6d0bb337d5c3d` | `8a6e3ad41cb144a07461663c9f56a2b4ed7604bb2ede6c35fbd087c7b00a777f` |
| Traducción revisada | `4fcb47c6eddb39933a5df999402322b7ee4ac813` | `97dffe6d695b0a4bcf7995f81218d112660d56a94794aa721137886e3edc895a` |

Se han conservado los originales, los comentarios históricos, la autoría y las licencias. Quedan pendientes la revisión humana y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
