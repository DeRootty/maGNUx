# unlink(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/unlink.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/unlink.2`; SHA-256 `99089395fe07d8ea02de93c43dd080761bb0b9adcc9d6277081c2d4c5eb88230`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`unlink, unlinkat` - borrar un nombre y posiblemente el archivo que se refiere

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int unlink(const char *path);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <unistd.h>
```

```
int unlinkat(int dirfd, const char *path, int flags);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`unlinkat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

`unlink()` elimina un nombre del sistema de archivos. Si ese nombre era el último enlace a un archivo y no hay procesos que tienen el archivo abierto, el archivo se elimina y el espacio que estaba utilizando está disponible para reutilizar.

Si el nombre era el último enlace a un archivo pero cualquier proceso todavía tiene el archivo abierto, el archivo permanecerá en existencia hasta que el último descriptor de archivo que se refiere a él está cerrado.

Si el nombre se refiere a un enlace simbólico, el enlace se elimina.

Si el nombre se refiere a socket, `FIFO`, o dispositivo, el nombre para él es eliminado pero los procesos que tienen el objeto abierto pueden continuar utilizándolo.

### `unlinkat()`

La llamada al sistema `unlinkat()` funciona exactamente de la misma manera que `unlink()` o `rmdir(2)` (dependiendo de si `flags` incluye el indicador `AT_REMOVEDIR`) excepto por las diferencias descritas aquí.

Si `path` es relativo, entonces se interpreta en relación al directorio a que se refiere el descriptor de ficheros `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `unlink()` y `rmdir(2)` para un nombre de ruta relativo).

Si `path` es relativo y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `unlink()` y `rmdir(2)`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

`flags` es una máscara de bits que puede ser especificada como 0, o mediante ORing juntos los valores de indicador que controlan la operación de `unlinkat()`. Actualmente, sólo una de tales indicadores se define:

`AT_REMOVEDIR`

: Por defecto, `unlinkat()` realiza el equivalente de `unlink()` en `path`. Si se especifica el indicador `AT_REMOVEDIR`, realiza el equivalente de `rmdir(2)` en `path`.

Vea `openat(2)` para una explicación de la necesidad de `unlinkat()`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: No se permite el acceso al directorio que contiene `path` para que el proceso sea eficaz `UID`, o uno de los directorios en `path` no permitió el permiso de búsqueda. (Ver también `path_resolution(7)`.)

`EBUSY`

: `path` no puede ser desenlazado porque está siendo utilizado por el sistema u otro proceso; por ejemplo, es un punto de montaje o el software cliente `NFS` lo creó para representar un inodo activo pero sin nombre ("`NFS` tonto renombrado").

`EFAULT`

: `path` puntos fuera de su espacio de dirección accesible.

`EIO`

: Se produjo un error de I/O.

`EISDIR`

: `path` se refiere a un directorio. (Este es el valor no-`POSIX` devuelto desde Linux 2.1.132.)

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para traducir `path`.

`ENAMETOOLONG`

: `path` era demasiado largo.

`ENOENT`

: Un componente en `path` no existe o es un enlace simbólico colgando, o `path` está vacío.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ENOTDIR`

: Un componente utilizado como directorio en `path` no es, de hecho, un directorio.

`EPERM`

: El sistema no permite un enlace de directorios, o un enlace de directorios requiere privilegios que el proceso invocante no tiene. (Este es el retorno de error `POSIX` prescrito; como se ha indicado anteriormente, Linux vuelve a `EISDIR` para este caso.)

`EPERM` (Linux only)

: El sistema de archivos no permite desvincular archivos.

`EPERM` o `EACCES`

: El directorio que contiene `path` tiene el conjunto pegajoso bit (`S_ISVTX`) y el efectivo del proceso `UID` no es el `UID` del archivo a eliminar ni el del directorio que lo contiene, y el proceso no es privilegiado (Linux: no tiene la capacidad `CAP_FOWNER`).

`EPERM`

: El archivo que no está conectado está marcado inmutable o solo anexado. (Ver `FS_IOC_SETFLAGS(2const)`.)

`EROFS`

: `path` se refiere a un archivo en un sistema de archivos sólo lectura.

Los mismos errores que se producen para `unlink()` y `rmdir(2)` también pueden ocurrir para `unlinkat()`. Los siguientes errores adicionales pueden ocurrir para `unlinkat()`:

`EBADF`

: `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EINVAL`

: Se especificó un valor de indicador inválida en `flags`.

`EISDIR`

: `path` se refiere a un directorio, y `AT_REMOVEDIR` no fue especificado en `flags`.

`ENOTDIR`

: `path` es relativo y `dirfd` es un descriptor de archivos que se refiere a un archivo que no sea un directorio.

## Estándares

`POSIX.1`-2024.

## Historia

`unlink()`

: SVr4, 4.3BSD, `POSIX.1`-2001.

`unlinkat()`

: `POSIX.1`-2008. Linux 2.6.16, glibc 2.4.

### glibc

En los núcleos más antiguos donde `unlinkat()` no está disponible, la función de envoltura glibc se remonta al uso de `unlink()` o `rmdir(2)`. Cuando `path` es relativa, glibc construye un nombre de ruta basado en el enlace simbólico en `/proc/self/fd` que corresponde al argumento `dirfd`.

## Fallos

Las infelicidades en el protocolo subyacente `NFS` pueden causar la desaparición inesperada de archivos que todavía se están utilizando.

## Véase también

`rm(1)`, `unlink(1)`, `chmod(2)`, `link(2)`, `mknod(2)`, `open(2)`, `rename(2)`, `rmdir(2)`, `mkfifo(3)`, `remove(3)`, `path_resolution(7)`, `symlink(7)`
