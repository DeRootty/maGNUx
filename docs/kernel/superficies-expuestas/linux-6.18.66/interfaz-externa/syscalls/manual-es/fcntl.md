# fcntl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fcntl.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-043.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1992, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 1998, Jamie Lokier <jamie@imbolc.ucc.ie>; Copyright 2002-2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2014, Jeff Layton <jlayton@kernel.org>; Copyright 2014, David Herrmann <dh.herrmann@gmail.com>; Copyright 2017, Jens Axboe <axboe@kernel.dk>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fcntl.2`; SHA-256 `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`fcntl` - manipular un descriptor de archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int fcntl(int fd, int op, ...);
```

## Descripción

`fcntl()` realiza sobre el descriptor de archivo abierto `fd` la operación indicada por `op`.

Algunas de las operaciones que se enumeran a continuación solo están disponibles a partir de determinada versión del núcleo de Linux. Para comprobar si el núcleo del sistema admite una operación, se recomienda invocar `fcntl()` con el valor deseado de `op` y comprobar si la llamada falla con `EINVAL`, lo que indica que el núcleo no reconoce ese valor.

### Duplicación de un descriptor de archivo

`F_DUPFD(2const)`

`F_DUPFD_CLOEXEC(2const)`

### Indicadores del descriptor de archivo

`F_GETFD(2const)`

`F_SETFD(2const)`

### Indicadores de estado del archivo

`F_GETFL(2const)`

`F_SETFL(2const)`

### Bloqueos consultivos de registros

`F_SETLK(2const)`

`F_SETLKW(2const)`

`F_GETLK(2const)`

### Bloqueos asociados a la descripción de archivo abierto (fuera de POSIX)

`F_OFD_SETLK(2const)`

`F_OFD_SETLKW(2const)`

`F_OFD_GETLK(2const)`

### Gestión de señales

`F_GETOWN(2const)`

`F_SETOWN(2const)`

`F_GETOWN_EX(2const)`

`F_SETOWN_EX(2const)`

`F_GETSIG(2const)`

`F_SETSIG(2const)`

### Arrendamientos de archivos (`leases`)

`F_SETLEASE(2const)`

`F_GETLEASE(2const)`

### Delegaciones

`F_SETDELEG(2const)`

`F_GETDELEG(2const)`

### Notificación de cambios en archivos y directorios (`dnotify`)

`F_NOTIFY(2const)`

### Cambio de la capacidad de una tubería

`F_SETPIPE_SZ(2const)`

`F_GETPIPE_SZ(2const)`

### Sellado de archivos

`F_ADD_SEALS(2const)`

`F_GET_SEALS(2const)`

### Sugerencias de lectura y escritura de archivos

`F_GET_RW_HINT(2const)`

`F_SET_RW_HINT(2const)`

`F_GET_FILE_RW_HINT(2const)`

`F_SET_FILE_RW_HINT(2const)`

## Valor de retorno

En caso de éxito, el valor devuelto depende de la operación.

En caso de error, `fcntl()` devuelve `-1` y establece `errno` para indicar la causa.

## Errores

`EACCES` o `EAGAIN`

: Los bloqueos que mantienen otros procesos impiden realizar la operación.

`EAGAIN`

: La operación no se permite porque otro proceso ha mapeado el archivo en memoria.

`EBADF`

: `fd` no es un descriptor de archivo abierto.

`EINVAL`

: Este núcleo no reconoce el valor especificado en `op`.

## Versiones

POSIX.1-2024 especifica `FD_CLOFORK` y `F_DUPFD_CLOFORK`, pero Linux no los admite.

## Estándares

POSIX.1-2024.

## Historia

4.3BSD, SVr4, POSIX.1-1988.

## Véase también

`dup2(2)`, `flock(2)`, `open(2)`, `socket(2)`, `lockf(3)`, `capabilities(7)`, `feature_test_macros(7)`, `lslocks(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
