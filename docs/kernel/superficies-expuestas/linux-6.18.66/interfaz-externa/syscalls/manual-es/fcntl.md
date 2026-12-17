# fcntl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fcntl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1992, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 1998, Jamie Lokier <jamie@imbolc.ucc.ie>; Copyright 2002-2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2014, Jeff Layton <jlayton@kernel.org>; Copyright 2014, David Herrmann <dh.herrmann@gmail.com>; Copyright 2017, Jens Axboe <axboe@kernel.dk>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fcntl.2`; SHA-256 `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`fcntl` - manipular el descriptor de archivos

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

`fcntl()` realiza una de las operaciones descritas a continuación en el descriptor de fichero abierto `fd`. La operación es determinada por `op`.

Algunas de las operaciones a continuación se soportan sólo desde una versión particular del kernel de Linux. El método preferido de comprobar si el kernel host admite una operación en particular es invocar `fcntl()` con el valor deseado `op` y luego probar si la llamada falló con `EINVAL`, indicando que el núcleo no reconoce este valor.

### Duplicar un descriptor de archivo

`F_DUPFD(2const)`

`F_DUPFD_CLOEXEC(2const)`

### Banderas descriptor de archivos

`F_GETFD(2const)`

`F_SETFD(2const)`

### indicadores de estado de archivo

`F_GETFL(2const)`

`F_SETFL(2const)`

### Locking de registro

`F_SETLK(2const)`

`F_SETLKW(2const)`

`F_GETLK(2const)`

### Cierre de descripción de archivos abiertos (no-`POSIX`)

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

### Leases

`F_SETLEASE(2const)`

`F_GETLEASE(2const)`

### Delegaciones

`F_SETDELEG(2const)`

`F_GETDELEG(2const)`

### Notificación de cambio de archivo y directorio (dnotificar)

`F_NOTIFY(2const)`

### Cambiar la capacidad de una tubería

`F_SETPIPE_SZ(2const)`

`F_GETPIPE_SZ(2const)`

### Sellado de archivos

`F_ADD_SEALS(2const)`

`F_GET_SEALS(2const)`

### Instrucciones de lectura/escritura de archivos

`F_GET_RW_HINT(2const)`

`F_SET_RW_HINT(2const)`

`F_GET_FILE_RW_HINT(2const)`

`F_SET_FILE_RW_HINT(2const)`

## Valor de retorno

Para una llamada exitosa, el valor de retorno depende de la operación.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES` o `EAGAIN`

: La operación está prohibida por bloqueos sostenidas por otros procesos.

`EAGAIN`

: La operación está prohibida porque el archivo ha sido grabado por otro proceso.

`EBADF`

: `fd` no es un descriptor de archivos abierto

`EINVAL`

: El valor especificado en `op` no es reconocido por este kernel.

## Versiones

`POSIX.1`-2024 especifica `FD_CLOFORK` y `F_DUPFD_CLOFORK`, pero Linux no los apoya.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, SVr4, `POSIX.1`-1988.

## Véase también

`dup2(2)`, `flock(2)`, `open(2)`, `socket(2)`, `lockf(3)`, `capabilities(7)`, `feature_test_macros(7)`, `lslocks(8)`
