# CD-20261221-076 — Montajes separados y atributos de montaje

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-076.json) · [Base](https://github.com/DeRootty/maGNUx/commit/e3da2771b85b21e722edbb678d553e40ce79aa59)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 456 de 501 (91,02 %). Quedan 45 pendientes.

## CD-20261221-076-01 — [open_tree(2)](../open_tree.md) · [Original roff](../original/open_tree.2)

El borrador describía FD_CLOEXEC como «acceso cercano a la página web», alteraba el operador de O_PATH | O_NOFOLLOW y desfiguraba el desmontaje diferido y la propagación. Se separaron la apertura y la clonación, los seis indicadores, las condiciones de aplicación de atributos y los catorce supuestos de error. Se distinguió el montaje separado de una copia independiente de los archivos. Se conservaron los ocho fragmentos de ejemplo.

Se cotejaron los 11 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `EXAMPLES`, `SEE ALSO`) y se conservaron los bloques literales (12).

La errata `O_NOFOLLLOW` del original se identifica junto al nombre de [la constante de la cabecera](https://github.com/gregkh/linux/blob/v6.18.66/include/uapi/asm-generic/fcntl.h#L55-L57). Se mantiene en el roff el comentario histórico sobre el cambio de la correspondencia de identificadores.

### Atributos y rutas vacías

En [open_tree_attr() de Linux 6.18.66](https://github.com/gregkh/linux/blob/v6.18.66/fs/namespace.c#L5147-L5183), un puntero nulo y un tamaño distinto de cero devuelven `-EINVAL`. Si el puntero no es nulo, [wants_mount_setattr()](https://github.com/gregkh/linux/blob/v6.18.66/fs/namespace.c#L5070-L5102) comprueba tamaño y autorización antes de considerar que los tres campos a cero no piden cambios. La sustitución de la correspondencia de identificadores se habilita con `OPEN_TREE_CLONE` y se comprueba [al retirar la correspondencia](https://github.com/gregkh/linux/blob/v6.18.66/fs/namespace.c#L4953-L4972).

Las dos llamadas del último ejemplo pasan una ruta vacía con `OPEN_TREE_CLONE` solo. [vfs_open_tree()](https://github.com/gregkh/linux/blob/v6.18.66/fs/namespace.c#L3133-L3164) añade `LOOKUP_EMPTY` al recibir `AT_EMPTY_PATH`. Sin ese permiso de resolución, [la ruta vacía se rechaza](https://github.com/gregkh/linux/blob/v6.18.66/fs/namei.c#L163-L178). La traducción señala la omisión y conserva el código. Los blobs de `fs/namespace.c` y `fs/namei.c` consultados son `34e0d14c454baf272a9de27a66c90a88d92441d7` y `39169df7bcaeabef2b4ed4d36a533c2b16a5f9d1`.

Se comprobó la sintaxis de los ocho fragmentos en funciones separadas con GCC, cabeceras y una declaración auxiliar para `open_tree_attr()`, sin enlazar ni ejecutar. No se modificaron montajes ni permisos. El ejemplo con `fchmodat()` opera sobre un archivo real si se ejecuta y el cierre del descriptor no revierte la modificación.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `1f18a2735610e74ed78163381c793e5b4156d60c` | `7667e6d8939dab620ea684996fd3b7053189f03419ac12052648da95d3bc1006` |
| Traducción anterior | `e5ed26f979fe14b04cccfe337413595e95c948e3` | `1de4415eb8b608ed220b7bf3e1769566f709b518f54d9cd548960222f5bb6a94` |
| Traducción revisada | `9afcbdd0619ce9621f1f7c2eaa42f8d4e703d868` | `deed7a804cfd118f48f070b2958fb0d5dcb2dfe69c9af2c9c3143e75e263912f` |

Se han conservado los originales, los comentarios históricos, la autoría y las licencias. Quedan pendientes la revisión humana y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
