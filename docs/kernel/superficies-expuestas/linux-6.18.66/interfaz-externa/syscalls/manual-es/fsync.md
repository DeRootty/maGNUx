# fsync(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/fsync.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/fsync.2`; SHA-256 `1fca7b666dfb1bc4b840a5d1b36f010602abd2ad644b450c96cbaabf2461f5fb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`fsync, fdatasync` - sincronizar el estado de un archivo en núcleo con el dispositivo de almacenamiento

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int fsync(int fd);
```

```
int fdatasync(int fd);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

```
fsync():

    glibc 2.16 and later:

        No feature test macros need be defined

    glibc up to and including 2.15:

        _BSD_SOURCE || _XOPEN_SOURCE

            || /* Since glibc 2.8: */ _POSIX_C_SOURCE >= 200112L
```

`fdatasync()`:

```


    _POSIX_C_SOURCE >= 199309L || _XOPEN_SOURCE >= 500
```

## Descripción

`fsync()` transfer ("flushes") todos los datos de núcleo modificados de (es decir, páginas de caché de amortiguación modificadas para) el archivo referido por el descriptor de archivos `fd` al dispositivo de disco (o otro dispositivo de almacenamiento permanente) para que toda la información cambiada pueda ser recuperada incluso si el sistema se bloquea o se reinicia. Esto incluye escribir o eliminar un caché de disco si está presente.

Además de la difusión de los datos del archivo, `fsync()` también hace fluir la información de metadatos asociada al archivo (véase `inode(7)`).

Llamar a `fsync()` no garantiza necesariamente que la entrada en el directorio que contiene el archivo también ha llegado al disco. Para eso también es necesario un `fsync()` explícito en un descriptor de archivos para el directorio.

`fdatasync()` es similar a `fsync()`, pero no hace flush metadatos modificados a menos que se necesiten metadatos para permitir que una posterior recuperación de datos sea manejada correctamente. Por ejemplo, los cambios a `st_atime` o `st_mtime` (respectivamente, tiempo de último acceso y tiempo de última modificación; véase `inode(7)`) no requieren flushing porque no son necesarios para que los datos posteriores sean manejados correctamente. Por otro lado, un cambio al tamaño del archivo (`st_size`, como se hace por decir `ftruncate(2)`), requeriría un flujo de metadatos.

El objetivo de `fdatasync()` es reducir la actividad de disco para aplicaciones que no requieren que todos los metadatos se sincronicen con el disco.

## Valor de retorno

En caso de éxito, estos sistemas llaman a la vuelta cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos abierto válido.

`EINTR`

: La función fue interrumpida por una señal; véase `signal(7)`.

`EIO`

: Un error ocurrió durante la sincronización. Este error puede relacionarse con los datos escritos a algún otro descriptor de archivos en el mismo archivo. Desde Linux 4.13, errores de escritura-back serán reportados a todos los descriptores de archivos que podrían haber escrito los datos que desencadenaron el error. Algunos sistemas de archivos (p. ej., `NFS`) mantienen un seguimiento cercano de qué datos llegaron a través de qué descriptor de archivos, y dar información más precisa. Otros sistemas de archivos (por ejemplo, la mayoría de los sistemas de archivos locales) informarán de errores a todos los descriptores de archivos que estaban abiertos en el archivo cuando se registró el error.

`ENOSPC`

: El espacio de disco se agotó mientras se sincronizaba.

`EROFS`

`EINVAL`

: `fd` está destinado a un archivo especial (por ejemplo, una tubería, `FIFO`, o socket) que no admite la sincronización.

`ENOSPC`

`EDQUOT`

: `fd` está destinado a un archivo en `NFS` u otro sistema de archivos que no asigna espacio en el momento de una llamada al sistema `write(2)`, y algunos escritos anteriores fallaron debido a un espacio de almacenamiento insuficiente.

## Versiones

En los sistemas `POSIX` en los que se encuentra disponible `fdatasync()`, `_POSIX_SYNCHRONIZED_IO` se define en `<unistd.h>` a un valor mayor que 0. (Ver también `sysconf(3)`.)

## Estándares

`POSIX.1`-2024.

## Historia

`fsync()`

: 4.2BSD, SUSv1, `POSIX.1`-1996.

`fdatasync()`

: `POSIX.1`-1996.

En Linux 2.2 y antes, `fdatasync()` es equivalente a `fsync()`, y por lo tanto no tiene ventaja de rendimiento.

Las implementaciones `fsync()` en núcleos antiguos y sistemas de archivos menos utilizados no saben cómo desactivar caches de disco. En estos casos, los caches de disco deben ser desactivados utilizando `hdparm(8)` o `sdparm(8)` para garantizar un funcionamiento seguro.

Bajo AT plagaT `UNIX` System V Release 4 `fd` necesita ser abierto para escribir. Esto es por sí mismo incompatible con la interfaz `BSD` original y prohibida por `POSIX`, pero sobrevive en HP-UX y `AIX`.

## Véase también

`sync(1)`, `bdflush(2)`, `open(2)`, `posix_fadvise(2)`, `pwritev(2)`, `sync(2)`, `sync_file_range(2)`, `fflush(3)`, `fileno(3)`, `hdparm(8)`, `mount(8)`
